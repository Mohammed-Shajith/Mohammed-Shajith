import datetime as dt, re

def journey_log(data, INK, PAPER, LAV, LAVD, LAVL, CORAL, SUN):
    days = data["days"]
    weeks = [[c for _, c in w] for w in days]
    contrib_week = [sum(w) * 7 / len(w) for w in weeks]
    commit_week = [v * 7 / len(w) for v, w in zip(data["commit_weeks"], weeks)]
    cw = 778; ncols = len(weeks); pitch = cw / ncols; dot = pitch - 3
    TIP, CH, MR = 50, 112, 18
    gy = TIP + CH + MR; plot_h = gy + 7 * pitch
    xs = [i * pitch + dot / 2 for i in range(ncols)]
    peak = max(max(contrib_week), max(commit_week), 1)
    sc = [v / peak for v in contrib_week]; sm = [v / peak for v in commit_week]
    def sp(vals):
        pts = [(xs[i], CH - 8 - v * 88) for i, v in enumerate(vals)]
        d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            mx = (x0 + x1) / 2; d += f" C{mx:.1f} {y0:.1f} {mx:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
        return d
    line = sp(sc); line2 = sp(sm); area = line + f" L{xs[-1]:.1f} {CH} L{xs[0]:.1f} {CH} Z"
    pk = max(range(ncols), key=lambda i: contrib_week[i])
    pk_x, pk_y = xs[pk], CH - 8 - sc[pk] * 88
    pk_anchor = "end" if pk_x > cw - 140 else "start"; pk_dx = -10 if pk_anchor == "end" else 10
    flat = [(d, c) for w in days for d, c in w]
    best = max(flat, key=lambda t: t[1])
    fmt = lambda iso: dt.date.fromisoformat(iso).strftime("%d %b %Y")
    levels = sorted({c for w in weeks for c in w if c > 0}) or [1]
    q = lambda p: levels[min(len(levels) - 1, int(p * len(levels)))]
    cuts = [q(.25), q(.5), q(.75)] if len(levels) >= 4 else levels[:-1] + [10 ** 9] * (4 - len(levels))
    shades = ["#E6E0D2", "#D8CFF5", LAV, LAVD, INK]
    shade = lambda c: shades[0] if c == 0 else shades[1 + sum(c > t for t in cuts)]
    pos = {}
    for c, w in enumerate(days):
        for d, v in w:
            r = (dt.date.fromisoformat(d).weekday() + 1) % 7
            pos[d] = (c * pitch, gy + r * pitch)
    dots = "".join(f'<span style="position:absolute;left:{pos[d][0]:.1f}px;top:{pos[d][1]:.1f}px;width:{dot:.1f}px;height:{dot:.1f}px;border-radius:50%;background:{shade(v)}'
                   + (f';box-shadow:0 0 0 2px #fff,0 0 0 3.5px {CORAL}' if (d, v) == best else '') + '"></span>' for d, v in flat)
    mcols, mdays = {}, {}
    for c, w in enumerate(days): mcols.setdefault(w[0][0][:7], []).append(c)
    for d, v in flat: mdays.setdefault(d[:7], []).append((d, v))
    tm = [m for m in sorted(mcols) if m in mdays]; n = len(tm); slot = 2.4; total = n * slot; vis = 100 / n
    tour = labels = ""
    for i, m in enumerate(tm):
        cols = mcols[m]; x0 = cols[0] * pitch - 3; wb = len(cols) * pitch + 3
        md = mdays[m]; tot = sum(v for _, v in md); act = sum(1 for _, v in md if v > 0); bd, bv = max(md, key=lambda t: t[1])
        name = dt.date.fromisoformat(m + "-01").strftime("%b %Y").upper(); tw = 246
        tx = min(max(x0 + wb / 2 - tw / 2, 0), cw - tw); ax = x0 + wb / 2 - tx
        tour += (f'<div class="jtour" style="animation-delay:{i * slot:.1f}s">'
                 f'<div style="position:absolute;left:{x0:.1f}px;top:{TIP - 4}px;width:{wb:.1f}px;height:{plot_h - TIP + 7:.1f}px;border:2px dashed {INK};border-radius:10px;background:rgba(183,166,232,.22)"></div>'
                 f'<div style="position:absolute;left:{tx:.1f}px;top:0;width:{tw}px;padding:5px 8px;border-radius:9px;background:{INK};color:#fff;font-family:Quick;font-size:11px;line-height:1.4;white-space:nowrap;text-align:center;box-sizing:border-box">'
                 f'<span style="color:{SUN}">{name}</span> · {tot} contributions · {act} active days<br/>busiest: {dt.date.fromisoformat(bd).day} {dt.date.fromisoformat(bd).strftime("%b")} ({bv})'
                 f'<span style="position:absolute;left:{ax - 6:.1f}px;bottom:-6px;width:12px;height:12px;background:{INK};transform:rotate(45deg)"></span></div></div>')
        if len(cols) >= 2:
            labels += f'<span style="position:absolute;left:{cols[0] * pitch:.1f}px;top:{TIP + CH + 3}px;font-family:Quick;font-size:10.5px;color:{INK}">{name[:3]}</span>'
    nz = sorted(v for _, v in flat if v > 0); usual = nz[len(nz) // 2] if nz else 1
    bar = max(usual * 2, nz[int(len(nz) * .9)] if nz else 2, 2)
    fd = []
    for d, v in sorted(flat, key=lambda t: -t[1]):
        if v < bar or len(fd) == 6: break
        if all(abs((dt.date.fromisoformat(d) - dt.date.fromisoformat(o)).days) > 24 for o, _ in fd): fd.append((d, v))
    k = 1 / 7.5
    P = lambda d: re.sub(r"-?\d+(?:\.\d+)?", lambda m: f"{float(m.group()) * k:.2f}", d)
    fill_shape = P("M180 685 L180 390 C260 380 320 395 360 430 C430 440 500 460 560 505 L480 280 C400 310 370 315 350 295 C325 270 330 200 360 155 L515 165 L715 560 C650 650 450 700 350 650 C300 670 240 690 180 685 Z")
    outer = P("M180 685 C240 690 300 670 350 650 C450 700 650 650 715 560 L515 165 L360 155 C335 160 322 225 332 268 C337 285 345 293 360 298 C385 305 420 295 480 280 L535 470")
    thumb = P("M365 238 C380 245 385 255 372 266 L345 282"); upper = P("M180 390 C255 380 320 395 362 432")
    bicep = P("M295 462 C360 420 470 418 560 505"); under = P("M340 550 C385 578 450 582 500 562")
    lw = 'stroke-width="5.6" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    arm = (f'<svg width="34" height="34" viewBox="10 10 90 90" overflow="visible"><g transform="translate(110 0) scale(-1 1)"><g class="jtense">'
           f'<g class="jpow" stroke="{CORAL}" stroke-width="5" stroke-linecap="round"><path d="M27 47 L23 41"/><path d="M34 45 L34 37"/><path d="M41 47 L44 41"/></g>'
           f'<path d="{fill_shape}" fill="#fff"/><path d="{outer}" stroke="{INK}" {lw}/><path d="{thumb}" stroke="{INK}" {lw}/><path d="{upper}" stroke="{INK}" {lw}/>'
           f'<g class="jbicep"><path d="{bicep}" fill="#fff" stroke="{INK}" {lw.replace("fill=\"none\"", "")}/><path d="{under}" stroke="{INK}" {lw}/></g></g></g></svg>')
    flex = ""
    for i, (d, v) in enumerate(fd):
        x, y = pos[d]; cx = x + dot / 2; aw, ah = 40, 34; axx = min(max(cx - aw / 2, 0), cw - aw)
        below = (y - gy) / pitch < 2.5; ay = y + dot + 12 if below else y - ah - 12
        day = dt.date.fromisoformat(d); delay = -i * 1.7
        L = lambda cls, inner: f'<span class="{cls}" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;animation-delay:{delay:.1f}s">{inner}</span>'
        halo = "text-shadow:0 0 3px #fff,0 0 3px #fff,0 0 6px #fff"
        flex += (f'<span style="position:absolute;left:{x - 2:.1f}px;top:{y - 2:.1f}px;width:{dot + 4:.1f}px;height:{dot + 4:.1f}px;border-radius:50%;border:2px solid {CORAL};box-sizing:border-box"></span>'
                 + (f'<span style="position:absolute;left:{cx - .6:.1f}px;top:{y + dot:.1f}px;width:1.2px;height:{ay - (y + dot) + 2:.1f}px;background:{INK}"></span>' if below else
                    f'<span style="position:absolute;left:{cx - .6:.1f}px;top:{ay + ah - 2:.1f}px;width:1.2px;height:{y - (ay + ah) + 1:.1f}px;background:{INK}"></span>')
                 + f'<div style="position:absolute;left:{axx:.1f}px;top:{ay:.1f}px;width:{aw}px;height:{ah}px">' + L("jfa", arm)
                 + L("jfb", f'<span style="font-family:Quick;color:{INK};font-size:11.5px;white-space:nowrap;{halo}">{day.day} {day.strftime("%b")}</span>')
                 + L("jfc", f'<span style="font-family:Dela;color:{CORAL};font-size:24px;line-height:1;{halo}">{v}</span>') + '</div>')
    css = (".jfb,.jfc{opacity:0}@keyframes jfa{0%,30%{opacity:1}35%,95%{opacity:0}100%{opacity:1}}@keyframes jfb{0%,33%{opacity:0}38%,62%{opacity:1}67%,100%{opacity:0}}"
           "@keyframes jfc{0%,65%{opacity:0}70%,92%{opacity:1}97%,100%{opacity:0}}.jfa{animation:jfa 6s infinite}.jfb{animation:jfb 6s infinite}.jfc{animation:jfc 6s infinite}"
           "@keyframes jbulge{0%,100%{transform:scale(1,.82)}40%,62%{transform:scale(1.06,1.22)}}.jbicep{transform-box:view-box;transform-origin:57px 72px;animation:jbulge 1.6s cubic-bezier(.65,0,.35,1) infinite}"
           "@keyframes jtense{0%,100%{transform:rotate(0)}40%,62%{transform:rotate(-3deg) scale(1.03)}}.jtense{transform-box:view-box;transform-origin:80px 85px;animation:jtense 1.6s cubic-bezier(.65,0,.35,1) infinite}"
           "@keyframes jpow{0%,32%{opacity:0;transform:scale(.6)}46%,60%{opacity:1;transform:scale(1)}78%,100%{opacity:0;transform:scale(1.15)}}.jpow{transform-box:view-box;transform-origin:34px 44px;animation:jpow 1.6s ease-out infinite}"
           f"@keyframes jtour{{0%{{opacity:0}}0.6%{{opacity:1}}{vis - .6:.2f}%{{opacity:1}}{vis:.2f}%,100%{{opacity:0}}}}.jtour{{opacity:0;animation:jtour {total:.1f}s linear infinite}}"
           "@keyframes jmarch{to{stroke-dashoffset:-20}}.jmarch{animation:jmarch 1.6s linear infinite}"
           "@keyframes jpulse{0%,100%{r:5}50%{r:7}}.jpulse{animation:jpulse 1.6s ease-in-out infinite}")
    html = f"""<section class="band6"><style>{css}</style>
  <div class="logh"><b>Journey log · commits &amp; contributions</b><span>{ncols} weeks → today</span></div>
  <div style="position:relative;width:{cw}px;height:{plot_h:.0f}px;margin-top:4px">
    <svg style="position:absolute;left:0;top:{TIP}px;overflow:visible" width="{cw}" height="{CH}" viewBox="0 0 {cw} {CH}" fill="none" aria-hidden="true">
      <path d="{area}" fill="{LAVD}" opacity=".16"/>
      <path d="{line}" stroke="{LAVD}" stroke-width="3" stroke-linejoin="round"/>
      <path class="jmarch" d="{line2}" stroke="{CORAL}" stroke-width="2.2" stroke-dasharray="5 5"/>
      <line x1="{pk_x:.1f}" y1="{pk_y:.1f}" x2="{pk_x:.1f}" y2="{CH}" stroke="{INK}" stroke-width="1" stroke-dasharray="2 3"/>
      <circle class="jpulse" cx="{pk_x:.1f}" cy="{pk_y:.1f}" r="5" fill="{SUN}" stroke="{INK}" stroke-width="2"/>
      <text x="{pk_x + pk_dx:.1f}" y="{max(pk_y - 2, 12):.1f}" text-anchor="{pk_anchor}" font-family="Quick" font-weight="600" font-size="11" fill="{INK}">peak week · {round(contrib_week[pk])}</text>
    </svg>
    {labels}{dots}{tour}{flex}
  </div>
  <div style="font-family:Quick;font-size:11.5px;display:flex;align-items:center;gap:8px;margin-top:14px"><span style="width:11px;height:11px;border-radius:50%;background:{INK};box-shadow:0 0 0 2px #fff,0 0 0 3.5px {CORAL}"></span>busiest day · {fmt(best[0])} · {best[1]} contributions · the flexing arm marks the above-usual days</div>
  <div style="font-family:Quick;display:flex;gap:18px;font-size:11.5px;align-items:center;margin-top:8px">
    <span style="display:flex;align-items:center;gap:6px"><span style="width:18px;height:3px;background:{LAVD}"></span>contributions / week</span>
    <span style="display:flex;align-items:center;gap:6px"><span style="width:18px;border-top:2px dashed {CORAL}"></span>commits / week</span>
    <span style="margin-left:auto;display:flex;align-items:center;gap:4px">less {''.join(f'<span style="width:11px;height:11px;border-radius:50%;background:{s}"></span>' for s in shades)} more</span>
  </div>
</section>"""
    return html
