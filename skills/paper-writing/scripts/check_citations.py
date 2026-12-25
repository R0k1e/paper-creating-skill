#!/usr/bin/env python3
"""Citation checks on a BibTeX file and the sources that cite it.

Reports:
  - entries that cannot be found anywhere (possible hallucinated
    references). An entry is looked up by DOI in Crossref, by arXiv
    identifier in arXiv, by ISBN in Open Library, and otherwise by title in
    Crossref, Semantic Scholar and arXiv, then DBLP and OpenReview; failing those, its own
    URL must answer and show its title. Many real works have no DOI (ICLR,
    older NeurIPS and ICML papers), so a title search counts as a match only
    if the first author agrees too: another paper with a similar title is not
    the record of this one;
  - entries found but disagreeing with the record: title, authors (every
    surname in its place, against the published record if the entry names a
    venue and against arXiv's latest version if it cites arXiv; the official
    list is printed) or year (one
    year off is accepted, and a venue up to three years after the arXiv
    preprint), or an identifier that resolves to a different work;
  - arXiv entries that Semantic Scholar lists as published at a venue;
  - web-only entries (software, documentation, blog posts: a repository URL
    or an organization as author) whose URL does not answer;
  - duplicates (same DOI, arXiv identifier or normalized title);
  - with --tex: keys cited in the sources but missing from the .bib (a
    problem), and entries never cited (a note).

It confirms that a reference exists and is described correctly. Whether the
cited work says what the paper attributes to it has to be checked by reading
it.

Only titles, DOIs, arXiv identifiers, ISBNs and URLs from the .bib are sent,
to api.crossref.org, export.arxiv.org (or the arxiv.org abstract page when
the API refuses), api.semanticscholar.org,
openlibrary.org, dblp.org, api2.openreview.net, doi.org and the entries' own URLs. A service that answers with a
bot check or a rate limit is reported as unavailable, not bypassed.

Usage:
    uv run check_citations.py references.bib [--tex main.tex sections/]
        [--cache citations_cache.json] [--only KEY ...]
        [--by-hand "KEY: where it was checked" ...]

Exit status is 1 if any problem is found, or if an entry could not be confirmed, or its
authors not compared with the version cited, and --by-hand does not say who did.
"""

import argparse
import collections
import concurrent.futures
import difflib
import html
import http.client
import json
import pathlib
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

AGENT = "check-citations/1.0"
ATOM = "{http://www.w3.org/2005/Atom}"
OPENSEARCH = "{http://a9.com/-/spec/opensearch/1.1/}"
ARXIV_HOST = "export.arxiv.org"
ARXIV_BATCH_SIZE = 50
REQUEST_TIMEOUT = 15
DATABASE_HOSTS = {ARXIV_HOST, "api.crossref.org", "api.semanticscholar.org", "openlibrary.org", "dblp.org", "doi.org", "api2.openreview.net"}
# Skip further network requests to a failing database for this run. Cached
# answers remain usable, and arXiv only joins this set after its retries.
FAILED_HOSTS = set()
failures = {}  # slow answers in a row, by host
next_arxiv_request = 0.0
host_locks = collections.defaultdict(threading.RLock)


# ---------------------------------------------------------------- parsing

def parse_bib(text):
    """Entries as {key: {"type": ..., field: value}}, and repeated keys."""
    entries, order = {}, []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        kind, key = m.group(1).lower(), m.group(2)
        if kind in ("comment", "string", "preamble"):
            continue
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body = text[m.end():i - 1]
        fields = {"type": kind}
        for f in re.finditer(r"(?:^|,)\s*(\w+)\s*=\s*", body):
            j = f.end()
            if j < len(body) and body[j] == "{":
                d, k = 1, j + 1
                while k < len(body) and d:
                    d += {"{": 1, "}": -1}.get(body[k], 0)
                    k += 1
                value = body[j + 1:k - 1]
            elif j < len(body) and body[j] == '"':
                value = body[j + 1:body.index('"', j + 1)]
            else:
                value = re.match(r"[^,\s]*", body[j:]).group(0)
            fields.setdefault(f.group(1).lower(), " ".join(value.split()))
        order.append(key)
        entries[key] = fields
    return entries, sorted({k for k in order if order.count(k) > 1})


