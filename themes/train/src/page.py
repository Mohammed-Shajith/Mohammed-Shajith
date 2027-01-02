"""Profile preview v5 — same structure as the summer profile (header, numbered sections, wobble shapes,
themed ideas), re-themed as a slice-of-life train journey with painted sticker objects."""
import glob, json, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'scripts'))
import build_profile as bp
import hero_build as hb

W = 880
INK = "#23306A"; PAPER = "#F7F2E6"; LAV = "#B7A6E8"; LAVD = "#8C7BD2"; LAVL = "#ECE6FA"; SKY = "#7DB8EE"; SKYL = "#E1EFFB"
MINT = "#BFE3D2"; MINTL = "#E6F4EC"; SUN = "#FFD25E"; CORAL = "#F37E6B"; PINK = "#F6B3C2"

def src(n): return f"web/{n}.webp"
def ic(n, w, style="", cls=""):
    f = f"web/i_{n}.svg" if os.path.exists(f"web/i_{n}.svg") else f"web/i_{n}.webp"
    return f'<img class="{cls}" src="{f}" alt="" style="width:{w}px;{style}">'
LINE = {
 "brain": '<path d="M9 3a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 6 2V5a2 2 0 0 0-3-2z"/><path d="M15 3a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-6 2"/>',
 "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "code": '<path d="M8 6l-6 6 6 6"/><path d="M16 6l6 6-6 6"/><path d="M14 3l-4 18"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
 "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/><path class="march" stroke-dasharray="6 4" d="M3 12h5l2-3 3 6 2-3h6"/>',
 "doc": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 "layers": '<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5"/><path d="M2 17l10 5 10-5"/>',
}
def snake_svg(w):
    return (f'<svg width="{w}" height="{w * .5:.0f}" viewBox="0 0 120 60" fill="none" aria-hidden="true" style="overflow:visible">'
            '<path class="snb" d="M10 40 C 26 20, 40 52, 56 36 S 84 20, 98 30" stroke="#4B8BBE" stroke-width="4" stroke-linecap="round"/>'
            '<circle class="snh" cx="101" cy="31" r="5" fill="#4B8BBE"/><circle cx="102.5" cy="29.5" r="1.3" fill="#FFD43B"/>'
            '<path class="tongue" d="M106 32 l6 1 m-2 -1 l3 -2 m-3 2 l3 2" stroke="#F37E6B" stroke-width="1.6" stroke-linecap="round"/></svg>')

def li(n, w, color, sw=1.7):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{LINE[n]}</svg>'
def st(n, w, style="", cls=""):
    return f'<img class="stk {cls}" src="{src("st_" + n)}" alt="" style="width:{w}px;{style}">'

FF = [("Dela", 400, "mochiy-pop-one-latin-400-normal"), ("Hand", 400, "patrick-hand-latin-400-normal"), ("Zen", 500, "zen-maru-gothic-latin-500-normal"),
      ("Zen", 700, "zen-maru-gothic-latin-700-normal"), ("Dot", 400, "dotgothic16-latin-400-normal"), ("Quick", 600, "quicksand-latin-600-normal"), ("DotGothic16", 400, "dotgothic16-latin-400-normal")]
FONTS = "".join(f"@font-face{{font-family:'{a}';font-weight:{b};src:url(web/fonts/{c}.woff2) format('woff2')}}" for a, b, c in FF)

# live data comes in as a JSON file (see scripts/build_train.py); otherwise sample numbers for a local preview
if os.environ.get("TRAIN_DATA"):
    data = json.load(open(os.environ["TRAIN_DATA"]))
else:
    data = bp.sample_data(); data.update(commits=954, current_streak=123, best_streak=259, prs=12, top_lang="Python")
now = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%d %b %Y, %I:%M %p IST")

BLOBS = ["M50 4C74 2 96 20 96 48C96 76 76 96 48 96C22 96 4 78 4 50C4 24 24 6 50 4Z",
         "M48 5C72 6 95 22 94 50C93 78 72 95 46 94C20 93 5 74 6 48C7 22 26 4 48 5Z"]
def num(n, color):
    bg = "linear-gradient(135deg,#4F8FE8,#7DB8EE 50%,#B7A6E8)" if color == "SKYG" else color
    return f'<div class="num"><i class="nblob" style="background:{bg};animation-delay:{-n * .7:.1f}s,{-n * .45:.2f}s"></i><span>{n:02d}</span></div>'
def head(n, title, color, aside=""):
    a = f'<div class="aside">{aside}</div>' if aside else ""
    return f'<div class="head">{num(n, color)}<h2>{title}</h2>{a}</div>'
def pill(t, bg="#fff", dot=None):
    d = f'<span class="pd" style="background:{dot}"></span>' if dot else ""
    return f'<span class="pill" style="background:{bg}">{d}{t}</span>'


def wedge(color, where="top", v=0):
    paths = ["M0 0 H880 V18 C720 58 560 4 400 30 C240 56 110 14 0 38 Z",
             "M0 0 H880 V34 C760 8 600 52 440 28 C280 4 140 48 0 22 Z"]
    d = paths[v % 2]
    flip = "" if where == "top" else ' transform="scale(1,-1) translate(0,-60)"'
    pos = "top:-1px" if where == "top" else "bottom:-1px"
    return (f'<svg class="wedge" style="{pos}" width="880" height="60" viewBox="0 0 880 60" preserveAspectRatio="none" aria-hidden="true">'
            f'<path d="{d}" fill="{color}"{flip}/></svg>')

# track divider: two rails + sleepers along a gentle curve, a little train riding it
def track(color_bg_top, color_bg_bot, flip=False):
    d = "M0 46 C180 20 340 70 520 44 C680 22 800 40 880 30"
    return (f'<div class="track" style="background:linear-gradient(180deg,{color_bg_top} 50%,{color_bg_bot} 50%)">'
            f'<svg width="880" height="80" viewBox="0 0 880 80" aria-hidden="true">'
            f'<path d="{d} L880 80 L0 80Z" fill="{color_bg_bot}"/>'
            f'<path d="{d}" fill="none" stroke="#B59A7A" stroke-width="14" stroke-dasharray="4 12" transform="translate(0 2)"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.6" transform="translate(0 -3)"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.6" transform="translate(0 7)"/></svg>'
            f'{st("train", 96, "position:absolute;top:0;left:0", "rider")}</div>')

