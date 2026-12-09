#!/usr/bin/env python3
"""build.py: make allenbw.github.io from site.json, with nothing but Python's standard library.

    python3 -I build.py          # writes index.html and the old addresses' pages beside it

The page is the projects in site.json, newest first; the words on each card are
the project's own line from allenmanzanowight.com. The watch faces' site was
this whole host until 2026-12-09 and is now /garmin/ (the repo AllenBW/garmin);
every address it had still lands: a short address (/soon, /neon, /random ...)
is a page here that goes on to the same one under /garmin/, and a link to a
place on the old page (/#face-sign, /#family-neon) is sent on by the page itself.
"""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://allenbw.github.io/"
# Every short address the faces' site had at the root, now under /garmin/ (its tools/site.py, paths())
OLD = ["soon", "pro", "new", "random", "neon", "neonpro", "terrain", "sky", "picture", "whole", "everyday", "jobs"]


def e(s):
    return html.escape(s, quote=True)


def card(p):
    # every card has a picture, 960 x 600, which opens the project's repository: its alt says so first
    repos = [l["href"] for l in p["links"] if l["href"].startswith("https://github.com/AllenBW/")]
    if len(repos) != 1:
        raise SystemExit(f"build.py: {p['key']} has {len(repos)} repositories to send its picture to; give it one")
    if not (HERE / "img" / f"{p['img']}.jpg").exists():
        raise SystemExit(f"build.py: {p['key']}'s picture img/{p['img']}.jpg is missing")
    links = "".join(f'<li><a href="{e(l["href"])}">{e(l["label"])}</a></li>' for l in p["links"])
    return f"""
    <article class="card" id="{e(p["key"])}">
      <a class="shot" href="{e(repos[0])}"><img src="img/{e(p["img"])}.jpg" alt="{e(p["name"])} on GitHub. {e(p["alt"])}" width="960" height="600" loading="lazy"></a>
      <div class="words">
        <h2>{e(p["name"])}</h2>
        <p>{e(p["want"])}</p>
        <ul class="links">{links}</ul>
      </div>
    </article>"""


def earlier(x):
    figs = "".join(f'<li><a href="{e(f["href"])}"><span class="n">{e(f["n"])}</span><span class="what">{e(f["label"])}</span></a></li>'
                   for f in x["figures"])
    return f"""
  <section class="earlier" aria-labelledby="earlier">
    <h2 id="earlier">{e(x["title"])}</h2>
    <p>{e(x["intro"])}</p>
    <ul class="figures">{figs}</ul>
  </section>"""


def page(s):
    for p in s["projects"]:
        if len(p["links"]) > 2:
            raise SystemExit(f"build.py: {p['key']} has {len(p['links'])} links; a card has two at most")
    cards = "".join(card(p) for p in s["projects"])
    intro = e(s["intro"]).replace(e(s["home"]["label"]), f'<a href="{e(s["home"]["href"])}">{e(s["home"]["label"])}</a>')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s["name"])} ({e(s["title"])})</title>
<meta name="description" content="{e(s["intro"])}">
<link rel="canonical" href="{URL}">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="{URL}icon-512.png">
<script>
  // a link to a place on the faces' page, from when it was this whole host, goes on to it there
  (function () {{
    var h = location.hash.slice(1);
    var mine = {json.dumps([p["key"] for p in s["projects"]] + ["earlier"])};
    if (h && mine.indexOf(h) < 0) location.replace("/garmin/#" + h);
  }})();
