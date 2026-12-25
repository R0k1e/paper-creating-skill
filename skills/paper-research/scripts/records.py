"""Read the files of a research folder: `## ID: text`, then `- field: value` lines."""

import pathlib
import re

FILES = ("claims", "runs", "related", "decisions", "brief")
HEAD = re.compile(r"##\s+([A-Z]\d+)\s*:\s*(.+)")
FIELD = re.compile(r"-\s+([a-z][a-z ]*?)\s*:\s*(.*)")


class Entry:
    def __init__(self, ident, text, file):
        self.id, self.text, self.file, self.fields = ident, text.strip(), file, {}

    def all(self, name):
        return [v for v in self.fields.get(name, []) if v]

    def get(self, name):
        """The first value; `unknown` is a gap like an empty one."""
        value = next(iter(self.all(name)), "")
        return "" if value.lower().rstrip(".") == "unknown" else value

    def ids(self, name):
        return re.findall(r"\b[A-Z]\d+\b", " ".join(self.all(name)))


def load(folder):
    """id -> Entry, and a list of what could not be read."""
    entries, faults = {}, []
    for name in FILES:
        path = pathlib.Path(folder, f"{name}.md")
        if not path.exists():
            if name != "brief":
                faults.append(f"{path.name} is missing")
            continue
        entry = last = None
        code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            code ^= line.startswith("```")
            head, field = HEAD.match(line), FIELD.match(line)
            if code:
                continue
            if head:
                if head[1] in entries:
                    faults.append(f"{path.name}: {head[1]} is used twice")
                entry, last = Entry(head[1], head[2], path.name), None
                entries[head[1]] = entry
            elif entry and field:
                last = entry.fields.setdefault(field[1], [])
                last.append(field[2].strip())
            elif last and line.startswith("  ") and line.strip():
                last[-1] = f"{last[-1]} {line.strip()}".strip()
            else:
                last = None
    return entries, faults