def cited_keys(paths):
    """Keys of every \\cite-like command in the given .tex files or folders."""
    keys = set()
    for p in map(pathlib.Path, paths):
        for f in ([p] if p.is_file() else sorted(p.rglob("*.tex"))):
            text = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8", errors="replace"))
            for group in re.findall(r"\\\w*cite\w*\*?(?:\[[^\]]*\])*\{([^}]*)\}", text):
                keys.update(k.strip() for k in group.split(",") if k.strip())
    keys.discard("*")
    return keys


def plain(s):
    s = re.sub(r"\\[a-zA-Z]+\s*", " ", s or "")
    s = unicodedata.normalize("NFKD", s.replace("{", "").replace("}", ""))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


LATEX_LETTERS = {"aa": "a", "AA": "A"}
NAME_LETTERS = str.maketrans({
    "ß": "ss", "ẞ": "SS", "ø": "o", "Ø": "O", "æ": "ae", "Æ": "AE",
    "œ": "oe", "Œ": "OE", "ł": "l", "Ł": "L", "ı": "i", "ȷ": "j",
})
LATEX_NAME_COMMAND = re.compile(
    r'''(\{)?\\(?:(?:['"^~=.`]|[bcdHkrtuv](?![a-zA-Z]))'''
    r"\s*(?:\{([a-zA-Z])\}|([a-zA-Z]))"
    r"|(ss|SS|o|O|ae|AE|oe|OE|aa|AA|l|L|i|j)(?![a-zA-Z]))(?(1)\})"
)


def latex_name(name):
    return LATEX_NAME_COMMAND.sub(
        lambda m: m[2] or m[3] or LATEX_LETTERS.get(m[4], m[4]), name or "")


def surname_of(name):
    words = plain(latex_name(name).translate(NAME_LETTERS)).split()
    return words[-1] if words else ""


def first_surname(author_field):
    first = latex_name(re.split(r"\s+and\s+", author_field or "")[0].strip())
    if first.startswith("{") and first.endswith("}"):
        return plain(first.translate(NAME_LETTERS))  # corporate author
    return surname_of(first.split(",")[0] if "," in first else first)


def surnames(author_field):
    """Surnames of all listed authors, and whether the list is cut with "and others"."""
    names = [n for n in re.split(r"\s+and\s+", author_field or "") if n.strip()]
    cut = any(plain(n) in ("others", "et al") for n in names)
    return [first_surname(n) for n in names if plain(n) not in ("others", "et al") and first_surname(n)], cut


def full_name(name):
    return plain(latex_name(name).translate(NAME_LETTERS))


def author_fields(names):
    names = [" ".join(n.split()) for n in names]
    return {"names": names, "authors": [full_name(n) for n in names]}


def listed(surname, authors):
    """Whether a surname is part of any name in a record, whatever order the name is written in."""
    fold = lambda text: re.sub(r"([aou])e", r"\1", text)  # Muller, Mueller and Müller are one name
    return any(f" {fold(surname)} " in f" {fold(name)} " for name in authors)


def compare_authors(names, cut, record):
    """What differs between the cited surnames and a record's list, position by position."""
    authors = record["authors"]
    if (cut or len(names) == len(authors)) and len(names) <= len(authors) and all(
            listed(n, [a]) for n, a in zip(names, authors)):
        return []
    extra = [n for n in names if not listed(n, authors)]
    missing = [] if cut else [a for a in authors if not any(listed(n, [a]) for n in names)]
    if len(extra) == len(missing) == 1 and len(names) == len(authors) and (
            listed(extra[0], [names[authors.index(missing[0])]])):
        return [f"'{extra[0]}' stands where the record has '{missing[0]}': another person, or a changed name"]
    differs = []
    if extra:
        differs.append(f"not in the record: {', '.join(extra)}")
    if missing:
        differs.append(f"missing: {', '.join(missing)}")
    return differs or ["the order differs" if len(names) == len(authors) or cut
                       else f"{len(names)} authors, the record has {len(authors)}"]


