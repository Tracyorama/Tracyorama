#!/usr/bin/env python3
"""Print the GitHub profile card from the Tracyorama repo as text in the terminal.

It reads dark_mode.svg from the repo, so the picture and the stats are the same
as the card on the GitHub profile page.

Usage:
  python3 card.py              fits the card to the width of your screen
  python3 card.py --full       full size card, no shrinking
  python3 card.py --no-color   plain text, no colors
"""

import html
import os
import re
import shutil
import sys
import urllib.request

URL = "https://raw.githubusercontent.com/Tracyorama/Tracyorama/main/dark_mode.svg"
HERE = os.path.dirname(os.path.abspath(__file__))
LOCAL = os.path.join(HERE, "card.svg")

RESET = "\033[0m"
TEXT = re.compile(r'<text ([^>]*)>(.*?)</text>', re.S)
TSPAN = re.compile(r'<tspan fill="(#[0-9a-fA-F]{6})">(.*?)</tspan>', re.S)
ATTR = re.compile(r'(\w[\w:-]*)="([^"]*)"')


def fetch():
    try:
        with open(LOCAL) as f:
            return f.read()
    except Exception:
        pass
    req = urllib.request.Request(URL, headers={"User-Agent": "termux-card"})
    with urllib.request.urlopen(req, timeout=20) as r:
        svg = r.read().decode("utf-8", "replace")
    try:
        with open(LOCAL, "w") as f:
            f.write(svg)
    except Exception:
        pass
    return svg


def rgb(hexcolor, on):
    if not on:
        return ""
    h = hexcolor.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return "\033[38;2;%d;%d;%dm" % (r, g, b)


def segments(inner):
    if "<tspan" not in inner:
        return [(None, html.unescape(html.unescape(inner)))]
    out = []
    for fill, text in TSPAN.findall(inner):
        out.append((fill, html.unescape(html.unescape(text))))
    return out


def parse(svg):
    left, right = {}, {}
    els = []
    for attrs, inner in TEXT.findall(svg):
        a = dict(ATTR.findall(attrs))
        els.append((float(a.get("x", "0")), float(a.get("y", "0")), a.get("fill"), inner))
    art_ys = sorted(set(round(y, 1) for x, y, _, _ in els if x < 300))
    step = 9.6
    diffs = [round(b - a, 1) for a, b in zip(art_ys, art_ys[1:]) if b - a > 0.5]
    if diffs:
        step = min(diffs)
    base = min(y for _, y, _, _ in els)
    for x, y, fill, inner in els:
        parts = segments(inner)
        if fill and parts and parts[0][0] is None:
            parts = [(fill, parts[0][1])]
        slot = int(round((y - base) / step))
        target = left if x < 300 else right
        target[slot] = parts
    return left, right


def flatten(parts):
    return "".join(t for _, t in parts)


def shrink(text, keep):
    return "".join(text[i] for i in range(0, len(text), keep))


def main():
    on = not ("--no-color" in sys.argv or os.environ.get("NO_COLOR"))
    svg = fetch()
    left, right = parse(svg)

    rows = sorted(set(left) | set(right))
    art_w = max([len(flatten(v).rstrip()) for v in left.values()] or [0])
    st_w = max([len(flatten(v)) for v in right.values()] or [0])

    keep = 1
    if "--full" not in sys.argv:
        term_w = shutil.get_terminal_size((120, 40)).columns
        if term_w and art_w + 2 + st_w > term_w:
            room = max(24, term_w - st_w - 2)
            keep = max(1, -(-art_w // room))

    out = []
    for y in rows:
        l = left.get(y)
        r = right.get(y)
        art = flatten(l).rstrip() if l else ""
        if keep > 1 and art:
            art = shrink(art, keep)
        stat = r or []
        line = ""
        if art and l:
            fill = l[0][0] or "#c9d1d9"
            line += rgb(fill, on) + art + (RESET if on else "")
        line += " " * max(0, art_w // keep + 2 - len(art))
        for fill, text in stat:
            line += (rgb(fill, on) if fill else "") + text
        if on and stat:
            line += RESET
        out.append(line.rstrip())

    print("\n".join(out))


if __name__ == "__main__":
    main()