# ------------------------------------------------------------------ header
header = f"""
<section class="hdr">
  <div class="tag">SHJ // THE SHAJITH LINE — now departing →</div>
  <div class="tagr">AI · DATA · SOFTWARE · BUILDER</div>
  <h1><span class="hl">Mohammed</span><br>Shajith</h1>
  <div class="role">AI engineer <span>+</span> developer ⟶</div>
  <div class="pills">{pill("📍 India")}{pill("🎓 SRMIST")}{pill("Open to opportunities", SUN)}{pill("Currently building", "#fff", "#3DBE7A")}</div>
  <div class="frame"><div class="glass"><img src="{src('photo_tall')}" alt="Mohammed Shajith"></div><div class="sill"></div></div>
  {st("cat", 104, "position:absolute;right:16px;top:280px", "breathe")}
  {st("sakura", 118, "position:absolute;right:222px;top:70px;transform:rotate(-18deg)", "sway")}

</section>"""

# ------------------------------------------------------------------ 01 + 02
line = "".join(f'<div class="stn"><span class="dotc"></span><b>{t}</b></div>' + ('<span class="rl"></span>' if k < 2 else '')
               for k, t in enumerate(["Idea", "System", "Product"]))
CB = [("Rows&amp;Columns", "IN DEVELOPMENT", "y"), ("Data Intelligence Systems", "ACTIVE", "i"), ("AI / ML Projects", "ACTIVE", "i")]
rows = "".join(f'<div class="trow"><span class="tn" style="font-size:{18 if i == 0 else 15}px">{n}</span><span class="ts" style="background:{SUN if i == 0 else LAVL}">{s}</span></div>'
               for i, (n, s, _) in enumerate(CB))
pe = 60
mission = "".join(f'<li>{m}</li>' for m in bp.MISSION)
s12 = f"""
<section class="two" style="background:{PAPER}">
  <div class="col">
    {head(1, "Who am I?", "SKYG")}
    <p>Artificial Intelligence student and developer focused on <b>Machine Learning</b>, <b>Data Engineering</b>, software development and intelligent applications.</p>
    <p style="margin-top:14px">I enjoy taking an idea from:</p>
    <div class="line">{line}<div class="mini">{st("train", 54)}</div></div>
    {st("camera", 96, "position:absolute;left:190px;top:392px;transform:rotate(-8deg)", "bob")}<div class="pills" style="margin-top:18px">{pill("AI / ML", LAVL)}{pill("Data engineering", MINTL)}{pill("Software dev", "#FFF3CF")}{pill("Automation", "#FDE6EC")}</div>
  </div>
  <div class="col">
    {head(2, "Currently building", SUN)}
    <div class="tkt">
      <img src="{src('ticket')}" alt="" style="width:100%;display:block">
      <div class="tkt-h">NOW BOARDING · PLATFORM 1</div>
      <div class="tkt-b">{rows}<div><div class="bar"><div style="width:{pe}%"></div></div><div class="bl">v1.9 · free for Mac &amp; Windows</div></div></div>
      <div class="stamp">DONE<br><small>soon</small></div>
    </div>
    <div class="misw"><ul class="mis">{mission}</ul>{st("onigiri", 64, "position:absolute;right:0;top:10px;transform:rotate(10deg)", "bob")}</div>
  </div>
</section>"""

# ------------------------------------------------------------------ 03 What I build (lavender band, four stops)
stops = [("brain", "AI applications", "ML models → APIs → web & mobile apps"), ("db", "Data systems", "pipelines → validation → analytics"),
         ("code", "Software products", "full-stack apps and developer tools"), ("gear", "Automation tools", "tools that save time and smooth workflows")]
stp = "".join(f'<div class="stop" style="animation-delay:{-k * .8}s">{li(i, 40, SUN)}<div class="sn">STOP {k + 1}</div><b>{t}</b><span>{d}</span></div>' for k, (i, t, d) in enumerate(stops))
s3 = f"""
<section class="band3">{wedge(PAPER, "top", 0)}
  {head(3, "What I build", SUN)}
  <div class="stops"><div class="rail3"></div>{stp}</div>
{wedge(SKYL, "bottom", 1)}</section>"""

# ------------------------------------------------------------------ 04 Featured projects (postcards)
projs = [("logo_isai", "isai", "A Tamil music streaming web app with mood mixes, composer picks and fresh albums. Songs, in one cosy corner.", "Web app · live on Azure", "#FDE6EC", -3, "https://isai.indiasouthcentral.cloudapp.azure.com/", "LIVE"),
         ("doc", "DQ Intelligence", "LLM-assisted pipeline that finds, fixes and reports data quality issues in Excel data.", "Python · Polars · Ollama", MINTL, 1.5, "https://github.com/Mohammed-Shajith/data-quality-intelligence-pipeline", "OPEN SOURCE"),
         ("logo_exsy", "exsy", "A privacy-first UPI expense tracker. Released on Android, with an iPhone web edition.", "Flutter · Dart · Kotlin", "#FFF3CF", -1, "https://github.com/Mohammed-Shajith/exsy-lite", "RELEASED")]
def pic(i):
    if i.startswith("logo_"):
        return f'<img src="{src(i)}" alt="" style="width:74px;height:74px;border-radius:18px;box-shadow:0 4px 10px rgba(35,48,106,.25);border:2px solid {INK}">'
    return li(i, 60, INK, 1.6)
pc = "".join(f"""<a class="pcard" href="{u}" target="_blank" rel="noopener" style="transform:rotate({r}deg);animation-delay:{-k * 1.2}s;text-decoration:none;color:inherit">
  <div class="pimg" style="background:{c}">{pic(i)}<span class="pm">POSTMARK · 2027</span><span class="pbadge">{bdg}</span></div>
  <b>{n}</b><p>{d}</p><div class="pst">{s}</div><div class="tape"></div></a>""" for k, (i, n, d, s, c, r, u, bdg) in enumerate(projs))
s4 = f"""
<section class="band4">
  {head(4, "Featured projects", PINK)}
  <div class="pcs">{pc}</div>
  {st("postcards", 92, "position:absolute;left:40px;bottom:12px;transform:rotate(-8deg)")}
</section>"""

# ------------------------------------------------------------------ 05 Tech stack (packed in my bag) + 06 Activity report
cols = [LAVL, MINTL, "#FFF3CF", SKYL, "#FDE6EC"]
STACK = ["Python", "SQL / MySQL", "Pandas", "Polars", "NumPy", "ETL Pipelines", "OpenPyXL", "Ollama", "TensorFlow", "PyTorch", "scikit-learn", "Streamlit",
         "FastAPI", "Flutter", "Dart", "Kotlin", "Rust", "React Native", "Next.js", "Java", "C / C++", "AWS", "Google Cloud"]
