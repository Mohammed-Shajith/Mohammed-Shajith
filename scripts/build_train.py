#!/usr/bin/env python3
"""Builds the train journey profile in themes/train/.

How it works:
  1. themes/train/src/page.py renders the whole profile as one HTML page
     (the same page as the design preview), filled with live GitHub numbers.
  2. A headless browser measures where every section, postcard and contact
     ticket sits on that page.
  3. The page is cut into horizontal strips. Each strip becomes a standalone
     SVG (HTML inside a <foreignObject>, with fonts and pictures embedded), so
     it animates on GitHub exactly like the preview. The postcards and the
     contact tickets get their own SVGs so the README can make them clickable.
  4. themes/train/README.md stacks the strips back together.

  python scripts/build_train.py            # live data (needs GH_TOKEN)
  python scripts/build_train.py --sample   # offline preview with sample data
"""
import base64
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "themes" / "train" / "src"
OUT = ROOT / "themes" / "train" / "assets"
README = ROOT / "themes" / "train" / "README.md"
sys.path.insert(0, str(ROOT / "scripts"))
import build_profile as bp  # noqa: E402  (shared GitHub data fetch + summer drawings)

W = 880
LINKS = {
    "isai": "https://isai.indiasouthcentral.cloudapp.azure.com/",
    "dq": "https://github.com/Mohammed-Shajith/data-quality-intelligence-pipeline",
    "exsy": "https://github.com/Mohammed-Shajith/exsy-lite",
    "github": "https://github.com/Mohammed-Shajith",
    "linkedin": "https://www.linkedin.com/in/mohammed-shajith/",
    "email": "mailto:shajithprof@gmail.com",
    "instagram": "https://www.instagram.com/shajith_mds_/",
}
BLANK = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
MIME = {".webp": "image/webp", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2"}


def render_page(data):
    """Runs page.py with the given data and returns the page HTML path."""
    data_file = SRC / "_data.json"
    page_file = SRC / "_page.html"
    data_file.write_text(json.dumps(data))
    env = dict(os.environ, TRAIN_DATA=str(data_file), TRAIN_OUT=str(page_file))
    subprocess.run([sys.executable, str(SRC / "page.py")], check=True, env=env)
    data_file.unlink()
    html = page_file.read_text(encoding="utf-8")
    n = iter(range(100000))
    html = re.sub(r'<img (?!class="pt")', lambda _: f'<img data-k="{next(n)}" ', html)
    page_file.write_text(html, encoding="utf-8")
    return page_file


def measure(page_file):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": 1000})
        pg.goto(page_file.as_uri())
        pg.wait_for_timeout(1500)
        m = pg.evaluate("""() => {
          const page = document.querySelector('.page'), p0 = page.getBoundingClientRect().top;
          const secs = [...page.children].filter(e => !e.classList.contains('petals')).map(e => {
            const r = e.getBoundingClientRect(); return [r.top - p0, r.height]; });
          const rects = sel => [...document.querySelectorAll(sel)].map(e => {
            const s = e.style.transform; e.style.transform = 'none'; e.style.animation = 'none';
            const r = e.getBoundingClientRect(); e.style.transform = s; e.style.animation = '';
            return [r.left, r.top - p0, r.right, r.bottom - p0]; });
          const hero = page.children[0];
          const imgs = {}; document.querySelectorAll('img[data-k]').forEach(e => { if (hero.contains(e)) return;
            if (/ride|rider/.test(e.className)) return;
            const r = e.getBoundingClientRect(); imgs[e.dataset.k] = [r.left, r.top - p0, r.right, r.bottom - p0, e.offsetWidth, e.offsetHeight]; });
          return {height: page.scrollHeight, secs, cards: rects('.pcard'), tickets: rects('.tb'), imgs};
        }""")
        b.close()
    return m


def split_page(html):
    css = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    body = re.search(r'<div class="page">(.*)</div></body>', html, re.S).group(1)
    # top-level children of .page, in order; the petals layer comes last
    parts, depth, start, i = [], 0, None, 0
    tag = re.compile(r"<(/?)(div|section)\b[^>]*?(/?)>")
    for t in tag.finditer(body):
        closing, selfclose = t.group(1) == "/", t.group(3) == "/"
        if selfclose:
            continue
        if not closing:
            if depth == 0:
                start = t.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                parts.append(body[start:t.end()])
    petals = parts.pop()
    assert 'class="petals"' in petals, "expected the petals layer last"
    return css, parts, petals


def to_xhtml(s):
    s = re.sub(r"<(img|br|hr|input|meta)\b([^>]*?)\s*/?>", r"<\1\2/>", s)
    s = re.sub(r"&(?!(?:[a-zA-Z]+|#\d+|#x[0-9a-fA-F]+);)", "&amp;", s)
    s = re.sub(r"<svg\b(?![^>]*xmlns=)", '<svg xmlns="http://www.w3.org/2000/svg"', s)
    return s


def inline_assets(s):
    def data_uri(rel):
        f = SRC / rel
        return f"data:{MIME[f.suffix]};base64,{base64.b64encode(f.read_bytes()).decode()}"
    # a picture used more than once is embedded once, in CSS, and shared
    counts = {}
    for rel in re.findall(r'src="(web/[^"]+)"', s):
        counts[rel] = counts.get(rel, 0) + 1
    shared = {rel: k for k, rel in enumerate(r for r, c in counts.items() if c > 1)}
    rules = "".join(f'img[data-ri="{k}"]{{content:url({data_uri(rel)})}}' for rel, k in shared.items())
    s = s.replace("</style>", rules + "</style>", 1)
    s = re.sub(r'src="(web/[^"]+)"', lambda m: (f'data-ri="{shared[m.group(1)]}" src="{BLANK}"' if m.group(1) in shared
                                                else f'src="{data_uri(m.group(1))}"'), s)
    # same for CSS backgrounds: a repeated url() becomes one shared custom property
    ucount = {}
    for rel in re.findall(r"url\((web/[^)]+)\)", s):
        ucount[rel] = ucount.get(rel, 0) + 1
    ushared = {rel: k for k, rel in enumerate(r for r, c in ucount.items() if c > 1 and not r.endswith(".woff2"))}
    props = "".join(f"--u{k}:url({data_uri(rel)});" for rel, k in ushared.items())
    s = s.replace("</style>", f".page{{{props}}}</style>", 1)
    s = re.sub(r"url\((web/[^)]+)\)", lambda m: (f"var(--u{ushared[m.group(1)]})" if m.group(1) in ushared
                                                   else f"url({data_uri(m.group(1))})"), s)
    return s


def build_strip(name, css, parts, petals_html, m, x0, y0, x1, y1, title, fonts=None):
    w, h = round(x1 - x0), round(y1 - y0)
    # every section is pinned at the place and height it had when measured, so a line
    # that wraps differently on a viewer's machine can never open a gap between strips
    inner, pins = [], []
    for k, ((top, height), part) in enumerate(zip(m["secs"], parts)):
        if top + height < y0 - 80 or top > y1 + 80:
            continue
        inner.append(f'<div data-s="{k}" style="position:absolute;left:0;top:{top:.1f}px;width:{W}px;height:{height:.1f}px">{part}</div>')
        pins.append(f'[data-s="{k}"]>*{{height:{height:.1f}px!important;box-sizing:border-box;margin-top:0!important}}')
    # petals that can drift through this strip (they fall about 620px)
    keep = []
    for pt in re.findall(r"<img class=\"pt\"[^>]*>", petals_html):
        top = float(re.search(r"top:(\d+)px", pt).group(1))
        left = float(re.search(r"left:(\d+)px", pt).group(1))
        if y0 - 640 < top < y1 and x0 - 60 < left < x1 + 40:
            keep.append(pt)
    petals = f'<div class="petals" style="height:{m["height"]}px">{"".join(keep)}</div>'
    body = "".join(inner) + petals
    # drop pictures that never come near this strip (the moving train-window strip is always kept)
    # (the picture is swapped for a blank one of the same size, so nothing else moves)
    sizes = []
    def near(mt):
        r = m["imgs"].get(mt.group(1))
        if r is None or not (r[2] < x0 - 40 or r[0] > x1 + 40 or r[3] < y0 - 40 or r[1] > y1 + 40):
            return mt.group(0)
        sizes.append(f'img[data-k="{mt.group(1)}"]{{width:{r[4]}px!important;height:{r[5]}px!important;content:none}}')
        return re.sub(r'src="web/[^"]+"', f'src="{BLANK}"', mt.group(0))
    body = re.sub(r'<img data-k="(\d+)"[^>]*>', near, body)
    # fonts: only the families this strip uses
    used_css = css
    if fonts is not None:
        used_css = re.sub(r"@font-face\{font-family:'(\w+)'[^}]*\}", lambda f: f.group(0) if f.group(1) in fonts else "", css)
    html = (f'<div xmlns="http://www.w3.org/1999/xhtml" style="position:relative;width:{w}px;height:{h}px;overflow:hidden">'
            f'<style>{used_css}{"".join(sizes)}{"".join(pins)}</style>'
            f'<div class="page" style="position:absolute;left:{-x0:.1f}px;top:{-y0:.1f}px;width:{W}px;height:{m["height"]}px;margin:0">{body}</div></div>')
    html = inline_assets(to_xhtml(html))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
           f'<title>{title}</title><foreignObject x="0" y="0" width="{w}" height="{h}">{html}</foreignObject></svg>')
    from lxml import etree
    etree.fromstring(svg.encode())  # fails loudly if the markup is not well-formed
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    return w


