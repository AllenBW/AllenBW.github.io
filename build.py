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
    img = ""
    if p.get("img"):
        # the picture opens the project's repository: its alt says so first, then what it shows
        repos = [l["href"] for l in p["links"] if l["href"].startswith("https://github.com/AllenBW/")]
        if len(repos) != 1:
            raise SystemExit(f"build.py: {p['key']} has a picture and {len(repos)} repositories to send it to; give it one")
        img = (f'<a class="shot" href="{e(repos[0])}"><img src="img/{e(p["img"])}.jpg" '
               f'alt="{e(p["name"])} on GitHub. {e(p["alt"])}" width="720" height="450" loading="lazy"></a>')
    links = "".join(f'<li><a href="{e(l["href"])}">{e(l["label"])}</a></li>' for l in p["links"])
    return f"""
    <article class="card" id="{e(p["key"])}">
      {img}
      <div class="words">
        <h2>{e(p["name"])}</h2>
        <p>{e(p["want"])}</p>
        <ul class="links">{links}</ul>
      </div>
    </article>"""


def page(s):
    cards = "".join(card(p) for p in s["projects"])
    earlier = ""
    if s.get("earlier"):          # the open-source work before these: merged pull requests upstream, counted on GitHub
        ln = "".join(f'<li><a href="{e(l["href"])}">{e(l["label"])}</a></li>' for l in s["earlier"]["links"])
        earlier = f'<section class="earlier"><p>{e(s["earlier"]["intro"])}</p><ul class="links">{ln}</ul></section>' 
    intro = e(s["intro"]).replace(e(s["home"]["label"]), f'<a href="{e(s["home"]["href"])}">{e(s["home"]["label"])}</a>')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s["title"])}: {e(s["name"])}</title>
<meta name="description" content="{e(s["intro"])}">
<link rel="canonical" href="{URL}">
<meta name="color-scheme" content="dark">
<script>
  // a link to a place on the faces' page, from when it was this whole host, goes on to it there
  (function () {{
    var h = location.hash.slice(1);
    var mine = {json.dumps([p["key"] for p in s["projects"]])};
    if (h && mine.indexOf(h) < 0) location.replace("/garmin/#" + h);
  }})();
</script>
<style>
  :root {{ --bg: #0b0b0c; --card: #151517; --line: #2a2a2e; --text: #ece7df; --dim: #a8a29a; --link: #f2c46b; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--text); font: 17px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }}
  main {{ max-width: 980px; margin: 0 auto; padding: 56px 16px 40px; }}
  header h1 {{ margin: 0; font-size: clamp(34px, 7vw, 52px); letter-spacing: -0.02em; line-height: 1.1; }}
  header .who {{ margin: 6px 0 0; color: var(--dim); }}
  header .intro {{ margin: 18px 0 0; max-width: 40em; }}
  a {{ color: var(--link); text-underline-offset: 3px; }}
  a:hover {{ text-decoration-thickness: 2px; }}
  a:focus-visible {{ outline: 2px solid var(--link); outline-offset: 3px; border-radius: 3px; }}
  .grid {{ display: grid; gap: 20px; margin-top: 40px; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); align-items: start; }}
  .card {{ background: var(--card); border: 1px solid var(--line); border-radius: 14px; overflow: hidden; display: flex; flex-direction: column; }}
  .card img {{ display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; object-position: top; border-bottom: 1px solid var(--line); background: #000; }}
  .shot {{ display: block; }}
  .shot:hover img {{ opacity: 0.88; }}
  .shot:focus-visible {{ outline: 2px solid var(--link); outline-offset: -2px; }}
  .words {{ padding: 18px 20px 20px; }}
  .card h2 {{ margin: 0 0 8px; font-size: 21px; }}
  .card p {{ margin: 0; color: var(--text); }}
  .links {{ list-style: none; margin: 14px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 8px 16px; font-size: 15px; }}
  .earlier {{ margin-top: 40px; }}
  .earlier p {{ margin: 0; }}
  footer {{ margin-top: 48px; padding-top: 20px; border-top: 1px solid var(--line); color: var(--dim); font-size: 15px; display: flex; flex-wrap: wrap; gap: 8px 20px; }}
</style>
</head>
<body>
<main>
  <header>
    <h1>{e(s["title"])}</h1>
    <p class="who">{e(s["name"])}</p>
    <p class="intro">{intro}</p>
  </header>
  <div class="grid">{cards}
  </div>
  {earlier}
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
