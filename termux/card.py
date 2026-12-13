#!/usr/bin/env python3
"""Print a GitHub profile card in the terminal: Octocat art on the left, stats on the right.

Needs python3 and network. No extra packages.
Art comes from art.txt next to this script. Swap that file to change the picture.

Usage:
  python3 card.py            auto: side by side if the screen is wide enough
  python3 card.py --wide     force side by side
  python3 card.py --narrow   force stacked (art on top, stats below)
  python3 card.py --no-color plain text, no colors
"""

import json
import os
import re
import sys
import time
import urllib.request

USER = "Tracyorama"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, ".cache.json")
CACHE_TTL = 1800
SW = 40

RESET = "\033[0m"
DIM = "\033[38;5;244m"
LABEL = "\033[38;5;215m"
VALUE = "\033[38;5;252m"
HEAD = "\033[38;5;81m"
NUM = "\033[38;5;114m"

ANSI = re.compile("\033\\[[0-9;]*m")


def plain(text):
    return ANSI.sub("", text)


def color_on():
    if "--no-color" in sys.argv or os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def get(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "termux-card", "Accept": "application/vnd.github+json"}
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r), r.headers.get("Link", "")


def commits_in(owner, repo, branch):
    _, link = get(
        "https://api.github.com/repos/%s/%s/commits?per_page=1&sha=%s" % (owner, repo, branch)
    )
    m = re.search(r'[?&]page=(\d+)>; rel="last"', link)
    return int(m.group(1)) if m else 1


def collect():
    user, _ = get("https://api.github.com/users/%s" % USER)
    repos, _ = get("https://api.github.com/users/%s/repos?per_page=100&type=owner" % USER)
    stars = forks = commits = 0
    top = ("", 0)
    for r in repos:
        stars += r.get("stargazers_count", 0)
        forks += r.get("forks_count", 0)
        try:
            commits += commits_in(USER, r["name"], r.get("default_branch") or "main")
        except Exception:
            pass
        if r.get("stargazers_count", 0) >= top[1]:
            top = (r["name"], r.get("stargazers_count", 0))
    return {
        "created": user.get("created_at", ""),
        "location": user.get("location") or "-",
        "company": user.get("company") or "-",
        "blog": (user.get("blog") or "-").replace("https://", "").replace("http://", ""),
        "twitter": "@" + user["twitter_username"] if user.get("twitter_username") else "-",
        "repos": user.get("public_repos", 0),
        "stars": stars,
        "forks": forks,
        "followers": user.get("followers", 0),
        "commits": commits,
        "top": (top[0] + (" (%d)" % top[1] if top[1] else "")) if top[0] else "-",
    }


def load():
    try:
        if time.time() - os.path.getmtime(CACHE) < CACHE_TTL:
            with open(CACHE) as f:
                return json.load(f)
    except Exception:
        pass
    data = collect()
    try:
        with open(CACHE, "w") as f:
            json.dump(data, f)
    except Exception:
        pass
    return data


def uptime(created):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", created or "")
    if not m:
        return "-"
    y, mo, d = (int(x) for x in m.groups())
    now = time.gmtime()
    years = now.tm_year - y
    months = now.tm_mon - mo
    if now.tm_mday < d:
        months -= 1
    if months < 0:
        years -= 1
        months += 12
    parts = []
    if years:
        parts.append("%d year%s" % (years, "" if years == 1 else "s"))
    parts.append("%d month%s" % (months, "" if months == 1 else "s"))
    return ", ".join(parts)


def row(c, label, value, num=False):
    left = ". " + label + ": "
    dots = "." * max(3, SW - len(left) - len(str(value)))
    if c:
        tint = NUM if num else VALUE
        return LABEL + left + DIM + dots + RESET + tint + " " + str(value) + RESET
    return left + dots + " " + str(value)


def main():
    c = color_on()
    data = load()

    art = ""
    art_path = os.path.join(HERE, "art.txt")
    if os.path.exists(art_path):
        with open(art_path) as f:
            art = f.read().rstrip("\n")

    art_lines = ["  " + l.rstrip() for l in art.split("\n")] if art else []
    art_w = max([len(plain(x)) for x in art_lines]) if art_lines else 0
    bar_a = "-" * art_w
    bar_s = "-" * SW

    stats = [
        row(c, "Uptime", uptime(data["created"])),
        row(c, "Location", data["location"]),
        row(c, "Company", data["company"]),
        row(c, "Website", data["blog"]),
        row(c, "Twitter", data["twitter"]),
    ]
    nums = [
        row(c, "Repos", data["repos"], True),
        row(c, "Stars", data["stars"], True),
        row(c, "Forks", data["forks"], True),
        row(c, "Commits", data["commits"], True),
        row(c, "Followers", data["followers"], True),
        row(c, "Top repo", data["top"]),
    ]

    try:
        term_w = os.get_terminal_size().columns
    except Exception:
        term_w = 0

    need = art_w + 2 + SW + 4
    wide = bool(art_lines)
    if "--narrow" in sys.argv:
        wide = False
    elif "--wide" in sys.argv:
        wide = True
    elif term_w and term_w < need:
        wide = False

    head = USER + "@github"
    lines = []
    if c:
        lines.append(HEAD + head + RESET)
        lines.append(DIM + "-" * len(head) + RESET)
    else:
        lines.append(head)
        lines.append("-" * len(head))

    if wide:
        left_col = ["  " + bar_a] + art_lines
        right_col = ["  " + bar_s] + ["  " + x for x in stats]
        right_col += ["  " + "-" * SW] + ["  " + x for x in nums]
        pad = art_w + 2
        for i in range(max(len(left_col), len(right_col))):
            a = left_col[i] if i < len(left_col) else ""
            b = right_col[i] if i < len(right_col) else ""
            fill = " " * max(0, pad - len(plain(a)))
            lines.append(a + fill + b)
    else:
        if art_lines:
            lines.append("  " + bar_a)
            lines += art_lines
            lines.append("  " + bar_a)
        if c:
            lines.append(HEAD + "github stats" + RESET)
            lines.append(DIM + bar_s + RESET)
        else:
            lines.append("github stats")
            lines.append(bar_s)
        lines += stats
        if c:
            lines.append(DIM + bar_s + RESET)
        else:
            lines.append(bar_s)
        lines += nums

    print("\n".join(lines))


if __name__ == "__main__":
    main()
