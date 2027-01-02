import json
SC=0.35256; GX,GY,GW,GH=round(476*SC,1),round(424*SC,1),544,306
SW,SH=1018,361; TW=700; V=80.0
_mid=[('02_kamakura','KAMAKURA',''),('03_fuji','FUJI COUNTRYSIDE',''),('04_fukuoka','FUKUOKA','')]
scenes=[('01_tokyo_morning','TOKYO','')]+_mid+[('05_tokyo_evening','TOKYO · EVENING','')]+_mid
L=len(scenes)*(SW+TW); FAST=1.0
_bp=[0.0]
for _i in range(len(scenes)):
    _t=_i*(SW+TW)+SW; _bp+=[_t-GW,_t+TW]
_bp.append(float(L))
_tm=[0.0]
for _k in range(1,len(_bp)):
    _d=_bp[_k]-_bp[_k-1]; _tm.append(_tm[-1]+(FAST if _k%2==0 else _d/V))
dur=_tm[-1]
def tat(x):
    for _k in range(1,len(_bp)):
        if x<=_bp[_k]: return _tm[_k-1]+(x-_bp[_k-1])/(_bp[_k]-_bp[_k-1])*(_tm[_k]-_tm[_k-1])
    return dur
def pct(x): return round(100*tat(x)/dur,3)
run_kf="@keyframes run{"+"".join(f"{round(100*_tm[k]/dur,3)}%{{transform:translateX(-{_bp[k]:.0f}px)}}" for k in range(len(_bp)))+"}"
segs=[]; x=0; starts=[]
for i,(n,_,_) in enumerate(scenes):
    starts.append(x); segs.append(('scene',n,x)); x+=SW; segs.append(('tunnel',i,x)); x+=TW
segs.append(('scene',scenes[0][0],x))  # loop copy
tunnels=[s[2] for s in segs if s[0]=='tunnel']
# sky: evening between tunnel3 mid-cover and tunnel4 mid-cover
ev_on=pct(tunnels[3]+78); ev_off=pct(tunnels[4]+78)
sky_kf=f"@keyframes sky{{0%,{ev_on-0.2}%{{opacity:0}}{ev_on}%,{ev_off-0.2}%{{opacity:1}}{ev_off}%,100%{{opacity:0}}}}"
# near layer hidden while any tunnel overlaps the glass
stops=["0%{opacity:1}"]
for t in tunnels:
    a,b=pct(t-GW),pct(t-GW+40); c,d=pct(t+TW-40),pct(t+TW)
    stops+= [f"{max(a,0)}%{{opacity:1}}",f"{b}%{{opacity:0}}",f"{c}%{{opacity:0}}",f"{min(d,100)}%{{opacity:1}}"]
_sh=["0%{transform:none}"]
import math
for t in tunnels:
    a,b=pct(t-GW),pct(t+TW); n=14
    _sh.append(f"{max(a-0.01,0)}%{{transform:none}}")
    for k in range(1,n):
        p=a+(b-a)*k/n; amp=2.6*math.sin(math.pi*k/n)+0.6
        dx=amp*(1 if k%2 else -1); dy=amp*0.8*(1 if k%3 else -1); r=0.35*(1 if k%2 else -1)
        _sh.append(f"{p:.3f}%{{transform:translate({dx:.1f}px,{dy:.1f}px) rotate({r}deg)}}")
    _sh.append(f"{b+0.01}%{{transform:none}}")
shake_kf="@keyframes tsh{"+"".join(_sh)+"100%{transform:none}}.tshake{animation:tsh "+f"{dur:.1f}"+"s linear infinite;transform-origin:50% 60%}"
near_kf="@keyframes near{"+"".join(stops)+"100%{opacity:1}}"
_sp=["0%{opacity:0}"]
for t in tunnels:
    a,b=pct(t-GW+60),pct(t-GW+180); c,d=pct(t+TW-160),pct(t+TW-40)
    _sp+=[f"{a}%{{opacity:0}}",f"{b}%{{opacity:1}}",f"{c}%{{opacity:1}}",f"{d}%{{opacity:0}}"]