def author_problems(e, records):
    """Compare the author list with the version the entry cites. Returns (problems, checked against that version).

    The list can change between preprint and publication: authors join, leave, swap places or change their name.
    So an entry that names a venue is held to the published version (the page its URL gives, then Crossref,
    OpenReview and DBLP), and an entry that cites arXiv to arXiv, which gives the latest version. Semantic Scholar merges versions and never decides.
    """
    names, cut = surnames(e.get("author"))
    records = [c for c in records if c.get("authors")]
    if not names or latex_name(e.get("author")).startswith("{"):
        return [], True
    wanted = not is_preprint(e)
    decisive = [c for c in records if c.get("published") is wanted]
    found = []
    for c in decisive or records:
        differs = compare_authors(names, cut, c)
        if not differs:
            return [], bool(decisive)
        found.append((len(differs), c["source"], "; ".join(differs), " and ".join(c["names"])))
    if not found:
        return [], False
    _, source, differs, official = min(found)
    version = ("the published version" if wanted else "arXiv's latest version") if decisive else (
        "another version; the one cited was not found")
    return [f"authors differ from {version} in {source} ({differs}). Listed there: {official}"], bool(decisive)


def arxiv_id(e):
    for field in ("eprint", "howpublished", "journal", "url", "note"):
        value = e.get(field, "")
        m = re.search(r"(\d{4}\.\d{4,5})(v\d+)?", value)
        if m and (field == "eprint" or "arxiv" in value.lower()):
            return m.group(1)
    return None


def similar(a, b):
    return difflib.SequenceMatcher(None, plain(a), plain(b)).ratio()


# ---------------------------------------------------------------- lookups

def fetch(url, cache, accept="application/json"):
    """Entries are checked side by side, but each host gets one request at a time."""
    with host_locks[urllib.parse.urlparse(url).netloc]:
        return fetch_alone(url, cache, accept)


def fetch_alone(url, cache, accept, retry=True):
    global next_arxiv_request
    host = urllib.parse.urlparse(url).netloc
    if url not in cache and host not in FAILED_HOSTS:
        if host == ARXIV_HOST:
            time.sleep(max(0, next_arxiv_request - time.monotonic()))
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": accept})
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
                result = {"status": response.status, "body": response.read().decode("utf-8", "replace")}
        except urllib.error.HTTPError as err:
            result = {"status": err.code, "body": ""}
        except (OSError, ValueError, http.client.HTTPException):
            result = {"status": 0, "body": ""}
        finally:
            if host == ARXIV_HOST:
                next_arxiv_request = time.monotonic() + 3
    else:
        result = cache.get(url, {"status": -1, "body": ""})

    status = result["status"]
    blocked = status in (0, 202, 401, 403, 429) or status >= 500 or (
        status == 200 and any(marker in result["body"][:2000].lower()
                              for marker in ("not a bot", "<title>just a moment")))
    if blocked:
        if host in DATABASE_HOSTS and host != ARXIV_HOST:
            slow = status == 0 or status >= 500
            failures[host] = failures.get(host, 0) + 1
            if not slow or failures[host] >= 3:  # a refusal, or three slow answers in a row
                FAILED_HOSTS.add(host)
            elif retry:
                time.sleep(2)
                return fetch_alone(url, cache, accept, retry=False)
        cache.pop(url, None)
        return {"status": -1, "body": ""}
    failures.pop(host, None)
    if status in (200, 404, 410):
        cache[url] = result
    return result


def json_lookup(url, cache, parse, *, by_id=False):
    """Return records, an empty list for a confirmed miss, or None for unavailable."""
    response = fetch(url, cache)
    if by_id and response["status"] in (404, 410):
        return []
    if response["status"] == 200:
        try:
            records = parse(json.loads(response["body"]))
            if all(record["title"] for record in records):
                return records
        except (ValueError, TypeError, KeyError, IndexError, AttributeError):
            pass
        cache.pop(url, None)
    return None


