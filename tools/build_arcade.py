#!/usr/bin/env python3
"""Copies the Kanek Sports Arcade front end into ./arcade for the soft-AR demo.

Usage: python3 tools/build_arcade.py /path/to/kanek-sports-arcade

What it changes in the copy (the arcade repo itself is never touched):
  - the server health check points at a path that does not exist, so the page always runs in its
    built-in offline mode: no sign-in, no calls to the arcade server, nothing saved to the arcade
  - game packs and icons load from relative paths (the demo lives in a sub-folder on GitHub Pages)
  - an embed block is added: with ?embed in the URL the page opens straight to one game or to a
    picker of the offered games, hides menus and replay buttons, sets the player look, and reports
    round events to the demo page around it
Also extracts the arcade's display font so the demo page can use it.
"""
import base64, re, shutil, sys
from pathlib import Path

src = Path(sys.argv[1] if len(sys.argv) > 1 else "../kanek-sports-arcade").resolve()
root = Path(__file__).resolve().parent.parent
out = root / "arcade"
out.mkdir(exist_ok=True)

html = (src / "index.html").read_text(encoding="utf-8")

def sub(old, new, count=None):
    global html
    n = html.count(old)
    if n == 0 or (count is not None and n != count):
        raise SystemExit(f"patch target not found as expected ({n}x): {old[:60]!r}")
    html = html.replace(old, new)

sub('fetch("/api/health"', 'fetch("api-disabled/health"', 1)
sub('s.src="/pack-"', 's.src="pack-"', 1)
for name in ["apple-touch-icon.png", "favicon-32.png", "favicon.ico", "site.webmanifest", "privacy.html", "terms.html"]:
    html = html.replace(f'href="/{name}"', f'href="{name}"').replace(f'"/{name}', f'"{name}')
sub('href="https://www.kanekarcade.com/"', 'href="#"', 1)
html = html.replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)

embed = (root / "tools" / "embed.html").read_text(encoding="utf-8")
idx = html.rfind("</body>")
if idx < 0:
    raise SystemExit("no </body> in the arcade page")
html = html[:idx] + embed + "\n" + html[idx:]
(out / "index.html").write_text(html, encoding="utf-8")

copied = 0
for f in sorted(src.glob("pack-*.js")):
    shutil.copy2(f, out / f.name); copied += 1
for name in ["favicon.ico", "favicon-16.png", "favicon-32.png", "apple-touch-icon.png", "icon-192.png", "logo-white.png"]:
    if (src / name).exists():
        shutil.copy2(src / name, out / name)

# the arcade's display font (Bungee, SIL Open Font License) for the demo page
m = re.search(r"@font-face\{font-family:'Bungee';src:url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)", html)
if m:
    (root / "assets").mkdir(exist_ok=True)
    (root / "assets" / "bungee.woff2").write_bytes(base64.b64decode(m.group(1)))
if (src / "logo-white.png").exists():
    (root / "assets").mkdir(exist_ok=True)
    shutil.copy2(src / "logo-white.png", root / "assets" / "logo-white.png")

print(f"arcade/index.html written, {copied} packs copied")