near_kf+="@keyframes spd{"+"".join(_sp)+"100%{opacity:0}}"
# station sign: label i visible from mid-tunnel (i-1) to mid-tunnel i
sign_kf=[]; signs=""
for i,(n,en,jp) in enumerate(scenes):
    on=0 if i==0 else pct(tunnels[i-1]+78); off=pct(tunnels[i]+78)
    if i==0: kf=f"0%,{off-0.2}%{{opacity:1}}{off}%,100%{{opacity:0}}"
    else: kf=f"0%,{on-0.2}%{{opacity:0}}{on}%,{off-0.2}%{{opacity:1}}{off}%,100%{{opacity:0}}"
    if i==len(scenes)-1: kf=f"0%,{on-0.2}%{{opacity:0}}{on}%,{off-0.2}%{{opacity:1}}{off}%,100%{{opacity:0}}"
    sign_kf.append(f"@keyframes st{i}{{{kf}}}.st{i}{{animation:st{i} {dur:.1f}s linear infinite}}")
    signs+=f'<div class="st{i}" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:10px;padding-left:30px;opacity:0"><span>{en}</span></div>'
# first label visible at start: override initial opacity
signs=signs.replace('class="st0" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:10px;padding-left:30px;opacity:0"','class="st0" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:10px;padding-left:30px;opacity:1"')
def seg_html(s, src):
    kind,v,x=s
    if kind=='scene':
        return f'<img src="{src(v)}" alt="" style="position:absolute;left:{x}px;bottom:0;width:{SW}px;height:{SH}px">'
    return (f'<div style="position:absolute;left:{x-40}px;bottom:0;width:{TW+80}px;height:{GH+16}px;'
            f'background:url({src("tunnel")}) repeat-x 0 0/auto 100%;'
            f'box-shadow:inset 60px 0 40px -20px #1B2233,inset -60px 0 40px -20px #1B2233"></div>')