def crossref_record(m):
    year = None
    for k in ("published-print", "published-online", "posted", "issued", "created"):
        parts = m.get(k, {}).get("date-parts", [[None]])[0]
        if parts and parts[0]:
            year = parts[0]
            break
    authors = m.get("author") or []
    name = (authors[0].get("family") or authors[0].get("name", "")) if authors else ""
    return {"title": (m.get("title") or [""])[0], "surname": surname_of(name), "year": year,
            **author_fields(f"{a.get('given', '')} {a.get('family') or a.get('name', '')}" for a in authors),
            "published": m.get("type") != "posted-content",
            "source": "Crossref"}


def crossref_doi(doi, cache):
    return json_lookup("https://api.crossref.org/works/" + urllib.parse.quote(doi), cache,
                       lambda data: [crossref_record(data["message"])], by_id=True)


def crossref_title(title, cache):
    q = urllib.parse.urlencode({"query.title": plain(title), "rows": 5})
    return json_lookup("https://api.crossref.org/works?" + q, cache,
                       lambda data: [crossref_record(m) for m in data["message"]["items"]])


def arxiv_records(body, limit, ids):
    feed = ET.fromstring(body)
    # An empty response is evidence of absence only if the feed declares zero results.
    total = int(feed.findtext(OPENSEARCH + "totalResults", ""))
    entries = feed.findall(ATOM + "entry")
    if (feed.tag != ATOM + "feed" or total < 0 or len(entries) != min(total, limit)
            or (ids is not None and total > limit)):
        raise ValueError("incomplete arXiv feed")
    records = {}
    for entry in entries:
        title = " ".join(entry.findtext(ATOM + "title", "").split())
        entry_id = entry.findtext(ATOM + "id", "")
        article = urllib.parse.urlparse(entry_id)
        aid = re.sub(r"v\d+$", "", article.path.removeprefix("/abs/"))
        if (not title or title.casefold() == "error" or article.netloc not in ("arxiv.org", ARXIV_HOST)
                or not article.path.startswith("/abs/") or not aid or aid in records
                or (ids is not None and aid not in ids)):
            raise ValueError("unexpected arXiv entry")
        author = entry.findtext(f"{ATOM}author/{ATOM}name")
        authors = author_fields(a.text for a in entry.findall(f"{ATOM}author/{ATOM}name"))
        year = int(entry.findtext(ATOM + "published", "0")[:4]) or None
        records[aid] = {"title": title, "surname": surname_of(author), **authors, "published": False,
                        "year": year, "source": "arXiv"}
    return records


def arxiv_query(cache, *, ids=None, title=None):
    limit = len(ids) if ids is not None else 5
    params = {"max_results": limit}
    if ids is not None:
        params["id_list"] = ",".join(ids)
    else:
        params["search_query"] = f'ti:"{plain(title)}"'
    url = f"https://{ARXIV_HOST}/api/query?" + urllib.parse.urlencode(params)
    if url not in cache and ARXIV_HOST in FAILED_HOSTS:
        return None
    for attempt in range(3):
        if attempt:
            time.sleep(3 * 2 ** (attempt - 1))
        response = fetch(url, cache, "application/atom+xml")
        if response["status"] == 200:
            try:
                return arxiv_records(response["body"], limit, ids)
            except (ET.ParseError, ValueError):
                pass
        cache.pop(url, None)
    if response["status"] == -1:
        FAILED_HOSTS.add(ARXIV_HOST)
    return None


def page_record(body, source, published):
    """The record in the citation_* tags that arXiv, the ACL Anthology, NeurIPS, PMLR and most publishers put in a page."""
    tags = {}
    for tag in re.findall(r"<meta\b[^>]*>", body):
        fields = {k: quoted or bare for k, quoted, bare in re.findall(r"""(name|content)\s*=\s*(?:"([^"]*)"|([^\s">]+))""", tag)}
        if fields.get("name", "").startswith("citation_"):
            tags.setdefault(fields["name"], []).append(html.unescape(fields.get("content", "")))
    if not tags.get("citation_title"):
        return None
    names = [" ".join(reversed(a.split(", ", 1))) for a in tags.get("citation_author", [])]
    date = re.search(r"\d{4}", " ".join(tags.get("citation_publication_date", []) + tags.get("citation_date", [])))
    return {"title": " ".join(tags["citation_title"][0].split()), "source": source, "published": published,
            "year": int(date.group(0)) if date else None,
            "surname": surname_of(names[0]) if names else "", **author_fields(names)}


