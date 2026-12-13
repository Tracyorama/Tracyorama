#!/usr/bin/env python3
"""Print a GitHub profile card in the terminal: Octocat art on top, stats below.
Needs python3 and network. No extra packages.
Art comes from art.txt next to this script. Swap that file to change the picture.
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
LINE = 44

RESET = "\033[0m"
DIM = "\033[38;5;244m"
LABEL = "\033[38;5;215m"
VALUE = "\033[38;5;252m"
HEAD = "\033[38;5;81m"
NUM = "\033[38;5;114m"


def color_on():
    return not os.environ.get("NO_COLOR") and sys.stdout.isatty()


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "termux-card", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r), r.headers.get("Link", "")


def commits_in(owner, repo, branch):
    _, link = get("https://api.github.com/repos/%s/%s/commits?per_page=1&sha=%s" % (owner, repo, branch))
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


def main():
    c = color_on()
    data = load()

    art = ""
    art_path = os.path.join(HERE, "art.txt")
    if os.path.exists(art_path):
        with open(art_path) as f:
            art = f.read().rstrip("\n")

    out = []
    bar = "-" * LINE
    if c:
        out.append(HEAD + USER + "@github" + RESET)
        out.append(DIM + bar + RESET)
    else:
        out.append(USER + "@github")
        out.append(bar)

    if art:
        for line in art.split("\n"):
            out.append("  " + line.rstrip())

    if c:
        out.append(DIM + bar + RESET)
        out.append(HEAD + "github stats" + RESET)
    else:
        out.append(bar)
        out.append("github stats")

    def row(label, value, num=False):
        left = ". " + label + ": "
        dots = "." * max(3, LINE - len(left) - len(str(value)))
        if c:
            out.append(LABEL + left + DIM + dots + RESET + (NUM if num else VALUE) + " " + str(value) + RESET)
        else:
            out.append(left + dots + " " + str(value))

    row("Uptime", uptime(data["created"]))
    row("Location", data["location"])
    row("Company", data["company"])
    row("Website", data["blog"])
    row("Twitter", data["twitter"])

    if c:
        out.append(DIM + bar + RESET)
    else:
        out.append(bar)

    row("Repos", data["repos"], True)
    row("Stars", data["stars"], True)
    row("Forks", data["forks"], True)
    row("Commits", data["commits"], True)
    row("Followers", data["followers"], True)
    row("Top repo", data["top"])

    print("\n".join(out))


if __name__ == "__main__":
    main()