def build(src, fonts_link):
    strip=''.join(seg_html(s,src) for s in segs)
    clouds=''.join(f'<svg aria-hidden="true" style="position:absolute;left:{cx}px;top:{cy}px" width="{w}" height="{w*0.42:.0f}" viewBox="0 0 100 42"><path d="M12 38 C2 38 2 24 14 24 C14 10 34 8 40 18 C46 4 70 6 72 20 C86 16 98 26 90 38 Z" fill="#FFFFFF" opacity="{op}"/></svg>'
                   for cx,cy,w,op in [(40,14,90,.95),(260,40,60,.8),(430,8,110,.9),(690,34,70,.85),(900,12,96,.95),(1120,44,58,.8)])
    air=''.join(f'<path d="M0 {y} q40 -10 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="#FFFFFF" stroke-opacity="{o}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>' for y,o,sw in [(70,.55,3),(110,.35,2),(150,.45,2.5)])
    fence=''.join(f'<span style="position:absolute;left:{k*60}px;bottom:0;width:6px;height:30px;background:#5E7D3A;border-radius:2px"></span>' for k in range(22))
    css=f"""
.vp{{position:absolute;left:{GX-8}px;top:{GY-8}px;width:{GW+16}px;height:{GH+16}px;overflow:hidden}}
.skyM{{position:absolute;inset:0;background:linear-gradient(180deg,#5FB4F2 0%,#A9DCFA 60%,#E6E4FA 100%)}}
.skyE{{position:absolute;inset:0;background:linear-gradient(180deg,#5B4B8A 0%,#E0709A 45%,#FFB36B 80%,#FFD89A 100%);opacity:0;animation:sky {dur:.1f}s linear infinite}}
@keyframes drift{{from{{transform:translateX(0)}}to{{transform:translateX(-1300px)}}}}
.clouds{{position:absolute;left:0;top:0;width:2600px;height:120px;animation:drift 60s linear infinite}}
@keyframes airf{{from{{transform:translateX(0)}}to{{transform:translateX(-160px)}}}}
.air{{position:absolute;left:0;top:0;animation:airf 5s linear infinite}}
{run_kf}
.strip{{position:absolute;left:0;bottom:0;width:{L+SW}px;height:{GH+16}px;animation:run {dur:.1f}s linear infinite}}
@keyframes fast{{from{{transform:translateX(0)}}to{{transform:translateX(-60px)}}}}
.speed{{position:absolute;inset:0;overflow:hidden;opacity:0;background:linear-gradient(90deg,rgba(255,255,255,.18),rgba(255,255,255,0) 30%,rgba(255,255,255,0) 70%,rgba(255,255,255,.18));animation:spd {dur:.1f}s linear infinite;pointer-events:none}}
.speed span{{position:absolute;height:2px;border-radius:2px;background:linear-gradient(90deg,transparent,rgba(60,80,150,.55) 35%,rgba(120,170,230,.45) 75%,transparent);height:3px;filter:blur(.6px);animation:whoosh .35s linear infinite}}
@keyframes whoosh{{from{{transform:translateX(580px)}}to{{transform:translateX(-320px)}}}}
.nearwrap{{position:absolute;left:0;right:0;bottom:0;height:34px;animation:near {dur:.1f}s linear infinite}}
.near{{position:absolute;left:0;bottom:0;width:1400px;height:34px;animation:fast .35s linear infinite;background:linear-gradient(180deg,transparent 0 18px,#7FA34A 18px 26px,#6A8F3C 26px)}}
@keyframes bird{{0%{{transform:translate(0,0)}}50%{{transform:translate(-120px,-14px)}}100%{{transform:translate(-240px,0)}}}}
.bird{{animation:bird 14s ease-in-out infinite}}
@keyframes flap{{0%,100%{{transform:scaleY(1)}}50%{{transform:scaleY(.4)}}}}
.flap{{animation:flap .5s ease-in-out infinite;transform-origin:50% 60%;transform-box:fill-box}}
@keyframes wglint{{0%,50%{{transform:translateX(-300px) skewX(-20deg)}}100%{{transform:translateX(700px) skewX(-20deg)}}}}
.wglint{{position:absolute;top:{GY}px;left:{GX}px;width:{GW}px;height:{GH}px;overflow:hidden;pointer-events:none}}
.wglint span{{position:absolute;top:0;left:0;width:70px;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.28),transparent);animation:wglint 4s ease-in-out infinite}}
@keyframes sway{{0%,100%{{transform:rotate(-3deg)}}50%{{transform:rotate(3deg)}}}}
.sway{{animation:sway 2.6s ease-in-out infinite;transform-origin:50% 7%}}
@keyframes swing{{0%,100%{{transform:rotate(-9deg)}}50%{{transform:rotate(9deg)}}}}
.swing{{animation:swing 1.9s ease-in-out infinite;transform-origin:50% 0}}
@keyframes breathe{{0%,100%{{transform:scale(1,1)}}50%{{transform:scale(1.015,1.05)}}}}
.breathe{{animation:breathe 3.2s ease-in-out infinite;transform-origin:50% 100%}}
@keyframes zz{{0%{{transform:translate(0,0);opacity:0}}30%{{opacity:1}}100%{{transform:translate(12px,-26px);opacity:0}}}}
.zz{{animation:zz 3s ease-out infinite}}
@keyframes rattle{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-1.2px)}}}}
.rattle{{animation:rattle .45s ease-in-out infinite}}
{sky_kf}{near_kf}{''.join(sign_kf)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""
    body=f"""
