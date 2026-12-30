#!/usr/bin/env python3
"""Usage: python scripts/portfolio.py USERNAME [--repos a,b,c]
Writes README.md and animated cards from live GitHub data."""
import argparse, hashlib, json, os, re, textwrap, urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

def api(path):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio"}
    if os.getenv("GITHUB_TOKEN"): h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com" + path, headers=h)) as r:
        return json.load(r)

COLORS = {"Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "HTML": "#e34c26", "C++": "#f34b7d"}
STAR = "M8 .5l2.3 4.7 5.2.8-3.8 3.6.9 5.2L8 12.4l-4.6 2.4.9-5.2L.5 6l5.2-.8z"

def card(r, i):
    desc_text = (r["description"] or "").replace("AI agent", "agent").replace(" AI ", " ")
    lines = textwrap.wrap(desc_text, 48)
    if len(lines) > 3: lines = lines[:3]; lines[2] = lines[2][:45].rstrip() + "…"
    desc = "".join(f'<text x="24" y="{78+n*22}" class="d">{escape(l)}</text>' for n, l in enumerate(lines))
    x, meta = 24, ""
    if r["language"]:
        meta += f'<circle cx="30" cy="163" r="6" fill="{COLORS.get(r["language"], "#8b949e")}"/><text x="42" y="168" class="m">{escape(r["language"])}</text>'
        x = 60 + len(r["language"]) * 8
    meta += f'<path transform="translate({x},155)" d="{STAR}" fill="#e3b341"/><text x="{x+22}" y="168" class="m">{r["stargazers_count"]}</text>'
    f = r["forks_count"]
    meta += f'<text x="{x+52}" y="168" class="m">{f} fork{"" if f == 1 else "s"}</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="190" viewBox="0 0 400 190">
<style>text{{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif}}.t{{font-size:21px;font-weight:700;fill:#f0f6fc}}.d{{font-size:14.5px;fill:#c9d1d9}}.m{{font-size:13px;fill:#9da7b3}}
.run{{stroke-dasharray:14 86;animation:run 6s linear infinite;animation-delay:-{i}s}}@keyframes run{{to{{stroke-dashoffset:-100}}}}
@media (prefers-reduced-motion:reduce){{.run{{animation:none}}}}</style>
<rect x="2" y="2" width="396" height="186" rx="14" fill="#161b22" stroke="#30363d" stroke-width="2"/>
<rect class="run" x="2" y="2" width="396" height="186" rx="14" pathLength="100" fill="none" stroke="#2dd4bf" stroke-width="2"/>
<text x="24" y="44" class="t">{escape(r["name"])}</text>{desc}{meta}</svg>'''

def main():
    p = argparse.ArgumentParser(); p.add_argument("username"); p.add_argument("--repos", default="")
    a = p.parse_args(); u = a.username
    user = api(f"/users/{u}")
    repos, page = [], 1
    while True:
        batch = api(f"/users/{u}/repos?per_page=100&page={page}"); repos += batch; page += 1
        if len(batch) < 100: break
    by = {r["name"].lower(): r for r in repos}
    top = [by[n.strip().lower()] for n in a.repos.split(",") if n.strip().lower() in by]
    if not top:
        own = [r for r in repos if not r["fork"] and r["description"] and r["name"].lower() != u.lower()]
        top = sorted(own, key=lambda r: (r["stargazers_count"], r["forks_count"], r["pushed_at"]), reverse=True)[:6]
    site = user.get("blog") or (by.get(u.lower()) or {}).get("homepage") or ""
    if site and not site.startswith("http"): site = "https://" + site
    out = Path(".github/portfolio"); out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.svg"): old.unlink()
    cards = []
    for i, r in enumerate(top):
        svg = card(r, i); f = out / f'{r["name"].lower()}-{hashlib.sha1(svg.encode()).hexdigest()[:8]}.svg'
        f.write_text(svg, encoding="utf-8")
        alt = escape(f'{r["name"]}: {(r["description"] or "").replace("AI agent", "agent")}', {'"': "&quot;"})
        cards.append(f'<a href="{r["html_url"]}"><img src="{f.as_posix()}" width="400" alt="{alt}"></a>')
    md = f'<h1 align="center">{escape(user.get("name") or u)}</h1>\n\n'
    if site: md += f'<p align="center"><a href="{site}">{escape(re.sub(r"^https?://", "", site).rstrip("/"))}</a></p>\n\n'
    md += '<p align="center">\n' + "\n".join(cards) + "\n</p>\n"
    if Path("MINECRAFT.md").exists(): md += '\n<p align="center"><a href="MINECRAFT.md">Minecraft edition</a></p>\n'
    Path("README.md").write_text(md, encoding="utf-8")
    print(md)
    for r in top: print(r["name"], r["language"], r["stargazers_count"], r["forks_count"])

if __name__ == "__main__": main()