def columns(rects, lo=0, hi=W):
    """Splits [lo, hi] at the middle of the gaps between the given rects."""
    xs = [lo]
    for a, b in zip(rects, rects[1:]):
        xs.append(round((a[2] + b[0]) / 2))
    xs.append(hi)
    return list(zip(xs, xs[1:]))


def main():
    if "--sample" in sys.argv:
        data = bp.sample_data()
        data.update(commits=954, current_streak=123, best_streak=259, prs=12, top_lang="Python")
    else:
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            sys.exit("Set GH_TOKEN (or run with --sample)")
        data = bp.fetch_live(token)

    page_file = render_page(data)
    html = page_file.read_text(encoding="utf-8")
    m = measure(page_file)
    page_file.unlink()
    css, parts, petals = split_page(html)
    assert len(parts) == len(m["secs"]), (len(parts), len(m["secs"]))
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()

    H = m["height"]
    c_top = min(r[1] for r in m["cards"]) - 22
    c_bot = max(r[3] for r in m["cards"]) + 28
    t_top = min(r[1] for r in m["tickets"]) - 10
    t_bot = max(r[3] for r in m["tickets"]) + 10
    c_top, c_bot, t_top, t_bot = round(c_top), round(c_bot), round(t_top), round(t_bot)

    build_strip("01-top", css, parts, petals, m, 0, 0, W, c_top,
                "Mohammed Shajith — AI engineer and developer. Train window, who am I, currently building, what I build")
    cards = []
    for (a, b), key, label in zip(columns(m["cards"]), ["isai", "dq", "exsy"], ["isai", "DQ Intelligence", "exsy"]):
        w = build_strip(f"02-card-{key}", css, parts, petals, m, a, c_top, b, c_bot, f"Project: {label}", fonts={"Dela", "Zen", "Dot", "Quick"})
        cards.append((key, label, w))
    build_strip("03-middle", css, parts, petals, m, 0, c_bot, W, t_top,
                "Tech stack, live activity report, journey log, currently learning, let's connect")
    tickets = []
    for (a, b), key, label in zip(columns(m["tickets"]), ["github", "linkedin", "email", "instagram"],
                                  ["GitHub", "LinkedIn", "Email", "Instagram"]):
        w = build_strip(f"04-ticket-{key}", css, parts, petals, m, a, t_top, b, t_bot, label, fonts={"Zen"})
        tickets.append((key, label, w))
    build_strip("05-bottom", css, parts, petals, m, 0, t_bot, W, H, "Footer")

    def row(items):
        out, used = "", 0.0
        for k, (key, label, w) in enumerate(items):
            pct = round(w / W * 100, 3) if k < len(items) - 1 else round(100 - used, 3)
            used += pct
            out += f'<a href="{LINKS[key]}"><img src="themes/train/assets/0{2 if key in ("isai", "dq", "exsy") else 4}-{"card" if key in ("isai", "dq", "exsy") else "ticket"}-{key}.svg" width="{pct}%" align="top" alt="{label}"/></a>'
        return out

    img = lambda n, alt: f'<img src="themes/train/assets/{n}.svg" width="100%" align="top" alt="{alt}"/>'
    # one paragraph, no whitespace between images, and align=top (no baseline gap), so the strips join seamlessly
    readme = ('<p align="center">'
              + img("01-top", "Mohammed Shajith — AI engineer and developer")
              + row(cards)
              + img("03-middle", "Tech stack, activity report, currently learning, let's connect")
              + row(tickets)
              + img("05-bottom", "")
              + "</p>\n")
    README.write_text(readme, encoding="utf-8")
    sizes = {p.name: p.stat().st_size // 1024 for p in sorted(OUT.glob("*.svg"))}
    print("built:", ", ".join(f"{k} {v}KB" for k, v in sizes.items()))


if __name__ == "__main__":
    main()