def arxiv_abs(aid, cache):
    """Read one identifier from its arxiv.org abstract page, when the API refuses."""
    response = fetch(f"https://arxiv.org/abs/{aid}", cache, "text/html")
    if response["status"] in (404, 410):
        return []
    record = page_record(response["body"], "arXiv", False) if response["status"] == 200 else None
    if record is None:
        cache.pop(f"https://arxiv.org/abs/{aid}", None)
        return None
    return [record]


def official_page(url, title, cache):
    """The record on the entry's own page at the venue or publisher, if the page has one for this title."""
    host = urllib.parse.urlparse(url).netloc
    if not host or host.endswith("arxiv.org"):
        return []
    response = fetch(url, cache, "text/html")
    record = page_record(response["body"], host, True) if response["status"] == 200 else None
    return [record] if record and similar(record["title"], title) >= 0.85 else []


def arxiv_lookup_batches(ids, cache):
    results = {}
    ids = sorted(set(ids))
    for offset in range(0, len(ids), ARXIV_BATCH_SIZE):
        batch = ids[offset:offset + ARXIV_BATCH_SIZE]
        records = arxiv_query(cache, ids=batch)
        if records is None:
            for aid in batch:
                results[aid] = arxiv_abs(aid, cache)
                time.sleep(1)
        else:
            results.update((aid, [records[aid]] if aid in records else []) for aid in batch)
    return results


UNCONFIRMED = "unconfirmed"  # no database confirmed the entry, and at least one did not answer
OTHER_VERSION = "other version"  # the authors could not be compared with the version cited
S2_FIELDS = "title,authors,year,venue,externalIds"


def s2_record(p):
    authors = p.get("authors") or []
    return {"title": p.get("title") or "", "surname": surname_of(authors[0]["name"]) if authors else "",
            **author_fields(a["name"] for a in authors),
            "year": p.get("year"), "source": "Semantic Scholar", "venue": p.get("venue") or ""}


def s2_arxiv(aid, cache):
    url = f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{aid}?fields={S2_FIELDS}"
    return json_lookup(url, cache, lambda data: [s2_record(data)], by_id=True)


def s2_title_records(data):
    papers = data.get("data", [])
    if not papers and data["total"] != 0:
        raise ValueError("incomplete Semantic Scholar results")
    return [s2_record(paper) for paper in papers]


def s2_title(title, cache):
    q = urllib.parse.urlencode({"query": plain(title), "fields": S2_FIELDS, "limit": 5})
    return json_lookup("https://api.semanticscholar.org/graph/v1/paper/search?" + q, cache,
                       s2_title_records)


def dblp_records(data):
    hits = data["result"]["hits"]
    records = []
    for hit in hits.get("hit", []):
        info = hit["info"]
        authors = info.get("authors", {}).get("author", [])
        authors = authors if isinstance(authors, list) else [authors]
        names = [re.sub(r"\s+\d{4}$", "", html.unescape(a["text"])) for a in authors]  # DBLP numbers people of one name
        records.append({"title": html.unescape(info["title"]).rstrip("."), "surname": surname_of(names[0]) if names else "",
                        **author_fields(names), "published": info.get("venue") != "CoRR",
                        "year": int(info["year"]), "source": "DBLP"})
    return records


def dblp_title(title, cache):
    q = urllib.parse.urlencode({"q": plain(title), "format": "json", "h": 10})
    return json_lookup("https://dblp.org/search/publ/api?" + q, cache, dblp_records)