</script>
<style>
  :root {{ --bg: #0a0a0b; --card: #131316; --line: #24242a; --text: #f1ece4; --soft: #cfc8bd; --dim: #9a948b; --accent: #f2c46b; }}
  * {{ box-sizing: border-box; }}
  html {{ background: var(--bg); }}
  body {{ margin: 0; background: var(--bg); color: var(--text); font: 17px/1.6 ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
         -webkit-font-smoothing: antialiased; }}
  main {{ max-width: 1080px; margin: 0 auto; padding: clamp(48px, 9vw, 112px) 16px 56px; }}
  a {{ color: var(--accent); text-decoration-thickness: 1px; text-underline-offset: 4px; }}
  a:hover {{ text-decoration-thickness: 2px; }}
  a:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 4px; }}
  header .handle {{ margin: 0; color: var(--dim); font-size: 15px; letter-spacing: 0.14em; text-transform: uppercase; }}
  header h1 {{ margin: 10px 0 0; font-size: clamp(42px, 8vw, 84px); line-height: 1.02; letter-spacing: -0.035em; font-weight: 750; }}
  header .intro {{ margin: 22px 0 0; max-width: 34em; font-size: clamp(18px, 2.2vw, 21px); color: var(--soft); }}
  .grid {{ list-style: none; display: grid; gap: clamp(18px, 2.6vw, 28px); margin: clamp(48px, 7vw, 80px) 0 0; padding: 0;
           grid-template-columns: 1fr; }}
  @media (min-width: 760px) {{ .grid {{ grid-template-columns: 1fr 1fr; }} }}
  .card {{ display: flex; flex-direction: column; background: var(--card); border: 1px solid var(--line); border-radius: 18px; overflow: hidden; }}
  .shot {{ display: block; border-bottom: 1px solid var(--line); }}
  .shot img {{ display: block; width: 100%; height: auto; aspect-ratio: 8 / 5; transition: opacity 0.2s; }}
  .shot:hover img {{ opacity: 0.86; }}
  .shot:focus-visible {{ outline-offset: -3px; border-radius: 18px 18px 0 0; }}
  .words {{ display: flex; flex-direction: column; flex: 1; padding: 22px 26px 24px; }}
  .card h2 {{ margin: 0; font-size: 24px; line-height: 1.25; letter-spacing: -0.01em; }}
  .card p {{ margin: 10px 0 0; color: var(--soft); }}
  .links {{ list-style: none; display: flex; flex-wrap: wrap; gap: 6px 22px; margin: auto 0 0; padding: 18px 0 0; font-size: 15.5px; }}
  .earlier {{ margin-top: clamp(56px, 8vw, 96px); padding-top: 32px; border-top: 1px solid var(--line); }}
  .earlier h2 {{ margin: 0; color: var(--dim); font-size: 15px; font-weight: 500; letter-spacing: 0.14em; text-transform: uppercase; }}
  .earlier p {{ margin: 10px 0 0; color: var(--soft); font-size: clamp(18px, 2.2vw, 21px); }}
  .figures {{ list-style: none; display: flex; flex-wrap: wrap; gap: 18px clamp(32px, 6vw, 72px); margin: 26px 0 0; padding: 0; }}
  .figures a {{ display: block; text-decoration: none; color: var(--text); }}
  .figures .n {{ display: block; font-size: clamp(40px, 6vw, 60px); font-weight: 700; line-height: 1; letter-spacing: -0.03em; }}
  .figures .what {{ display: block; margin-top: 8px; color: var(--accent); font-size: 15.5px; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }}
  .figures a:hover .what {{ text-decoration-thickness: 2px; }}
  footer {{ margin-top: clamp(48px, 7vw, 80px); padding-top: 22px; border-top: 1px solid var(--line); color: var(--dim); font-size: 15px;
            display: flex; flex-wrap: wrap; gap: 8px 24px; }}
  @media (prefers-reduced-motion: reduce) {{ .shot img {{ transition: none; }} }}
</style>
</head>
<body>
<main>
  <header>
    <p class="handle">{e(s["title"])}</p>
    <h1>{e(s["name"]).replace("-", "&#8209;")}</h1>
    <p class="intro">{intro}</p>
  </header>
  <div class="grid">{cards}
  </div>{earlier(s["earlier"]) if s.get("earlier") else ""}
  <footer>
    <a href="{e(s["github"]["href"])}">{e(s["github"]["label"])}</a>
    <a href="{e(s["home"]["href"])}">{e(s["home"]["label"])}</a>
  </footer>
</main>
</body>
</html>
"""


def onward(name):
    """An old short address of the faces' site: the same one under /garmin/"""
    to = f"/garmin/{name}/"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved to {to}</title>
<link rel="canonical" href="{URL}garmin/{name}/">
<meta http-equiv="refresh" content="0; url={to}">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="dark">
<style>body {{ background: #0b0b0c; color: #ece7df; font: 16px system-ui, sans-serif; padding: 32px 16px; }} a {{ color: #f2c46b; }}</style>
<script>location.replace("{to}" + location.hash);</script>
</head>
<body><a href="{to}">The watch faces are at {URL}garmin/</a></body>
</html>
"""


def main():
    s = json.loads((HERE / "site.json").read_text())
    (HERE / "index.html").write_text(page(s))
    for name in OLD:
        (HERE / name).mkdir(exist_ok=True)
        (HERE / name / "index.html").write_text(onward(name))
    (HERE / ".nojekyll").write_text("")
    print("index.html and", len(OLD), "old addresses")


if __name__ == "__main__":
    main()