chips = "".join(pill(n, cols[k % 5]) for k, n in enumerate(STACK))
weeks = [[c for _, c in w] for w in data["days"]]; ncol = len(weeks); P = 14.2
DOT = ["#E6E0D2", "#D8CFF5", LAV, LAVD, INK]
def lvl(c): return 0 if c == 0 else 1 if c < 2 else 2 if c < 4 else 3 if c < 6 else 4
dots = "".join(f'<circle cx="{i * P + 6:.1f}" cy="{j * P + 6:.1f}" r="5.4" fill="{DOT[lvl(c)]}"/>' for i, w in enumerate(weeks) for j, c in enumerate(w))
wk = [sum(w) * 7 / len(w) for w in weeks]; cm = [v * 7 / len(w) for v, w in zip(data["commit_weeks"], weeks)]
peak = max(max(wk), max(cm), 1)
def path(vals, hgt):
    p = [(i * P + 6, hgt - 4 - v / peak * (hgt - 10)) for i, v in enumerate(vals)]
    d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        mx = (x0 + x1) / 2; d += f" C{mx:.1f} {y0:.1f} {mx:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    return d
months, busiest = {}, {}
for i, w in enumerate(data["days"]):
    for d_, c in w:
        m = d_[:7]; months.setdefault(m, [i, 0]); months[m][1] += c
        if c > busiest.get(m, ("", -1))[1]: busiest[m] = (f"{int(d_[8:])} {dt.date.fromisoformat(d_).strftime('%b')}", c)
ml = list(months.items())[-12:]; n = len(ml); step = 100 / n; T = n * 2.4
tour_kf = "@keyframes tour{" + "".join(f"{k * step:.2f}%,{(k + 1) * step - .01:.2f}%{{transform:translateX({ml[k][1][0] * P:.1f}px)}}" for k in range(n)) + "}"
lbl = "".join(f'<div class="ml" style="animation:ml{k} {T:.1f}s linear infinite">{dt.date.fromisoformat(m + "-01").strftime("%B")} · {t} contributions · busiest day {busiest[m][0]} ({busiest[m][1]})</div>' for k, (m, (c0, t)) in enumerate(ml))
lbl_kf = "".join(f"@keyframes ml{k}{{0%,{k * step:.2f}%{{opacity:0}}{k * step + .01:.2f}%,{(k + 1) * step - .01:.2f}%{{opacity:1}}{(k + 1) * step:.2f}%,100%{{opacity:0}}}}" for k in range(n))
mn, seen = "", set()
for i, w in enumerate(data["days"]):
    m = w[0][0][:7]
    if m not in seen and w[0][0][8:] <= "07":
        seen.add(m); mn += f'<span style="position:absolute;left:{i * P:.0f}px">{dt.date.fromisoformat(m + "-01").strftime("%b")}</span>'
big = []
for i in sorted(range(ncol), key=lambda i: -wk[i]):
    if all(abs(i - j) >= 7 for j in big): big.append(i)
    if len(big) == 3: break
arms = "".join(f'<div class="arm" style="left:{i * P - 10:.1f}px;animation-delay:{-k * .4}s">{ic("arm", 30)}</div>' for k, i in enumerate(big))
cans = ""
CANS = [CORAL, SKY, SUN, "#8FD3B6", LAV, PINK]
for k, nme in enumerate(bp.STACK):
    c = CANS[k % 6]
    cans += (f'<div class="slot"><div class="can" style="--c:{c}"><span class="rim"></span><span class="lbl">{nme.split()[0][:1]}</span></div>'
             f'<div class="ptag" style="animation-delay:{k * .4:.1f}s">{nme}</div></div>')
hh, mm, ss = [int(x) for x in dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%I %M %S").split()]
ha = (hh % 12) * 30 + mm * .5; ma = mm * 6; sa = ss * 6
ticks = "".join(f'<line x1="60" y1="{10 if k % 3 == 0 else 13}" x2="60" y2="19" stroke="{INK}" stroke-width="{3.2 if k % 3 == 0 else 1.6}" transform="rotate({k * 30} 60 60)" stroke-linecap="round"/>' for k in range(12))
clock = (f'<div class="clock"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="57" fill="#C9CED6"/><circle cx="60" cy="60" r="51" fill="#fff" stroke="{INK}" stroke-width="3"/>{ticks}'
         f'<line x1="60" y1="60" x2="60" y2="34" stroke="{INK}" stroke-width="5" stroke-linecap="round" transform="rotate({ha:.1f} 60 60)"/>'
         f'<line x1="60" y1="60" x2="60" y2="22" stroke="{INK}" stroke-width="3.4" stroke-linecap="round" transform="rotate({ma:.1f} 60 60)"/>'
         f'<g style="transform:rotate({sa}deg);transform-origin:60px 60px"><g class="sec"><line x1="60" y1="70" x2="60" y2="18" stroke="{CORAL}" stroke-width="1.8"/><circle cx="60" cy="18" r="4" fill="{CORAL}"/></g></g>'
         f'<circle cx="60" cy="60" r="4" fill="{INK}"/></svg><div class="pole"></div></div>')
_t = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30)))
HH, MM, AP = _t.strftime("%I"), _t.strftime("%M"), _t.strftime("%p")
def fl(ch, k):
    return f'<span class="fc" style="animation-delay:{k * .15:.2f}s"><i>{ch}</i></span>'
flip = (f'<div class="flipw"><div class="fcl">last refresh · IST</div><div class="flip">{fl(HH[0],0)}{fl(HH[1],1)}<span class="colon">:</span>{fl(MM[0],2)}{fl(MM[1],3)}<span class="ap">{AP}</span></div>'
        f'<div class="fcs">{_t.strftime("%d %b %Y")} · updates every 6 hours</div></div>')
import journey
jl = journey.journey_log(data, INK, PAPER, LAV, LAVD, LAVL, CORAL, SUN)
s56 = f"""
<section class="band5">
  {head(5, "Tech stack", MINT)}
  <div class="pills wrap stackp">{chips}</div>
{wedge(PAPER, "bottom", 0)}</section>
<section class="act">
  <div class="acth">{head(6, "Activity report", CORAL)}{flip}</div>
  <div class="stats5">
    <div class="sc" style="background:{LAVL}"><b>{data['commits']}</b><span>commits · last year</span></div>
    <div class="sc" style="background:#FFE6CF;overflow:hidden"><div class="spinb" style="position:absolute;left:50%;top:-22px;margin-left:-55px;width:110px;height:110px">{bp.burst("#F37E6B", 110)}</div><div class="flicker" style="position:absolute;left:50%;top:-6px;margin-left:-29px;width:58px;height:77px">{bp.flame(58)}</div><b style="position:relative;z-index:1;text-shadow:0 0 6px #FFE6CF,0 0 2px #FFE6CF">{data['current_streak']}<small>d</small></b><span style="position:relative;z-index:1">current streak</span></div>
    <div class="sc" style="background:{SKYL}"><b style="position:relative;display:inline-block">{data['best_streak']}<small>d</small><span class="cool2" style="position:absolute;left:50%;top:-17px;margin-left:-40px;width:76px;height:25px;z-index:2">{bp.shades_svg(76)}</span></b><span style="display:block">best streak</span></div>
    <div class="sc" style="background:{MINTL}"><b>{data['prs']}</b><span>pull requests</span></div>
    <div class="sc" style="background:#FFF3CF;overflow:hidden"><b style="position:relative;z-index:1;font-size:24px;padding-top:6px;text-shadow:0 0 8px #FFF3CF,0 0 3px #FFF3CF,0 0 2px #FFF3CF">{data['top_lang']}</b><span style="position:relative;z-index:1;text-shadow:0 0 4px #FFF3CF,0 0 2px #FFF3CF">top language</span></div>
  </div>
</section>
{jl}"""