def openreview_records(data):
    """Accepted papers only: a submission's list can still change, and an anonymous one has none."""
    records = []
    for note in data["notes"]:
        content = {k: v.get("value") if isinstance(v, dict) else v for k, v in (note.get("content") or {}).items()}
        title, names, venue = content.get("title"), content.get("authors"), str(content.get("venue") or "")
        if not title or not isinstance(names, list) or not re.search(r"\d{4}", venue) or re.search(
                r"submi|reject|withdr|corr\b|arxiv", venue, re.IGNORECASE):
            continue
        records.append({"title": title, "surname": surname_of(names[0]) if names else "", **author_fields(names),
                        "published": True, "year": int(re.search(r"\d{4}", venue).group(0)),
                        "source": f"OpenReview, {venue}"})
    return records


def openreview_title(title, cache):
    q = urllib.parse.urlencode({"term": plain(title), "limit": 10})
    return json_lookup("https://api2.openreview.net/notes/search?" + q, cache, openreview_records)


def doi_registered(doi, cache):
    """Whether any agency registered the DOI (arXiv, Zenodo and others are not in Crossref); None if unknown."""
    status = fetch("https://doi.org/api/handles/" + urllib.parse.quote(doi), cache)["status"]
    return {200: True, 404: False}.get(status)


def openlibrary_record(data):
    title = data["title"] + (": " + data["subtitle"] if data.get("subtitle") else "")
    year = re.search(r"\d{4}", data.get("publish_date", ""))
    return {"title": title, "surname": "", "year": int(year.group(0)) if year else None,
            "source": "Open Library"}


def openlibrary_isbn(isbn, cache):
    url = f"https://openlibrary.org/isbn/{re.sub(r'[^0-9Xx]', '', isbn)}.json"
    return json_lookup(url, cache, lambda data: [openlibrary_record(data)], by_id=True)


def page_shows_title(url, title, cache):
    """Status of the URL, and whether the page names the title."""
    r = fetch(url, cache, "text/html")
    if r["status"] != 200:
        return r["status"], False
    body = html.unescape(r["body"])
    heads = re.findall(r'<title[^>]*>(.*?)</title>|citation_title"\s+content="([^"]*)"', body, re.DOTALL)
    named = any(similar(h, title) >= 0.85 or plain(title) in plain(h) for pair in heads for h in pair if h)
    return 200, named or plain(title) in plain(re.sub(r"<[^>]+>", " ", body))


# ---------------------------------------------------------------- checks

def is_preprint(e):
    journal = plain(e.get("journal")).split()
    return not plain(e.get("booktitle")) and (not journal or journal[0] in ("arxiv", "corr"))


