#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright", "pillow"]
# ///
"""Turn a page that can be moved in time into a short video.

    uv run make_clip.py clip.html --out clip.mp4 [--cover cover.png@SECONDS] [--sheet sheet.png]

The page sets `window.duration` (seconds) and `window.seek(t)`, which draws the moment t and
nothing else: no timers, no CSS transitions. Every frame is then drawn on its own, so the
video is the same on every machine. `assets/clip.html` is an example to start from.
A page may also set `window.sound(ctx)`, which schedules its sounds in an audio context where
0 is the first frame. They are rendered apart from the picture and are in step with it.
--sheet lays eight moments side by side: look at it after every change.
Needs Chrome or Chromium, and ffmpeg.
"""

import argparse
import base64
import concurrent.futures
import io
import pathlib
import shutil
import subprocess
import sys
import tempfile

from PIL import Image
from playwright.sync_api import Error, sync_playwright

WORKERS = 4
SOUND = """async seconds => {
  if (!window.sound) return null;
  const rate = 48000, ctx = new OfflineAudioContext(2, Math.ceil(rate * seconds), rate);
  await window.sound(ctx);
  const buffer = await ctx.startRendering(), left = buffer.getChannelData(0), right = buffer.getChannelData(1);
  const out = new Float32Array(buffer.length * 2);
  for (let i = 0; i < buffer.length; i++) { out[2 * i] = left[i]; out[2 * i + 1] = right[i]; }
  const bytes = new Uint8Array(out.buffer); let text = "";
  for (let i = 0; i < bytes.length; i += 32768) text += String.fromCharCode(...bytes.subarray(i, i + 32768));
  return btoa(text);
}"""


def opened(p, path, size):
    """A page showing the clip, its length, and a function that draws one moment."""
    try:
        browser = p.chromium.launch(channel="chrome")
    except Error:
        browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": size[0], "height": size[1]}, device_scale_factor=1.5)
    faults = []
    page.on("pageerror", lambda e: faults.append(str(e)))
    page.goto(path.resolve().as_uri())
    page.evaluate("document.fonts.ready")
    length = page.evaluate("window.duration")
    if faults or not length:
        raise SystemExit(faults[0] if faults else "the page sets no window.duration")

    def shot(t, **options):
        page.evaluate("t => window.seek(t)", t)
        if faults:
            raise SystemExit(faults[0])
        return page.screenshot(**options)

    return length, shot, page


def draw(path, size, folder, times):
    """Draw some of the frames, in a browser of their own."""
    with sync_playwright() as p:
        _, shot, _ = opened(p, path, size)
        for number, t in times:
            shot(t, type="jpeg", quality=95, path=f"{folder}/{number:05d}.jpg")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--cover", metavar="FILE@SECONDS")
    ap.add_argument("--sheet", type=pathlib.Path)
    ap.add_argument("--size", default="1280x720", help="in CSS pixels; drawn at 1.5 times this size")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args()
    size = width, height = tuple(map(int, args.size.split("x")))
    if args.out and not shutil.which("ffmpeg"):
        sys.exit("needs ffmpeg")
    with sync_playwright() as p:
        length, shot, page = opened(p, args.page, size)
        sound = page.evaluate(SOUND, length) if args.out else None
        if args.sheet:
            frames = [Image.open(io.BytesIO(shot(length * (i + 0.5) / 8))).resize((width // 2, height // 2)) for i in range(8)]
            sheet = Image.new("RGB", (width + 10, 4 * (height // 2 + 10)), "#888")
            for i, frame in enumerate(frames):
                sheet.paste(frame, ((i % 2) * (width // 2 + 10), (i // 2) * (height // 2 + 10)))
            sheet.save(args.sheet)
        if args.cover:
            name, _, at = args.cover.rpartition("@")
            pathlib.Path(name).write_bytes(shot(float(at)))
    if args.out:
        count = round(length * args.fps)
        frames = [(i, i / args.fps) for i in range(count)]
        with tempfile.TemporaryDirectory() as folder, concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
            list(pool.map(lambda n: draw(args.page, size, folder, frames[n::WORKERS]), range(WORKERS)))
            audio = []
            if sound:
                pathlib.Path(folder, "sound.raw").write_bytes(base64.b64decode(sound))
                audio = ["-f", "f32le", "-ar", "48000", "-ac", "2", "-i", f"{folder}/sound.raw", "-c:a", "aac", "-b:a", "160k"]
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(args.fps), "-i", f"{folder}/%05d.jpg", *audio,
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709",
                            "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "21", "-movflags", "+faststart", f"{folder}/clip.mp4"], check=True)
            args.out.unlink(missing_ok=True)  # a new file: a player that has the old one open would freeze
            shutil.move(f"{folder}/clip.mp4", args.out)
        print(f"{args.out}: {length:g} s, {count} frames, {args.out.stat().st_size / 2**20:.1f} MB{', with sound' if sound else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
