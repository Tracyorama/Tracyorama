# GitHub stats next to the Kallisti apple

This guide adds a few GitHub lines to neofetch.
They show on the right, next to the Kallisti apple.

You get four lines:

- Your name and account age.
- Your repos and stars.
- Your commits and followers.
- Your top languages.

The stats come from the GitHub API. They are saved for one day, so neofetch stays fast.

## 1. Save the script

Paste this in Termux:

```
cat > ~/gh-stats.py <<'PYEOF'
import json, urllib.request, datetime, re, os, sys, time

CACHE = os.path.expanduser("~/.cache/gh-stats.txt")
TTL = 24 * 3600

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "gh-stats"})
    return urllib.request.urlopen(req, timeout=20)

def fetch():
    u = json.load(get("https://api.github.com/users/Tracyorama"))
    created = datetime.datetime.strptime(u["created_at"], "%Y-%m-%dT%H:%M:%SZ")
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    months = (now.year - created.year) * 12 + now.month - created.month - (1 if now.day < created.day else 0)
    y, m = divmod(months, 12)

    repos = json.load(get("https://api.github.com/users/Tracyorama/repos?per_page=100"))
    langs = {}
    stars = 0
    commits = 0
    for r in repos:
        stars += r["stargazers_count"]
        l = json.load(get(r["url"] + "/languages"))
        for k, v in l.items():
            langs[k] = langs.get(k, 0) + v
        resp = get(r["url"] + "/commits?per_page=1")
        link = resp.headers.get("Link", "")
        mm = re.search(r'[?&]page=(\d+)>; rel="last"', link)
        commits += int(mm.group(1)) if mm else len(json.load(resp))

    bio = (u.get("bio") or "").strip()
    name = bio or u["name"]
    return [
        "%s | %dy %dmo" % (name, y, m),
        "Repos %d | Stars %d" % (u["public_repos"], stars),
        "Commits %d | Followers %d" % (commits, u["followers"]),
        ", ".join(k for k, v in sorted(langs.items(), key=lambda x: -x[1])[:2]),
    ]

def read_cache():
    if os.path.exists(CACHE):
        return open(CACHE).read().strip()
    return ""

if os.path.exists(CACHE) and time.time() - os.path.getmtime(CACHE) < TTL:
    print(read_cache())
    sys.exit(0)

try:
    text = "\n".join(fetch())
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    open(CACHE, "w").write(text + "\n")
    print(text)
except Exception:
    old = read_cache()
    if old:
        print(old)
PYEOF
```

Run it once to check:

```
python3 ~/gh-stats.py
```

It prints four lines. If it prints nothing, wait an hour. GitHub allows only 60 free lookups an hour.

## 2. Add the lines to neofetch

Open the config:

```
nano ~/.config/neofetch/config.conf
```

In `print_info()`, under `info "Memory" memory`, add:

```
    info "GitHub" github_name
    info "Repos" github_repos
    info "Activity" github_activity
    info "Languages" github_langs
```

At the very end of the file, add:

```
get_github_stats() {
    [[ -n "$github_name" ]] && return
    out=$(python3 ~/gh-stats.py)
    github_name=$(printf '%s\n' "$out" | sed -n 1p)
    github_repos=$(printf '%s\n' "$out" | sed -n 2p)
    github_activity=$(printf '%s\n' "$out" | sed -n 3p)
    github_langs=$(printf '%s\n' "$out" | sed -n 4p)
}
get_github_name() { get_github_stats; }
get_github_repos() { get_github_stats; }
get_github_activity() { get_github_stats; }
get_github_langs() { get_github_stats; }
```

Save and exit Nano. Then run:

```
neofetch --ascii ~/kallisti.txt
```

The GitHub lines show under Memory.

## 3. Refresh the stats

The saved stats last one day. To get fresh ones now, delete the cache:

```
rm ~/.cache/gh-stats.txt
```

The next neofetch asks GitHub again.

## Notes

- If the Repos line reads odd, use `info "Code" github_repos` for the label.
- Each label needs its own `get_` function. That is why the four tiny functions exist at the bottom.
- The `[[ -n "$github_name" ]] && return` line stops the script from running four times.
- The script reads your public bio for the name. It falls back to your GitHub display name.
- No token is needed. The data is public.

## Files

- `~/gh-stats.py` - the stats script.
- `~/.cache/gh-stats.txt` - the saved stats, kept for one day.