# ------------------------------------------------------------------ 07 Currently learning (route lines)
LC = [CORAL, "#3DBE9A", "#F2A33A", SKY, LAVD]
WV = "M4 9 C 24 1, 44 17, 64 9 S 104 1, 124 9 S 164 17, 184 9 S 224 1, 244 9 S 284 17, 304 9 S 344 1, 364 9 S 404 17, 424 9"
WL = 450
GR = [("#F2A33A", "#E0709A"), ("#3DBE9A", "#4F8FE8"), ("#FFD25E", "#F37E6B"), ("#4F8FE8", "#B7A6E8"), ("#8C7BD2", "#F6B3C2")]
lr = ""
for k, (nme, p) in enumerate(bp.LEARNING):
    g0, g1 = GR[k]
    lr += (f'<div class="lrow"><b>{nme}</b><svg width="430" height="18" viewBox="0 0 430 18" fill="none" aria-hidden="true">'
           f'<defs><linearGradient id="lg{k}" gradientUnits="userSpaceOnUse" x1="4" y1="0" x2="{4 + 420 * p:.0f}" y2="0"><stop offset="0" stop-color="{g0}"/><stop offset="1" stop-color="{g1}"/></linearGradient></defs>'
           f'<path d="{WV}" stroke="#E6E0D2" stroke-width="7" stroke-linecap="round"/>'
           f'<path class="wfill" style="--to:{WL * p:.0f}px;animation-delay:{k * .35:.2f}s" d="{WV}" stroke="url(#lg{k})" stroke-width="7" stroke-linecap="round" stroke-dasharray="{WL * p:.0f} 999"/>'
           f'<path class="wflow" d="{WV}" stroke="#fff" stroke-opacity=".55" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="4 34"/></svg>'
           f'<span class="wp">{p * 100:.0f}%</span></div>')
s7 = f"""
<section class="band7">
  {head(7, "Currently learning", SKY)}
  <div class="lines">{lr}</div>
  {st("map", 150, "position:absolute;right:28px;top:96px;transform:rotate(6deg)", "bob")}
</section>"""

# ------------------------------------------------------------------ 08 Let's connect + footer
soc = [("github", "GitHub", "https://github.com/Mohammed-Shajith"), ("linkedin", "LinkedIn", "https://www.linkedin.com/in/mohammed-shajith/"),
       ("mail", "Email", "mailto:shajithprof@gmail.com"), ("insta", "Instagram", "https://www.instagram.com/shajith_mds_/")]
btn = "".join(f'<a class="tb" href="{u}" target="_blank" rel="noopener" style="animation-delay:{-k * .5}s;text-decoration:none;color:inherit">{ic(i, 28)}<span>{t}</span></a>' for k, (i, t, u) in enumerate(soc))
s8 = f"""
<section class="band8">{wedge(PAPER, "top", 1)}
  {head(8, "Let's connect", SUN)}
  <div class="signw">{st("sign", 300, "display:block")}<div class="signt"><small>next station</small>Inbox<span class="mail">shajithprof@gmail.com</span></div></div>
  <div class="tbs">{btn}</div>
  <div style="position:absolute;left:60px;top:164px;width:90px;z-index:2">{st("crossing", 90, "display:block;position:relative", "")}<span class="lamp" style="left:19.5%;top:66%"></span><span class="lamp" style="left:79.5%;top:65.6%;animation-delay:-.6s"></span></div><div style="position:absolute;left:170px;top:184px;width:260px;font-family:Hand;font-size:20px;line-height:1.3;color:#8C7BD2">always happy to talk AI, data and side projects. pick a ticket ↓</div>
  {st("mug", 60, "position:absolute;right:30px;top:264px;transform:rotate(-8deg)", "bob")}
{wedge("#5B4B8A", "bottom", 0)}</section>
<section class="foot"><div class="dusk"></div>{st("train", 150, "position:absolute;bottom:22px;left:0", "ride2")}
  <div class="fl">© 2027 Mohammed Shajith · thanks for riding the Shajith Line</div></section>"""