<div style="position:relative;width:880px;height:587px;overflow:hidden;background:#F3EEDF">
  <div class="vp">
    <div class="skyM"></div><div class="skyE"></div>
    <svg class="air" aria-hidden="true" width="1400" height="200" viewBox="0 0 1400 200">{air}</svg>
    <div class="clouds">{clouds}{clouds.replace('left:','left:1300px;margin-left:') if False else ''}</div>
    <div class="bird" style="position:absolute;left:420px;top:60px"><svg aria-hidden="true" width="60" height="24" viewBox="0 0 60 24" fill="none" stroke="#2B3A67" stroke-width="2.4" stroke-linecap="round"><path class="flap" d="M2 12 q6 -8 12 0 q6 -8 12 0"/><path class="flap" style="animation-delay:-.2s" d="M34 6 q5 -6 10 0 q5 -6 10 0"/></svg></div>
    <div class="strip">{strip}</div>
    <div class="nearwrap"><div class="near">{fence}</div></div>
    <div class="speed"><span style="top:136px;left:0;width:211px;opacity:0.90;animation-duration:0.41s;animation-delay:-0.31s"></span><span style="top:277px;left:0;width:127px;opacity:0.92;animation-duration:0.38s;animation-delay:-0.10s"></span><span style="top:32px;left:0;width:160px;opacity:0.56;animation-duration:0.31s;animation-delay:-0.10s"></span><span style="top:284px;left:0;width:146px;opacity:0.79;animation-duration:0.22s;animation-delay:-0.09s"></span><span style="top:149px;left:0;width:166px;opacity:0.96;animation-duration:0.37s;animation-delay:-0.07s"></span><span style="top:42px;left:0;width:155px;opacity:0.81;animation-duration:0.31s;animation-delay:-0.06s"></span><span style="top:8px;left:0;width:173px;opacity:0.89;animation-duration:0.41s;animation-delay:-0.07s"></span><span style="top:91px;left:0;width:194px;opacity:0.66;animation-duration:0.26s;animation-delay:-0.37s"></span><span style="top:110px;left:0;width:166px;opacity:0.97;animation-duration:0.36s;animation-delay:-0.41s"></span><span style="top:202px;left:0;width:196px;opacity:0.51;animation-duration:0.30s;animation-delay:-0.39s"></span><span style="top:141px;left:0;width:136px;opacity:0.67;animation-duration:0.38s;animation-delay:-0.25s"></span><span style="top:179px;left:0;width:136px;opacity:0.65;animation-duration:0.38s;animation-delay:-0.20s"></span><span style="top:167px;left:0;width:167px;opacity:0.74;animation-duration:0.36s;animation-delay:-0.02s"></span><span style="top:17px;left:0;width:211px;opacity:0.92;animation-duration:0.22s;animation-delay:-0.33s"></span><span style="top:193px;left:0;width:216px;opacity:0.79;animation-duration:0.22s;animation-delay:-0.02s"></span><span style="top:98px;left:0;width:279px;opacity:0.98;animation-duration:0.26s;animation-delay:-0.32s"></span><span style="top:242px;left:0;width:208px;opacity:0.76;animation-duration:0.40s;animation-delay:-0.11s"></span><span style="top:242px;left:0;width:147px;opacity:0.79;animation-duration:0.38s;animation-delay:-0.15s"></span><span style="top:157px;left:0;width:129px;opacity:0.72;animation-duration:0.42s;animation-delay:-0.09s"></span><span style="top:268px;left:0;width:276px;opacity:0.68;animation-duration:0.25s;animation-delay:-0.12s"></span><span style="top:285px;left:0;width:143px;opacity:0.66;animation-duration:0.28s;animation-delay:-0.07s"></span><span style="top:46px;left:0;width:280px;opacity:0.57;animation-duration:0.36s;animation-delay:-0.42s"></span><span style="top:88px;left:0;width:132px;opacity:0.54;animation-duration:0.34s;animation-delay:-0.39s"></span><span style="top:22px;left:0;width:180px;opacity:0.87;animation-duration:0.29s;animation-delay:-0.11s"></span><span style="top:221px;left:0;width:157px;opacity:0.53;animation-duration:0.40s;animation-delay:-0.01s"></span><span style="top:258px;left:0;width:205px;opacity:0.92;animation-duration:0.25s;animation-delay:-0.31s"></span><span style="top:73px;left:0;width:281px;opacity:0.95;animation-duration:0.30s;animation-delay:-0.07s"></span><span style="top:196px;left:0;width:158px;opacity:0.53;animation-duration:0.30s;animation-delay:-0.06s"></span><span style="top:92px;left:0;width:253px;opacity:0.73;animation-duration:0.32s;animation-delay:-0.31s"></span><span style="top:251px;left:0;width:190px;opacity:0.65;animation-duration:0.30s;animation-delay:-0.06s"></span><span style="top:199px;left:0;width:256px;opacity:0.98;animation-duration:0.35s;animation-delay:-0.21s"></span><span style="top:179px;left:0;width:166px;opacity:0.54;animation-duration:0.27s;animation-delay:-0.33s"></span><span style="top:263px;left:0;width:212px;opacity:0.53;animation-duration:0.38s;animation-delay:-0.15s"></span><span style="top:23px;left:0;width:198px;opacity:0.68;animation-duration:0.36s;animation-delay:-0.12s"></span><span style="top:254px;left:0;width:187px;opacity:0.88;animation-duration:0.36s;animation-delay:-0.12s"></span><span style="top:180px;left:0;width:286px;opacity:0.59;animation-duration:0.39s;animation-delay:-0.20s"></span><span style="top:134px;left:0;width:203px;opacity:0.84;animation-duration:0.31s;animation-delay:-0.34s"></span><span style="top:188px;left:0;width:209px;opacity:0.64;animation-duration:0.29s;animation-delay:-0.39s"></span><span style="top:215px;left:0;width:209px;opacity:0.96;animation-duration:0.25s;animation-delay:-0.36s"></span><span style="top:236px;left:0;width:213px;opacity:0.98;animation-duration:0.32s;animation-delay:-0.22s"></span><span style="top:91px;left:0;width:170px;opacity:0.92;animation-duration:0.41s;animation-delay:-0.20s"></span><span style="top:46px;left:0;width:291px;opacity:0.87;animation-duration:0.25s;animation-delay:-0.33s"></span></div>
  </div>
  <div class="tshake" style="position:absolute;inset:0"><div class="rattle" style="position:absolute;inset:0">
    <img src="{src('window')}" alt="" style="position:absolute;left:0;top:0;width:880px;height:587px">
    <div class="wglint"><span></span></div>
    <div style="position:absolute;left:312px;top:96px;width:256px;height:34px;border-radius:8px;background:#141622;border:2px solid #3A3F57;box-shadow:inset 0 0 12px rgba(0,0,0,.6);font-family:'DotGothic16',monospace;font-size:15px;color:#FFB347;text-shadow:0 0 6px rgba(255,160,60,.8);overflow:hidden">
      <span style="position:absolute;left:10px;top:10px;font-size:10px;color:#7CE0A0">NEXT</span>{signs}</div>
    <div style="position:absolute;left:0;right:0;top:5px;height:10px;border-radius:5px;background:linear-gradient(180deg,#F4F6F8,#A9B0B8 55%,#7C848E);box-shadow:0 3px 5px rgba(0,0,0,.25)"></div>
    <img class="sway" src="{src('strap')}" alt="" style="position:absolute;left:96px;top:0;width:52px">
    <img class="sway" src="{src('strap')}" alt="" style="position:absolute;left:300px;top:0;width:52px;animation-delay:-.7s">
    <img class="sway" src="{src('strap')}" alt="" style="position:absolute;left:528px;top:0;width:52px;animation-delay:-1.5s">
    <img class="sway" src="{src('strap')}" alt="" style="position:absolute;left:732px;top:0;width:52px;animation-delay:-1.1s">
    <img class="swing" src="{src('windchime')}" alt="" style="position:absolute;left:662px;top:134px;width:40px;animation-delay:-.8s">
    <img src="{src('bento')}" alt="" style="position:absolute;left:350px;top:458px;width:90px;filter:drop-shadow(0 4px 3px rgba(80,50,20,.35))">
    <img src="{src('coffee')}" alt="" style="position:absolute;left:497px;top:466px;width:26px;filter:drop-shadow(0 3px 2px rgba(80,50,20,.35))">
    <div class="breathe" style="position:absolute;left:566px;top:419px;width:150px"><img src="{src('cat')}" alt="" style="width:150px;display:block"></div>
    <svg aria-hidden="true" style="position:absolute;left:602px;top:392px" width="40" height="40" viewBox="0 0 40 40"><text class="zz" x="4" y="34" font-family="Arial" font-weight="700" font-size="15" fill="#2B3A67">z</text><text class="zz" x="16" y="26" font-family="Arial" font-weight="700" font-size="11" fill="#2B3A67" style="animation-delay:-1.5s">z</text></svg>
  </div></div>
</div>"""
    return css, body, dur
if __name__=='__main__':
    css,body,dur=build(lambda n:f'web/{n}.webp','')
    open('hero_preview.html','w').write(f'<html><head><link href="https://fonts.googleapis.com/css2?family=DotGothic16&display=swap" rel="stylesheet"><style>body{{margin:0;background:#222}}{css}</style></head><body>{body}</body></html>')
    print('loop seconds',round(dur,1))