def check_entry(e, cache, arxiv_ids, unavailable):
    def lookup(host, records):
        if records is None:
            unavailable.add(host)
        return records

    def check_url(url, title):
        status, named = page_shows_title(url, title, cache)
        if status == -1:
            unavailable.add(urllib.parse.urlparse(url).netloc)
        return status, named

    def related(c):
        """The first author or half of the list agrees: the order and the list may have changed."""
        shared = sum(listed(n, c.get("authors") or []) for n in names)
        return not surname or not c["surname"] or c["surname"] == surname or (
            shared >= 2 and 2 * shared >= len(names))

    problems = []
    title, surname = e.get("title", ""), first_surname(e.get("author", ""))
    names, _ = surnames(e.get("author"))
    year = re.search(r"\d{4}", e.get("year", ""))
    year = int(year.group(0)) if year else None
    aid, doi, isbn, url = arxiv_id(e), e.get("doi"), e.get("isbn"), e.get("url")

    corporate = latex_name(e.get("author")).startswith("{") or not e.get("author")
    if not doi and not aid and not isbn and url and (
            corporate or "github.com" in url or "repository" in e.get("howpublished", "").lower()):
        status, _ = check_url(url, title)
        if status not in (200, -1):
            problems.append(f"URL does not answer ({status}): {url}")
        return problems

    id_results = []
    if doi:
        records = lookup("api.crossref.org", crossref_doi(doi, cache))
        id_results.append(records)
        if records == []:
            registered = lookup("doi.org", doi_registered(doi, cache))
            if registered is False:
                problems.append(f"DOI {doi} is not registered")
            elif registered is None:
                id_results.append(None)
    if aid:
        records = lookup(ARXIV_HOST, arxiv_ids[aid])
        id_results.append(records)
        if records == []:
            problems.append(f"arXiv {aid} not found")
    if isbn:
        id_results.append(lookup("openlibrary.org", openlibrary_isbn(isbn, cache)))

    s2 = None
    s2_checked = aid and arxiv_ids[aid] is None and not any(id_results)
    if s2_checked:
        s2 = lookup("api.semanticscholar.org", s2_arxiv(aid, cache))
        id_results.append(s2)

    by_id = [record for result in id_results if result for record in result]

    if by_id:
        best = max(by_id, key=lambda c: similar(c["title"], title))
        if similar(best["title"], title) < 0.85 and best["source"] != "Open Library":
            problems.append(f"{best['source']} identifier resolves to '{best['title']}'")
            return problems
    if not by_id or similar(best["title"], title) < 0.85:
        def same_work(c):
            return similar(c["title"], title) >= 0.85 and related(c)

        def fit(c):
            return (same_work(c), round(similar(c["title"], title), 2),
                    -abs(year - c["year"]) if year and c["year"] else -99)

        arxiv = lookup(ARXIV_HOST, arxiv_query(cache, title=title))
        title_results = [
            lookup("api.crossref.org", crossref_title(title, cache)),
            lookup("api.semanticscholar.org", s2_title(title, cache)),
            list(arxiv.values()) if arxiv is not None else None,
        ]
        if not any(same_work(c) for result in title_results if result for c in result):
            title_results += [lookup("dblp.org", dblp_title(title, cache)),
                              lookup("api2.openreview.net", openreview_title(title, cache))]
        candidates = [record for result in title_results if result for record in result]
        best = max(candidates, key=fit, default=None)
        if best is None or not same_work(best):
            if url:
                status, named = check_url(url, title)
                if status == -1 or (status == 200 and named):
                    return problems
            if any(result is None for result in id_results + title_results):
                unavailable.add(UNCONFIRMED)
                return problems
            if url:
                problems.append(f"not in any database, and its URL ({status}) does not show the title")
            elif best and similar(best["title"], title) >= 0.97:
                problems.append(f"first author '{surname}', but the only works of this title found are by others "
                                f"({best['source']}: '{best['surname']}', {best['year']})")
            else:
                problems.append("not found in any database" + (
                    f" (closest: {best['source']} '{best['title']}')" if best else ""))
            return problems
        same = [c for c in candidates if same_work(c) and similar(c["title"], title) >= 0.97] or [best]
    else:
        same = by_id

    if similar(best["title"], title) < 0.97:
        problems.append(f"title differs from {best['source']}: '{best['title']}'")
    if url and not is_preprint(e) and (page := official_page(url, title, cache)):
        same = page  # the venue's own page decides
    if not is_preprint(e) and not any(c.get("published") for c in same):
        # found as a preprint only: look for the published record, whose author list counts
        for host, search in (("api2.openreview.net", openreview_title), ("dblp.org", dblp_title),
                             ("api.crossref.org", crossref_title)):
            found = [c for c in lookup(host, search(title, cache)) or []
                     if c.get("published") and similar(c["title"], title) >= 0.97 and related(c)]
            if found:
                same = same + found
                break
    differ, decided = author_problems(e, same)
    if decided:
        problems += differ
    else:
        unavailable.add((OTHER_VERSION, *differ))
    def year_fits(c):
        # a paper often appears at its venue years after the preprint, never before it
        late = 3 if c["source"] == "arXiv" and not is_preprint(e) else 1
        return not c["year"] or -1 <= year - c["year"] <= late

    if year and best["year"] and not any(year_fits(c) for c in same):
        problems.append(f"year {year} but {best['source']} has {best['year']}")

    if aid and is_preprint(e):
        if not s2_checked:
            s2 = lookup("api.semanticscholar.org", s2_arxiv(aid, cache))
        if s2:
            venue = s2[0]["venue"]
            if venue and not is_preprint({"journal": venue}):
                problems.append(f"cited as arXiv, published at {venue} {s2[0]['year'] or ''}".rstrip())
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bib")
    ap.add_argument("--tex", nargs="*", help=".tex files or folders, to compare cited and listed keys")
    ap.add_argument("--cache", help="JSON file that keeps lookups between runs")
    ap.add_argument("--only", nargs="*", help="check only these keys")
    ap.add_argument("--by-hand", nargs="*", default=[], metavar="KEY: SOURCE", help="entries compared with a source by hand")
    args = ap.parse_args()
    by_hand = {k.strip(): v.strip() for k, _, v in (x.partition(":") for x in args.by_hand) if v.strip()}

    entries, dup_keys = parse_bib(pathlib.Path(args.bib).read_text(encoding="utf-8"))
    cache = {}
    if args.cache:
        try:
            cache = json.loads(pathlib.Path(args.cache).read_text())
        except (OSError, ValueError):
            pass
    problems = 0

    for k in dup_keys:
        problems += 1
        print(f"  duplicate key {k}")
    seen = {}
    for key, e in entries.items():
        for ident in filter(None, [e.get("doi", "").lower(), arxiv_id(e), plain(e.get("title"))]):
            if seen.setdefault(ident, key) != key:
                problems += 1
                print(f"  duplicate: {key} and {seen[ident]} ({ident})")

    if args.tex:
        cited = cited_keys(args.tex)
        for k in sorted(cited - set(entries)):
            problems += 1
            print(f"  cited but not in the .bib: {k}")
        for k in sorted(set(entries) - cited):
            print(f"  note: in the .bib but never cited: {k}")

    keys = args.only or list(entries)
    ids = [aid for key in keys if (aid := arxiv_id(entries[key]))]
    skipped = 0
    unavailable_hosts = set()
    unconfirmed, other_version = [], []
    if ids:
        print("Looking up arXiv identifiers in batches", file=sys.stderr, flush=True)
    try:
        arxiv_ids = arxiv_lookup_batches(ids, cache)
        def check(key):
            unavailable = set()
            return key, check_entry(entries[key], cache, arxiv_ids, unavailable), unavailable

        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            for index, (key, found, unavailable) in enumerate(pool.map(check, keys), 1):
                print(f"[{index}/{len(keys)}] {key}", file=sys.stderr, flush=True)
                for p in found:
                    problems += 1
                    print(f"  {key}: {p}")
                for item in [i for i in unavailable if isinstance(i, tuple)]:
                    unavailable.discard(item)
                    other_version.append(key)
                    for text in item[1:]:
                        print(f"  note: {key}: {text}")
                skipped += bool(unavailable)
                if UNCONFIRMED in unavailable:
                    unavailable.discard(UNCONFIRMED)
                    unconfirmed.append(key)
                if unavailable:
                    print(f"  note: {key}: lookups skipped at {', '.join(sorted(unavailable))}")
                unavailable_hosts.update(unavailable)
    finally:
        if args.cache:
            pathlib.Path(args.cache).write_text(json.dumps(cache))

    for host in sorted(unavailable_hosts):
        print(f"  note: {host} had lookups skipped (rate limited / unavailable)")
    for key in sorted({*unconfirmed, *other_version} & set(by_hand)):
        print(f"  note: {key}: checked by hand against {by_hand[key]}")
    unconfirmed, other_version = ([k for k in ks if k not in by_hand] for ks in (unconfirmed, other_version))
    if unconfirmed:
        print(f"  not confirmed, run again later or check by hand: {', '.join(unconfirmed)}")
    if other_version:
        print(f"  authors not checked against the version cited, compare by hand: {', '.join(other_version)}")
    print(f"{len(keys)} entries checked, {problems} problems, {len({*unconfirmed, *other_version})} left to check by hand")
    print(f"{skipped} entries had lookups skipped because a service was unavailable")
    sys.exit(1 if problems or unconfirmed or other_version else 0)


if __name__ == "__main__":
    main()