css_hero, hero_body, _ = hb.build(src, '')
CSS = FONTS + css_hero + f"""
html,body{{margin:0;background:#DCD5C5}}
.page{{position:relative;width:{W}px;margin:0 auto;color:{INK};font-family:Zen,sans-serif;font-weight:500;overflow:hidden;background:{PAPER}}}
section{{position:relative}}
p{{margin:0;font-size:15.5px;line-height:1.6}}
.stk{{filter:drop-shadow(0 4px 6px rgba(35,48,106,.18));z-index:2}}
.hdr{{height:384px;background:{PAPER} radial-gradient(circle,rgba(35,48,106,.07) 1px,transparent 1.5px) 0 0/14px 14px;border-radius:0 0 40px 40px}}
.tag{{position:absolute;left:36px;top:26px;font-family:Dot;font-size:13px;letter-spacing:.06em}}
.tagr{{position:absolute;right:36px;top:26px;font-family:Dot;font-size:13px;letter-spacing:.16em}}
h1{{position:absolute;left:32px;top:62px;margin:0;font-family:Dela;font-weight:400;font-size:64px;line-height:1.05;letter-spacing:0}}
.hl{{}}
.role{{position:absolute;left:36px;top:214px;font-family:Hand;font-size:34px;transform:rotate(-2deg)}}
.role span{{color:{CORAL}}}
.hdr .pills{{position:absolute;left:36px;top:280px;width:520px}}
.pills{{display:flex;flex-wrap:wrap;gap:9px}}
.pill{{display:inline-flex;align-items:center;gap:7px;font-size:13.5px;padding:5px 13px;border:2px solid {INK};border-radius:999px;white-space:nowrap}}
.pd{{width:9px;height:9px;border-radius:50%;animation:pulse 1.6s ease-in-out infinite}}@keyframes pulse{{50%{{opacity:.3}}}}
.frame{{position:absolute;right:40px;top:62px;width:250px;height:292px;border-radius:40px;padding:14px;box-sizing:border-box;background:linear-gradient(180deg,#F7F8FA,#B9BFC8 60%,#8D949E);box-shadow:0 10px 24px rgba(35,48,106,.25)}}
.glass{{width:100%;height:100%;border-radius:28px;overflow:hidden;border:2px solid {INK};position:relative;animation:blobr 9s ease-in-out infinite}}
.glass img{{width:100%;height:100%;object-fit:cover}}
.glass::after{{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.45) 45%,transparent 55%);background-size:260% 100%;animation:glare 6s ease-in-out infinite}}
@keyframes glare{{0%{{background-position:140% 0}}55%,100%{{background-position:-60% 0}}}}
@keyframes blobr{{0%,100%{{border-radius:28px 40px 26px 38px}}50%{{border-radius:40px 26px 38px 28px}}}}
.sill{{position:absolute;left:-18px;right:-18px;bottom:-12px;height:20px;border-radius:8px;background:linear-gradient(180deg,#D9A66A,#B27A45);box-shadow:0 4px 0 rgba(35,48,106,.15)}}
.punch{{position:absolute;right:300px;top:316px;width:118px;height:118px;animation:spin 18s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}
.breathe{{animation:br 3.2s ease-in-out infinite;transform-origin:50% 100%}}@keyframes br{{50%{{transform:scale(1.02,1.05)}}}}
.sway{{animation:sw 5s ease-in-out infinite;transform-origin:80% 20%}}@keyframes sw{{0%,100%{{rotate:-3deg}}50%{{rotate:3deg}}}}
.bob{{animation:bob 4s ease-in-out infinite}}@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -5px}}}}
.track{{position:relative;height:80px}}.track svg{{position:absolute;inset:0}}
.rider{{animation:ride 14s linear infinite}}@keyframes ride{{from{{transform:translate(-120px,8px)}}to{{transform:translate(900px,-6px)}}}}
.head{{display:flex;align-items:center;gap:12px;margin-bottom:14px;position:relative}}
.num{{position:relative;width:59px;height:59px;flex:none}}.nblob{{position:absolute;inset:0;border-radius:58% 42% 55% 45%/45% 55% 45% 55%;animation:nmorph 7s ease-in-out infinite,njig 3.6s ease-in-out infinite}}
@keyframes nmorph{{0%,100%{{border-radius:58% 42% 55% 45%/45% 55% 45% 55%}}50%{{border-radius:40% 60% 38% 62%/60% 40% 60% 40%}}}}
@keyframes njig{{0%,100%{{transform:rotate(-8deg) scale(1)}}50%{{transform:rotate(8deg) scale(1.07)}}}}
.num span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Dela;font-size:22px;line-height:1;padding-top:2px}}
.blob{{animation:morph 7s ease-in-out infinite}}
@keyframes morph{{0%,100%{{d:path("{BLOBS[0]}")}}50%{{d:path("{BLOBS[1]}")}}}}
h2{{margin:0;font-family:Dela;font-weight:400;font-size:24px;line-height:1.1}}
.aside{{margin-left:auto;font-family:Hand;font-size:21px;color:{LAVD};transform:rotate(-2deg)}}
.two{{display:flex;gap:36px;padding:34px 36px 40px}}.col{{flex:1;position:relative}}
.line{{position:relative;display:flex;align-items:center;margin-top:40px;padding-top:0}}
.stn{{display:flex;flex-direction:column;align-items:center;gap:6px}}.stn b{{font-size:15px}}
.dotc{{width:18px;height:18px;border-radius:50%;border:4px solid {INK};background:#fff}}
.rl{{flex:1;height:6px;margin:0 6px 24px;border-radius:3px;background:repeating-linear-gradient(90deg,{LAV} 0 14px,{SKY} 14px 28px)}}
.mini{{position:absolute;left:0;top:-19px;z-index:3;animation:mini 6s ease-in-out infinite}}
@keyframes mini{{0%,10%{{transform:translateX(-10px)}}45%,55%{{transform:translateX(150px)}}90%,100%{{transform:translateX(310px)}}}}
.tkt{{position:relative;margin-top:2px;animation:tilt 6s ease-in-out infinite}}@keyframes tilt{{0%,100%{{rotate:-1.5deg}}50%{{rotate:1deg}}}}
.tkt-h{{position:absolute;left:11%;top:10.3%;height:14.4%;display:flex;align-items:center;font-family:Dot;font-size:11.5px;letter-spacing:.12em;color:#fff}}
.tkt-b{{position:absolute;left:23%;top:29%;width:49%;bottom:12.5%;display:flex;flex-direction:column;justify-content:space-between}}
.trow{{display:flex;justify-content:space-between;align-items:center;gap:6px;padding:2px 0 4px;border-bottom:1.5px dashed rgba(35,48,106,.3)}}
.tn{{font-weight:700;white-space:nowrap;font-size:12.5px!important}}.trow:first-child .tn{{font-size:17px!important}}.ts{{flex:none;font-family:Dot;font-size:9.5px;padding:1px 5px;border-radius:5px;border:1.5px solid {INK}}}
.bar{{height:9px;border-radius:5px;border:1.5px solid {INK};background:#fff;overflow:hidden;margin-top:4px}}.bar div{{height:100%;background:linear-gradient(90deg,{MINT},{LAV})}}
.bl{{font-size:10.5px;margin-top:3px;line-height:1;white-space:nowrap}}
.stamp{{position:absolute;left:calc(84.5% - 23px);top:calc(52% - 23px);width:46px;height:46px;border-radius:50%;border:3px solid {CORAL};color:{CORAL};font-weight:700;font-size:12px;line-height:1;display:flex;flex-direction:column;align-items:center;justify-content:center;animation:stamp 6s ease-in infinite;opacity:0}}
.stamp small{{font-family:Hand;font-size:11px}}
@keyframes stamp{{0%,30%{{opacity:0;transform:rotate(-14deg) scale(2)}}36%{{opacity:.9;transform:rotate(-14deg) scale(.95)}}40%,92%{{opacity:.85;transform:rotate(-14deg) scale(1)}}100%{{opacity:0}}}}
.misw{{position:relative;margin:16px 0 0 28px}}.mis{{list-style:none;padding:0;margin:0;font-size:14.5px;line-height:1.9}}
.mis li::before{{content:"⟿  ";color:{LAVD}}}
.band3{{background:linear-gradient(120deg,#4F8FE8 0%,#7DB8EE 50%,#B7A6E8 100%);color:#fff;padding:70px 36px 84px}}
.band3 h2{{color:#fff}}.band3 .num span{{color:{INK}}}.band3 .aside{{color:{SUN}}}
.stops{{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:6px}}
.rail3{{position:absolute;left:71px;right:0;top:-14px;height:4px;background:repeating-linear-gradient(90deg,#fff 0 10px,transparent 10px 20px);opacity:.6}}
.stop{{position:relative;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.55);border-radius:22px 30px 20px 28px;padding:14px;animation:bob 5s ease-in-out infinite}}
.stop img{{display:block;margin-bottom:6px}}.sn{{font-family:Dot;font-size:11px;color:{SUN}}}
.stop b{{display:block;font-family:Dela;font-weight:400;font-size:14px;margin:2px 0 4px}}.stop span{{font-size:12.5px;line-height:1.45;opacity:.9}}
.band4{{background:{SKYL};padding:34px 36px 104px}}
.pcs{{display:flex;gap:22px;margin-top:8px}}
.pcard{{position:relative;flex:1;background:#fff;border:2px solid {INK};border-radius:8px;padding:10px 10px 14px;box-shadow:0 8px 14px rgba(35,48,106,.15);animation:float 6s ease-in-out infinite}}
@keyframes float{{0%,100%{{translate:0 0}}50%{{translate:0 -5px}}}}
.pimg{{position:relative;height:110px;border-radius:5px;display:flex;align-items:center;justify-content:center}}
.pbadge{{position:absolute;right:8px;top:8px;font-family:Quick;font-weight:600;font-size:10px;letter-spacing:.08em;padding:2px 8px;border-radius:999px;background:#fff;border:1.5px solid {INK}}}
.pm{{position:absolute;left:8px;bottom:6px;font-family:Dot;font-size:9px;opacity:.55}}
.stampc{{position:absolute;right:16px;top:16px;width:40px;height:46px;background:#fff;border:2px dashed {INK};display:flex;align-items:center;justify-content:center;rotate:6deg}}
.pcard b{{display:block;font-family:Dela;font-weight:400;font-size:18px;margin:10px 0 4px}}.pcard p{{font-size:13px;line-height:1.5;min-height:58px}}
.pst{{font-family:Dot;font-size:11px;margin-top:6px;padding-top:6px;border-top:1.5px dashed rgba(35,48,106,.3);color:{LAVD}}}
.tape{{position:absolute;left:50%;top:-12px;width:74px;height:22px;margin-left:-37px;background:rgba(255,210,94,.75);rotate:-4deg}}
.allr{{position:absolute;right:36px;bottom:44px;font-family:Hand;font-size:17px}}
.wrap{{margin-bottom:12px}}
.aside2{{font-family:Hand;font-size:21px;color:{LAVD};margin-top:6px}}
.stats{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:20px}}
.sc{{position:relative;border:2px solid {INK};border-radius:24px 30px 20px 28px;padding:16px 8px 10px;text-align:center}}
.sc b{{display:block;font-family:Dela;font-weight:400;font-size:30px;line-height:1}}.sc small{{font-size:16px}}.sc span{{font-size:11.5px}}
.flame{{animation:flick .7s ease-in-out infinite alternate;transform-origin:50% 100%}}
@keyframes flick{{from{{transform:scale(1,1) rotate(-3deg)}}to{{transform:scale(1.06,1.14) rotate(3deg)}}}}
.shades{{animation:cool 5s ease-in-out infinite}}
@keyframes cool{{0%,20%{{transform:translateY(-18px) rotate(-10deg);opacity:0}}35%,85%{{transform:none;opacity:1}}100%{{opacity:0}}}}
.srow{{display:flex;justify-content:space-between;font-family:Dot;font-size:12px;margin-top:14px;padding:8px 2px;border-top:2px solid {INK}}}
.auto{{font-family:Hand;font-size:16px;margin-top:6px}}
.band6{{margin:0 22px 36px;padding:20px 24px 18px;background:#fff;border:2.5px solid {INK};border-radius:30px 40px 28px 36px;box-shadow:6px 7px 0 {LAV}}}
.logh{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}}.logh b{{font-family:Dela;font-weight:400;font-size:17px}}.logh span{{font-family:Quick;font-weight:600;font-size:11.5px}}
.draw{{stroke-dasharray:1800;animation:draw 7s ease-out infinite}}@keyframes draw{{0%{{stroke-dashoffset:1800}}60%,100%{{stroke-dashoffset:0}}}}
.arm{{position:absolute;top:-24px;animation:armf 1.2s ease-in-out infinite;transform-origin:50% 100%}}@keyframes armf{{50%{{transform:scale(1.22) rotate(-10deg)}}}}
.tour{{position:absolute;left:-3px;top:-2px;border:2.5px solid {CORAL};border-radius:10px;background:rgba(243,126,107,.1)}}
.ml{{position:absolute;left:0;top:0;opacity:0;font-size:14px;background:{INK};color:#FFE9A8;padding:4px 14px;border-radius:10px}}
{tour_kf}{lbl_kf}
.legend{{display:flex;gap:18px;font-size:12px;margin-top:8px}}.legend i{{display:inline-block;width:14px;height:4px;border-radius:2px;margin-right:6px;vertical-align:middle}}
.band7{{background:{PAPER};padding:32px 36px 36px}}
.lines{{width:640px}}.lrow{{display:flex;align-items:center;gap:16px;margin:16px 0}}.lrow b{{width:160px;font-size:15px}}
.wp{{font-family:Dela;font-size:15px}}
.wfill{{animation:wfill 6s ease-out infinite}}@keyframes wfill{{0%{{stroke-dasharray:0 999}}40%,100%{{stroke-dasharray:var(--to) 999}}}}
.wflow{{animation:wflow 3s linear infinite}}@keyframes wflow{{to{{stroke-dashoffset:-38}}}}
.lt{{position:relative;flex:1;height:8px;border-radius:4px;background:#E6E0D2}}
.lf{{position:absolute;left:0;top:0;bottom:0;border-radius:4px}}
.s7{{position:absolute;top:50%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;border:3px solid;box-sizing:border-box}}
.you{{position:absolute;top:-30px;margin-left:-20px;width:40px;text-align:center;font-family:Dot;font-size:11px;background:{SUN};border:1.5px solid {INK};border-radius:7px;animation:bob 1.8s ease-in-out infinite}}
.band8{{background:{LAVL};padding:66px 36px 40px;height:470px;box-sizing:border-box}}
.signw{{position:absolute;left:470px;top:60px;width:300px}}
.signt{{position:absolute;left:14%;right:14%;top:27%;text-align:center;font-family:Dela;font-weight:400;font-size:25px;line-height:1.1}}
.signt .mail{{display:block;margin-top:8px;font-family:Zen;font-weight:700;font-size:13px;letter-spacing:.02em;color:{LAVD}}}
.signt small{{display:block;font-family:Dot;font-weight:400;font-size:11px;letter-spacing:.2em;opacity:.7}}
.tbs{{position:absolute;left:0;right:0;top:334px;z-index:2;display:flex;justify-content:center;gap:14px}}
.tb{{display:flex;align-items:center;gap:10px;padding:10px 18px 10px 14px;background:#fff;border:2px solid {INK};border-radius:10px;animation:float 4s ease-in-out infinite;
  -webkit-mask:radial-gradient(circle 8px at 0 50%,transparent 97%,#000) }}
.tb span{{display:flex;flex-direction:column;font-weight:700;font-size:15px;line-height:1.1}}.tb small{{font-family:Dot;font-weight:400;font-size:9px;letter-spacing:.12em;opacity:.6}}
.foot{{height:150px;overflow:hidden}}
.dusk{{position:absolute;inset:0;background:linear-gradient(180deg,#5B4B8A 0%,#E0709A 55%,#FFB36B 100%)}}
.ride2{{animation:ride3 12s linear infinite}}@keyframes ride3{{from{{transform:translateX(-180px)}}to{{transform:translateX(900px)}}}}
.foot::after{{content:"";position:absolute;left:0;right:0;bottom:14px;height:8px;background:repeating-linear-gradient(90deg,{INK} 0 4px,transparent 4px 18px);opacity:.5}}
.fl{{position:absolute;left:0;right:0;top:22px;text-align:center;color:#fff;font-family:Hand;font-size:21px}}
.strapw{{transform-origin:50% 0;animation:strap 2.8s ease-in-out infinite}}@keyframes strap{{0%,100%{{rotate:-4deg}}50%{{rotate:4deg}}}}
.band5{{background:{MINTL};padding:34px 36px 40px;height:auto;box-sizing:border-box;padding-bottom:64px}}
.stackp{{width:100%;display:flex;flex-wrap:wrap;justify-content:center;gap:12px 9px}}.stackp .pill{{justify-content:center;font-size:15px;padding:7px 15px;animation:float 5s ease-in-out infinite}}.stackp .pill:nth-child(3n){{animation-delay:-1.6s}}.stackp .pill:nth-child(3n+1){{animation-delay:-3.1s}}
.vend{{position:absolute;left:36px;top:120px;width:600px;height:370px;border-radius:22px 22px 14px 14px;background:linear-gradient(180deg,#F58A77,#E0604D);border:2.5px solid {INK};box-shadow:0 0 0 6px #fff,0 10px 18px rgba(35,48,106,.25)}}
.vtop{{position:absolute;left:14px;right:14px;top:12px;height:30px;border-radius:10px;background:#1B2044;border:2px solid {INK};overflow:hidden;display:flex;align-items:center;justify-content:center}}
.vled{{font-family:Dot;font-size:13px;color:#FFD25E;letter-spacing:.12em;text-shadow:0 0 6px rgba(255,210,94,.8);animation:pulse 2.4s ease-in-out infinite}}
.vglass{{position:absolute;left:14px;top:52px;width:468px;height:264px;border-radius:10px;border:2.5px solid {INK};background:linear-gradient(160deg,#E8F4FC,#CFE6F6);display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:repeat(3,1fr);padding:6px 6px 0;box-sizing:border-box;overflow:hidden}}
.slot{{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;border-bottom:4px solid #B9C2CC;padding-bottom:3px}}
.can{{position:relative;width:36px;height:50px;border-radius:7px 7px 6px 6px;background:linear-gradient(90deg,rgba(255,255,255,.45),transparent 35%,transparent 70%,rgba(0,0,0,.12)),var(--c);border:2px solid {INK}}}
.rim{{position:absolute;left:3px;right:3px;top:-5px;height:5px;border-radius:3px 3px 0 0;background:#D7DCE2;border:1.5px solid {INK};border-bottom:none}}
.lbl{{position:absolute;left:0;right:0;top:12px;text-align:center;font-family:Dela;font-size:13px;color:#fff;text-shadow:0 1px 0 {INK}}}
.ptag{{margin-top:4px;max-width:74px;font-family:Dot;font-size:10.5px;white-space:nowrap;line-height:1.1;text-align:center;background:#fff;border:1px solid {INK};border-radius:3px;padding:1px 3px;animation:lit 7.2s steps(1) infinite}}
@keyframes lit{{0%,5%{{background:#FFD25E;box-shadow:0 0 8px #FFD25E}}6%,100%{{background:#fff;box-shadow:none}}}}
.reflect{{position:absolute;left:0;top:0;width:60px;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);animation:refl 6s ease-in-out infinite;pointer-events:none}}
@keyframes refl{{0%{{transform:translateX(-80px) skewX(-15deg)}}60%,100%{{transform:translateX(460px) skewX(-15deg)}}}}
.vside{{position:absolute;right:14px;top:52px;width:82px;height:264px;border-radius:10px;background:#F7F2E6;border:2.5px solid {INK};display:flex;flex-direction:column;align-items:center;gap:12px;padding-top:16px;box-sizing:border-box}}
.coin{{width:10px;height:30px;border-radius:5px;background:#1B2044}}
.vb{{width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff,#7DB8EE);border:2px solid {INK};animation:vbp 2.4s steps(1) infinite}}
.vb:nth-child(3){{animation-delay:.8s}}.vb:nth-child(4){{animation-delay:1.6s}}
@keyframes vbp{{0%,30%{{filter:brightness(1.25) drop-shadow(0 0 6px #7DB8EE)}}31%,100%{{filter:none}}}}
.vnote{{font-family:Hand;font-size:14px;text-align:center;line-height:1}}
.vout{{position:absolute;left:150px;right:190px;bottom:10px;height:34px;border-radius:8px;background:#1B2044;border:2px solid {INK};overflow:hidden}}
.drop{{position:absolute;left:50%;top:-50px;margin-left:-16px;animation:drop 7.2s ease-in infinite}}
.drop .can{{transform:rotate(90deg)}}
@keyframes drop{{0%,70%{{transform:translateY(0);opacity:0}}72%{{opacity:1}}82%,94%{{transform:translateY(58px);opacity:1}}100%{{transform:translateY(58px);opacity:0}}}}
.bagw{{position:absolute;right:70px;top:60px;width:150px;animation:bob 4s ease-in-out infinite}}
.ltag{{position:absolute;padding:3px 8px;font-family:Dot;font-size:10px;background:#FFF3CF;border:1.5px solid {INK};border-radius:3px 3px 8px 8px;transform-origin:50% -10px;animation:tagsw 2.6s ease-in-out infinite}}
@keyframes tagsw{{0%,100%{{rotate:-8deg}}50%{{rotate:8deg}}}}
.aside3{{position:absolute;left:36px;top:322px;width:520px;text-align:left;transform-origin:left;font-family:Hand;font-size:20px;color:{LAVD};transform:rotate(-2deg)}}
.clockc{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}}
.clock{{position:relative;width:130px}}.clock svg{{width:130px;height:130px;display:block;filter:drop-shadow(0 6px 8px rgba(35,48,106,.25))}}
.sec{{animation:spin 60s linear infinite;transform-origin:60px 60px}}
.pole{{width:10px;height:26px;margin:-4px auto 0;background:linear-gradient(90deg,#8D949E,#DDE1E6,#8D949E);border:1.5px solid {INK};border-top:none}}
.clockc .auto{{text-align:center;font-size:17px;line-height:1.25}}.clockc .auto b{{font-family:Dot;font-weight:400;font-size:12px}}
.petals{{position:absolute;left:0;top:0;width:880px;height:100%;pointer-events:none;overflow:hidden;z-index:20}}
.pt{{position:absolute;animation:fall linear infinite}}
@keyframes fall{{0%{{transform:translate(0,0) rotate(0);opacity:0}}8%{{opacity:1}}50%{{transform:translate(-30px,300px) rotate(180deg)}}92%{{opacity:1}}100%{{transform:translate(20px,620px) rotate(360deg);opacity:0}}}}
@keyframes flicker{{0%,100%{{transform:scale(1,1) skewX(0)}}25%{{transform:scale(.96,1.07) skewX(-3deg)}}50%{{transform:scale(1.03,.95) skewX(2deg)}}75%{{transform:scale(.98,1.05) skewX(3deg)}}}}
.flicker{{animation:flicker 1.1s ease-in-out infinite;transform-origin:50% 100%}}
@keyframes coolf{{0%,100%{{transform:rotate(11deg) translateY(0)}}50%{{transform:rotate(6deg) translateY(-3px)}}}}
.cool{{animation:coolf 3s ease-in-out infinite}}
.cool2{{animation:coolf 3s ease-in-out infinite;display:block}}
.spinb{{animation:spin 14s linear infinite}}
.lamp{{position:absolute;width:16px;height:16px;margin:-8px 0 0 -8px;border-radius:50%;background:radial-gradient(circle,#FFE2D6 0,#FF5A3C 45%,rgba(255,60,40,0) 72%);box-shadow:0 0 14px 6px rgba(255,70,40,.75);z-index:3;animation:lamp 1.2s steps(1) infinite}}
@keyframes lamp{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
.pysn{{animation:pysn 2.4s ease-in-out infinite;transform-origin:50% 100%}}@keyframes pysn{{0%,100%{{transform:rotate(-5deg) scale(1)}}50%{{transform:rotate(5deg) scale(1.05)}}}}
.slither{{animation:slither 3.2s ease-in-out infinite}}@keyframes slither{{0%,100%{{transform:translateX(-3px)}}50%{{transform:translateX(3px)}}}}
.snb{{animation:snb 1.6s ease-in-out infinite}}@keyframes snb{{50%{{d:path("M10 34 C 26 52, 40 22, 56 38 S 84 36, 98 30")}}}}
.snh{{}}
.tongue{{animation:tongue 1.6s steps(1) infinite}}@keyframes tongue{{0%,60%{{opacity:0}}61%,80%{{opacity:1}}81%,100%{{opacity:0}}}}
@keyframes glint{{0%,60%{{transform:translateX(-30px)}}100%{{transform:translateX(110px)}}}}
.glint{{animation:glint 3s ease-in-out infinite}}
@keyframes march{{to{{stroke-dashoffset:-20}}}}.march{{animation:march 2.5s linear infinite}}
.wedge{{position:absolute;left:0;display:block;z-index:1}}
.act{{background:{PAPER};padding:6px 36px 30px}}
.acth{{display:flex;align-items:center;justify-content:space-between}}.acth .head{{margin-bottom:0}}
.stats5{{display:grid;grid-template-columns:1.1fr 1fr 1fr .9fr 1fr;gap:12px;margin-top:30px}}
.stats5 .sc{{padding:18px 6px 12px}}.stats5 .sc b{{font-size:34px}}.stats5 .sc span{{font-size:12px}}
.flipw{{text-align:right}}
.fcl{{font-family:Dot;font-size:11px;letter-spacing:.12em;margin-bottom:5px}}
.flip{{display:inline-flex;align-items:center;gap:4px;padding:7px 9px;border-radius:12px;background:{INK};box-shadow:0 6px 0 rgba(35,48,106,.2)}}
.fc{{position:relative;width:30px;height:42px;border-radius:6px;background:linear-gradient(180deg,#2E3A80 50%,#273270 50%);display:flex;align-items:center;justify-content:center;overflow:hidden;perspective:120px}}
.fc::after{{content:"";position:absolute;left:0;right:0;top:50%;height:1.5px;background:#141A45}}
.fc i{{font-style:normal;font-family:Dela;font-size:26px;color:#FFE9A8;animation:flipd 6s ease-in-out infinite;animation-delay:inherit}}
@keyframes flipd{{0%,88%{{transform:rotateX(0)}}93%{{transform:rotateX(90deg)}}98%,100%{{transform:rotateX(0)}}}}
.colon{{font-family:Dela;font-size:24px;color:#FFE9A8;animation:pulse 1s steps(1) infinite}}
.ap{{font-family:Dot;font-size:12px;color:#FFE9A8;margin-left:4px}}
.fcs{{font-family:Hand;font-size:16px;margin-top:6px}}

@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""
FIT = """<script>(function(){function f(){var s=Math.min(1,document.documentElement.clientWidth/880);document.querySelector('.page').style.zoom=s;}f();addEventListener('resize',f);})();</script>"""
import random
rnd = random.Random(7)
petals = '<div class="petals">' + "".join(f'<img class="pt" src="{"web/i_leaf.svg" if _k % 3 == 2 else "web/i_sakura.webp"}" alt="" style="left:{rnd.randint(10,860)}px;top:{rnd.randint(0,4300)}px;width:{rnd.randint(12,22)}px;animation-duration:{rnd.uniform(11,18):.1f}s;animation-delay:{-rnd.uniform(0,18):.1f}s;opacity:{rnd.uniform(.6,.95):.2f}">' for _k in range(36)) + '</div>'
html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Profile preview</title>'
        f'<style>{CSS}</style></head><body><div class="page">{hero_body}{header}{track(PAPER, PAPER)}{s12}{s3}{s4}{track(SKYL, MINTL)}{s56}{s7}{s8}{petals}</div></body></html>')
open(os.environ.get('TRAIN_OUT', 'index.html'), 'w').write(html)
print('ok', len(html) // 1024, 'KB')
