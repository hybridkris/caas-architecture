#!/usr/bin/env python3
"""Build index.html for the CaaS reference architecture.

Server-renders the whole page: the layer diagram is static SVG and every detail
section is present in the DOM, so the page needs no JavaScript and no CDN. The
previous version pulled React, ReactDOM and Babel-standalone from a CDN and
transpiled JSX in the browser on every load.

Content lives in architecture.json. Deterministic: no clock, no build date.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

A = json.load(open(os.path.join(ROOT, "scripts", "architecture.json")))
TPL = open(os.path.join(ROOT, "scripts", "caas_template.html")).read()
TOKENS = open(os.path.join(ROOT, "scripts", "tokens.css")).read()


def esc(s):
    return html.escape(s).encode("ascii", "xmlcharrefreplace").decode("ascii")


# ---- diagram --------------------------------------------------------------
svg = []
for b in A["blocks"]:
    x, y, w, h, s = b["x"], b["y"], b["w"], b["h"], b["step"]
    svg.append(f'<a class="blk" href="#{b["id"]}" aria-label="{esc(b["title"])}">')
    svg.append(f'<title>{esc(b["title"])}</title>')
    svg.append(f'<rect class="blk-bg" x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>')
    svg.append(f'<rect class="blk-rule s{s}" x="{x}" y="{y}" width="{w}" height="3"/>')
    svg.append(f'<text class="blk-t s{s}" x="{x + 14}" y="{y + 26}">{esc(b["title"])}</text>')
    svg.append(f'<text class="blk-s" x="{x + 14}" y="{y + 41}">{esc(b["subtitle"])}</text>')
    for i, it in enumerate(b["items"]):
        svg.append(f'<text class="blk-i" x="{x + 14}" y="{y + 62 + i * 16}">{esc(it)}</text>')
    svg.append('</a>')

for a in A["arrows"]:
    mid = (a["y1"] + a["y2"]) / 2
    svg.append(f'<line class="arw s{a["step"]}" x1="{a["x1"]}" y1="{a["y1"]}" '
               f'x2="{a["x2"]}" y2="{a["y2"]}" marker-end="url(#tip{a["step"]})"/>')
    svg.append(f'<text class="arw-l" x="{a["x1"] + 8}" y="{mid + 3}">{esc(a["label"])}</text>')

for bd in A["bands"]:
    svg.append(f'<text class="band" x="853" y="{bd["y"]}" '
               f'transform="rotate(-90, 853, {bd["y"]})">{esc(bd["label"])}</text>')

markers = "".join(
    f'<marker id="tip{s}" markerWidth="7" markerHeight="6" refX="7" refY="3" orient="auto">'
    f'<path class="s{s}" d="M0 0 L7 3 L0 6 Z"/></marker>' for s in (1, 2, 3, 4))

# ---- detail sections ------------------------------------------------------
details = []
for b in A["blocks"]:
    cols = "".join(
        f'<div class="col"><h3>{esc(sec["heading"])}</h3><ul>'
        + "".join(f'<li>{esc(p)}</li>' for p in sec["points"])
        + '</ul></div>' for sec in b["sections"])
    details.append(
        f'<section class="detail s{b["step"]}" id="{b["id"]}">'
        f'<h2>{esc(b["detail"])}</h2>'
        f'<div class="cols">{cols}</div></section>')

out = (TPL.replace("/*TOKENS*/", TOKENS)
          .replace("<!--MARKERS-->", markers)
          .replace("<!--DIAGRAM-->", "\n".join(svg))
          .replace("<!--DETAILS-->", "\n".join(details)))

for marker in ("/*TOKENS*/", "<!--MARKERS-->", "<!--DIAGRAM-->", "<!--DETAILS-->"):
    assert marker not in out, f"unfilled placeholder {marker}"
non_ascii = sorted({c for c in out if ord(c) > 127})
assert not non_ascii, f"non-ASCII characters present: {non_ascii}"

path = os.path.join(ROOT, "index.html")
open(path, "w").write(out)
print(f"wrote {path}  {len(out)} bytes  "
      f"({len(A['blocks'])} layers, {sum(len(b['sections']) for b in A['blocks'])} sections)")
