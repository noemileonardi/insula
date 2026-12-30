L='M356 152 C348 150 336 152 324 162 C306 178 300 204 280 222 C256 246 240 262 242 292 C244 326 278 346 304 366 C322 380 330 396 318 418 C338 414 352 402 356 392 Z'
R='M374 190 C374 172 384 166 396 170 C410 176 418 196 428 222 C440 252 472 268 486 296 C500 328 488 372 458 398 C436 418 410 426 392 426 C380 426 374 418 374 406 Z'
G,GO,GO2,CR,INK,LIL,VI,MUT,RED='#1E3A2F','#B39874','#D9BE8C','#F4EEE3','#1E2A24','#CDB8D8','#5B3A66','#5B6760','#B9604F'
N=10
import math, random
def A(k,t,d=.8,extra=''):  # entrance animation style
    return f'style="--k:{k};--t:{t}s;--d:{d}s;{extra}"'
def sym(x,y,h,lc,rc,lo,ro):
    sc=h/276
    return f'<svg class="abs fl3" style="left:{x}px;top:{y}px" width="{250*sc+20}" height="{h+20}" viewBox="236 146 260 286"><path d="{L}" fill="{lc}" fill-opacity="{lo}"/><path d="{R}" fill="{rc}" fill-opacity="{ro}"/></svg>'
def ic(paths,size=96,c=GO,sw=2.4,t=0,cls=''):
    ps=paths.replace('<path ','<path pathLength="1" class="dr" style="--t:%ss" '%t).replace('<circle ','<circle pathLength="1" class="dr" style="--t:%ss" '%t).replace('<rect ','<rect pathLength="1" class="dr" style="--t:%ss" '%t)
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="overflow:visible">{ps}</svg>'
I=dict(
 chart='<path d="M14 84 H88"/><path d="M24 84 V58"/><path d="M42 84 V40"/><path d="M60 84 V50"/><path d="M78 84 V26"/>',
 heart='<path d="M50 84 C20 64 10 46 14 32 C18 18 36 14 50 30 C64 14 82 18 86 32 C90 46 80 64 50 84 Z"/>',
 spark='<path d="M50 10 V34 M50 66 V90 M10 50 H34 M66 50 H90 M22 22 L36 36 M64 64 L78 78 M78 22 L64 36 M36 64 L22 78"/>',
 glass='<path d="M30 14 H70 L64 46 Q58 60 50 60 Q42 60 36 46 Z"/><path d="M50 60 V84"/><path d="M36 86 H64"/>',
 eye='<path d="M8 50 Q50 14 92 50 Q50 86 8 50 Z"/><circle cx="50" cy="50" r="13"/>',
 plate='<circle cx="50" cy="52" r="30"/><circle cx="50" cy="52" r="18"/><path d="M10 20 V44 M16 20 V44 M13 44 V86 M88 20 Q80 34 84 48 V86"/>',
 shield='<path d="M50 10 L82 22 V48 Q82 74 50 90 Q18 74 18 48 V22 Z"/><path d="M36 50 L46 60 L66 38"/>',
 flag='<path d="M24 90 V12"/><path d="M24 14 Q40 6 54 14 Q68 22 82 14 V50 Q68 58 54 50 Q40 42 24 50"/>',
 bell='<path d="M26 70 V46 Q26 22 50 22 Q74 22 74 46 V70 Z"/><path d="M18 70 H82"/><path d="M42 80 Q50 90 58 80"/>',
 bookmark='<path d="M28 12 H72 V88 L50 72 L28 88 Z"/>',
 send='<path d="M12 46 L88 12 L62 88 L48 56 Z"/><path d="M48 56 L88 12"/>',
 comment='<path d="M50 14 C74 14 88 28 88 46 C88 64 72 78 50 78 C44 78 38 77 33 75 L16 84 L21 68 C15 62 12 54 12 46 C12 28 28 14 50 14 Z"/>',
)
CSS=f'''
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Jost:wght@300;400;500;600&display=swap');
*{{box-sizing:border-box}}html,body{{margin:0;background:#ccc}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Jost;color:{INK};margin-bottom:20px;
 background:radial-gradient(55% 32% at 12% 10%,#EDE3F1 0%,rgba(237,227,241,0) 70%),radial-gradient(48% 30% at 90% 32%,#F2E7D4 0%,rgba(242,231,212,0) 70%),radial-gradient(60% 34% at 22% 88%,#E3ECE4 0%,rgba(227,236,228,0) 70%),radial-gradient(40% 26% at 86% 94%,#EFE4D2 0%,rgba(239,228,210,0) 70%),#F8F4EE}}
.still .a,.still .fl3,.still .wig,.still .nudge{{animation:none!important}}
.still .prog i.cur::after{{animation:none}}
.still .dr{{animation:none;stroke-dashoffset:0}}
.still .a[style*='--r']{{transform:rotate(var(--r))}}
.s.dk{{background:radial-gradient(70% 45% at 70% 30%,#2A4A3C 0%,#1A3329 55%,#132820 100%);color:{CR}}}
.abs{{position:absolute}}
.a{{animation:var(--k) var(--d,.8s) cubic-bezier(.2,.85,.25,1) var(--t,0s) both}}
@keyframes up{{from{{opacity:0;transform:translateY(46px);filter:blur(8px)}}to{{opacity:1;transform:none;filter:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes pop{{0%{{opacity:0;transform:scale(.4) rotate(var(--r,0deg))}}60%{{opacity:1;transform:scale(1.08) rotate(var(--r,0deg))}}100%{{opacity:1;transform:scale(1) rotate(var(--r,0deg))}}}}
@keyframes left{{from{{opacity:0;transform:translateX(-80px)}}to{{opacity:1;transform:none}}}}
@keyframes right{{from{{opacity:0;transform:translateX(120px)}}to{{opacity:1;transform:none}}}}
@keyframes drop{{from{{opacity:0;transform:translateY(-220px)}}70%{{opacity:1;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
@keyframes growx{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@keyframes growy{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
@keyframes zoom{{from{{opacity:0;transform:scale(1.25);filter:blur(14px)}}to{{opacity:1;transform:none;filter:none}}}}
.dr{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.2s ease-in-out var(--t,0s) forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.fl{{animation:float 2.6s ease-in-out infinite alternate}}
.fl2{{animation:float 3.4s ease-in-out -1.2s infinite alternate}}
.fl3{{animation:drift 9s ease-in-out infinite alternate}}
@keyframes float{{from{{transform:translateY(0)}}to{{transform:translateY(-14px)}}}}
@keyframes drift{{from{{transform:translate(0,0) scale(1)}}to{{transform:translate(18px,-24px) scale(1.04)}}}}
.pulse{{animation:pulse 1.4s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.07)}}}}
.nudge{{animation:nudge 1.2s ease-in-out infinite}}
@keyframes nudge{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(14px)}}}}
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.wig{{animation:wig 2.2s ease-in-out infinite}}
@keyframes wig{{0%,100%{{transform:rotate(-4deg)}}50%{{transform:rotate(4deg)}}}}
.burst line{{stroke-dasharray:60;stroke-dashoffset:60}}
.burst{{animation:burst 2.4s cubic-bezier(.1,.7,.3,1) var(--t,0s) infinite;opacity:0;transform-box:fill-box;transform-origin:center}}
@keyframes burst{{0%{{opacity:0;transform:scale(.15)}}8%{{opacity:1}}60%{{opacity:1;transform:scale(1)}}100%{{opacity:0;transform:scale(1.15)}}}}
.top{{position:absolute;left:80px;right:80px;top:62px;display:flex;align-items:center;font:500 20px Jost;letter-spacing:.34em;color:{G};z-index:5}}
.top small{{font:400 15px Jost;letter-spacing:.24em;color:{GO};margin-left:22px}}
.top b{{margin-left:auto;font:500 18px Jost;letter-spacing:.12em;color:{GO}}}
.dk .top{{color:{CR}}}
.prog{{position:absolute;left:80px;right:80px;top:112px;display:flex;gap:8px;z-index:5}}
.prog i{{flex:1;height:4px;border-radius:2px;background:rgba(179,152,116,.25);overflow:hidden}}
.prog i.on{{background:{GO}}}
.prog i.cur::after{{content:"";display:block;height:100%;background:{GO};transform-origin:left;animation:growx 6s linear both}}
.bot{{position:absolute;left:80px;right:80px;bottom:54px;display:flex;align-items:center;font:400 17px Jost;letter-spacing:.22em;color:{MUT};z-index:5}}
.dk .bot{{color:rgba(244,238,227,.6)}}
.bot i{{margin-left:auto;font-style:normal;display:flex;align-items:center;gap:14px;color:{G};font-weight:500;letter-spacing:.2em;background:rgba(255,255,255,.7);padding:12px 22px;border-radius:999px;border:1.5px solid {GO}}}
.dk .bot i{{background:rgba(255,255,255,.08);color:{CR}}}
.k{{display:inline-block;font:600 19px Jost;letter-spacing:.3em;color:{G};text-transform:uppercase;background:{LIL};padding:10px 20px;border-radius:999px}}
.dk .k{{background:{GO2};color:#132820}}
.h{{font:500 96px/1.0 'Cormorant Garamond';color:{G};letter-spacing:-.012em}}
.h em{{font-style:italic;color:{GO}}}
.dk .h{{color:{CR}}} .dk .h em{{color:{GO2}}}
.p{{font:300 33px/1.42 Jost;color:{INK}}}
.p b{{font-weight:500;color:{G}}}
.card{{background:rgba(255,255,255,.72);border:1px solid rgba(255,255,255,.9);border-radius:30px;box-shadow:0 26px 60px rgba(30,42,36,.10)}}
.stk{{display:inline-flex;align-items:center;gap:12px;padding:14px 26px;border-radius:18px;font:600 24px Jost;letter-spacing:.04em;box-shadow:0 14px 30px rgba(30,42,36,.15)}}
.mark{{background:linear-gradient(transparent 58%,rgba(205,184,216,.75) 58%);padding:0 .06em}}
.dk .mark{{background:linear-gradient(transparent 60%,rgba(217,190,140,.45) 60%)}}
'''
def frame(i,body,dark=False,last=False):
    pr=''.join(f'<i class="{"on" if k<i-1 else ("cur" if k==i-1 else "")}"></i>' for k in range(N))
    arrow=f'<i>SCORRI <svg class="nudge" width="40" height="14" viewBox="0 0 46 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M0 7 H44 M37 1 L44 7 L37 13"/></svg></i>' if not last else ''
    return f'''<section class="s{' dk' if dark else ''}{' still' if i==1 else ''}" id="s{i}">
<div class="top">INSULA<small>MEDICAL COMMUNICATION</small><b>{i:02d} / {N:02d}</b></div><div class="prog">{pr}</div>
{body}
<div class="bot">@INSULAMEDICALAGENCY{arrow}</div></section>'''
def burst(cx,cy,r,c,t,n=14,w=2.4):
    ls=''.join(f'<line x1="{cx+r*.35*math.cos(k/n*6.283):.1f}" y1="{cy+r*.35*math.sin(k/n*6.283):.1f}" x2="{cx+r*math.cos(k/n*6.283):.1f}" y2="{cy+r*math.sin(k/n*6.283):.1f}" style="stroke-dashoffset:0"/>' for k in range(n))
    dots=''.join(f'<circle cx="{cx+r*1.12*math.cos((k+.5)/n*6.283):.1f}" cy="{cy+r*1.12*math.sin((k+.5)/n*6.283):.1f}" r="3" fill="{c}" stroke="none"/>' for k in range(0,n,2))
    return f'<g class="burst" style="--t:{t}s" stroke="{c}" stroke-width="{w}" stroke-linecap="round">{ls}{dots}</g>'
S=[]
# 1 COVER
S.append(frame(1,f'''{sym(-150,-40,980,'#3E6B57','#E8DCC4',.32,.09)}
<svg class="abs" style="left:0;top:0" width="1080" height="1350">{burst(840,330,150,GO2,-1.3)}{burst(640,200,80,LIL,-.5)}{burst(960,620,70,GO2,-1.9,12,2)}{burst(200,250,60,LIL,-1.0,10,2)}</svg>
<div class="abs a" {A('pop',.9,.7,'--r:-6deg;left:640px;top:440px')}><div class="stk wig" style="background:{LIL};color:{G}">{ic(I['bookmark'],30,G,6)} SALVALO PER IL 31</div></div>
<div class="abs a" style="--k:up;--t:.1s;left:80px;top:470px"><div class="k">SEI UN MEDICO?</div></div>
<div class="abs" style="left:76px;top:545px"><div class="h a" {A('up',.25,.9,'font-size:118px')}>Cosa pubblicare</div><div class="h a" {A('up',.4,.9,'font-size:118px')}>il <em class="mark">31 dicembre</em></div><div class="h a" {A('up',.55,.9,'font-size:118px')}>se sei medico.</div></div>
<div class="abs p a" {A('up',.9,.8,'left:80px;top:950px;width:820px;color:rgba(244,238,227,.85)')}>8 idee per chiudere l’anno sui social con stile, nel rispetto del codice deontologico.</div>
<div class="abs a" {A('up',1.2,.8,'left:80px;top:1100px;display:flex;align-items:center;gap:22px')}>
 <div style="font:500 24px Jost;letter-spacing:.3em;color:{GO2}">COUNTDOWN</div>
 <div id="clock" style="font:500 68px 'Cormorant Garamond';color:{CR};font-variant-numeric:tabular-nums;min-width:300px">23:59:50</div>
</div>''',dark=True))
# 2 POV
S.append(frame(2,f'''{sym(620,700,640,G,GO,.06,.12)}
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">POV</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>Sei un medico,</div><div class="h a" {A('up',.4)}>è il 31 dicembre</div><div class="h a" {A('up',.55)}>e <em>non sai cosa postare.</em></div></div>
<div class="abs a card" {A('right',.9,.9,'left:420px;top:680px;width:580px;padding:30px 34px')}>
 <div style="display:flex;align-items:center;gap:16px;padding-bottom:20px;border-bottom:1px solid #eee"><div style="width:60px;height:60px;border-radius:50%;background:linear-gradient(135deg,{LIL},{GO2})"></div><div><div style="font:500 24px Jost">dott.ssa_rossi</div><div style="font:300 18px Jost;color:{MUT}">Nuovo post</div></div></div>
 <div style="font:300 28px Jost;color:{MUT};padding:26px 0 8px">Scrivi una didascalia<span class="blink" style="color:{G};font-weight:500">|</span></div>
 <div style="display:flex;gap:10px;margin-top:16px"><span style="padding:8px 16px;border-radius:999px;background:#F1ECF4;font:400 18px Jost;color:{VI}">#medicina</span><span style="padding:8px 16px;border-radius:999px;background:#F1ECF4;font:400 18px Jost;color:{VI}">#buonanno</span></div>
</div>
<div class="abs a" {A('pop',1.6,.6,'--r:-4deg;left:80px;top:760px')}><div class="card fl" style="padding:26px 30px;border-radius:26px 26px 26px 6px;font:italic 500 40px/1.2 'Cormorant Garamond';color:{G};width:300px">«Auguri…<br>e poi?»</div></div>
<div class="abs a" {A('up',2.2,.8,'left:80px;top:1060px;width:920px')}><div class="p">Niente panico: nelle prossime slide trovi <b>cosa può pubblicare un medico</b> l’ultimo giorno dell’anno.</div></div>'''))
# 3 RECAP
stats=[('visite','1240','visite in ambulatorio'),('congr','6','congressi e corsi'),('vid','38','contenuti di divulgazione')]
cs=''
for k,(idn,v,l) in enumerate(stats):
    cs+=f'''<div class="a" {A('up',.9+k*.35,.8)}><div style="display:flex;align-items:baseline;gap:22px;padding:24px 0;border-bottom:1px solid rgba(244,238,227,.18)"><span class="cnt" data-to="{v}" data-t="{1.0+k*.35}" style="font:500 108px/1 'Cormorant Garamond';color:{GO2};min-width:300px;font-variant-numeric:tabular-nums">0</span><span style="font:300 32px Jost;color:{CR}">{l}</span></div></div>'''
S.append(frame(3,f'''{sym(560,-60,700,'#3E6B57','#E8DCC4',.28,.08)}
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">IDEA · IL RECAP</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>Il tuo 2026</div><div class="h a" {A('up',.4)}><em>in medicina.</em></div></div>
<div class="abs" style="left:80px;top:530px;width:920px">{cs}
 <div class="a" style="--k:up;--t:2.2s;margin-top:34px;display:flex;align-items:center;gap:20px"><span style="font:500 22px Jost;letter-spacing:.24em;color:{GO2}">LA DOMANDA DELL’ANNO</span></div>
 <div class="a" {A('pop',2.6,.7,'--r:-2deg;margin-top:16px;display:inline-block')}><div style="background:{CR};color:{G};border-radius:24px 24px 24px 6px;padding:22px 30px;font:italic 500 46px 'Cormorant Garamond'">«Dottore, è grave?»</div></div>
</div>
<div class="abs a" {A('fade',3.2,.8,'left:80px;top:1195px;font:400 21px Jost;color:rgba(244,238,227,.6)')}>Numeri di esempio. Usa solo dati aggregati, mai riferimenti a singoli pazienti.</div>''',dark=True))
# 4 GRAZIE
chips=[('il team dello studio',LIL,G,-4),('i colleghi di reparto',GO2,'#132820',3),('la segreteria','#DCE7DD',G,-2),('i pazienti, per la fiducia','#F2E7D4',G,4),('chi ti ha formato',LIL,G,-3)]
ch=''.join(f'<div class="a" {A("pop",.9+k*.22,.6,f"--r:{r}deg;display:inline-block;margin:0 14px 18px 0")}><span class="stk" style="background:{b};color:{c}">{t}</span></div>' for k,(t,b,c,r) in enumerate(chips))
S.append(frame(4,f'''
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">IDEA · IL GRAZIE</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>Un <em>grazie</em> sincero</div><div class="h a" {A('up',.4)}>vale più di</div><div class="h a" {A('up',.55)}>mille promo.</div></div>
<div class="abs fl" style="left:800px;top:250px">{ic(I['heart'],210,GO,2,.6)}</div>
<div class="abs" style="left:80px;top:650px;width:940px">{ch}</div>
<div class="abs a card" {A('up',2.2,.8,'left:80px;top:950px;width:920px;padding:30px 36px;display:flex;gap:22px;align-items:center')}>
 <div style="width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,{GO2},{LIL});flex:none"></div>
 <div><div style="font:500 22px Jost">insulamedicalagency</div><div style="font:300 28px/1.35 Jost;margin-top:4px">Tagga il collega che c’è stato <b style="font-weight:500;color:{G}">tutto l’anno</b> 👇</div></div>
 <div class="pulse" style="margin-left:auto">{ic(I['heart'],46,RED,3)}</div>
</div>'''))
# 5 DIETRO LE QUINTE + POLL
S.append(frame(5,f'''{sym(-160,640,760,G,GO,.05,.10)}
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">IDEA · STORIES</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25,.8,'font-size:80px')}>Il medico</div><div class="h a" {A('up',.4,.8,'font-size:80px')}><em>che non</em></div><div class="h a" {A('up',.55,.8,'font-size:80px')}><em>si ferma.</em></div></div>
<div class="abs p a" {A('up',.7,.8,'left:80px;top:580px;width:480px')}>Il reparto di turno, la guardia, lo studio che chiude l’anno. Raccontalo nelle Stories, con un <b>sondaggio</b>.</div>
<div class="abs a" {A('right',.5,1,'left:630px;top:230px;width:380px;height:820px')}><div class="fl2" style="width:380px;height:820px;border-radius:58px;border:2px solid {GO};background:linear-gradient(165deg,#24473C,#132820);box-shadow:0 40px 80px rgba(30,42,36,.3);padding:30px;position:relative">
 <div style="display:flex;gap:6px">{''.join('<i style="flex:1;height:4px;border-radius:2px;background:rgba(244,238,227,'+('.9' if k<1 else '.3')+')"></i>' for k in range(4))}</div>
 <div style="text-align:center;font:italic 500 54px/1.1 'Cormorant Garamond';color:{CR};margin-top:110px">Ultimo turno<br>del 2026</div>
 <div style="text-align:center;font:500 20px Jost;letter-spacing:.28em;color:{GO2};margin-top:18px">IN REPARTO · 23:59</div>
 <div class="a" style="--k:pop;--t:1.4s;margin:56px 10px 0;background:#fff;border-radius:22px;padding:22px;box-shadow:0 18px 40px rgba(0,0,0,.25)">
  <div style="font:600 24px/1.25 Jost;color:{G};text-align:center">Lavori anche tu<br>la notte di Capodanno?</div>
  <div style="margin-top:18px;position:relative;height:58px;border-radius:14px;background:#F1EEF3;overflow:hidden"><div style="position:absolute;inset:0;width:68%;background:{LIL};transform-origin:left;animation:growx 1s cubic-bezier(.2,.8,.2,1) 2.4s both"></div><span style="position:absolute;left:18px;top:14px;font:600 22px Jost;color:{G}">SÌ</span><span class="cnt" data-to="68" data-t="2.4" data-suf="%" style="position:absolute;right:18px;top:14px;font:600 22px Jost;color:{G}">0%</span></div>
  <div style="margin-top:10px;position:relative;height:58px;border-radius:14px;background:#F1EEF3;overflow:hidden"><div style="position:absolute;inset:0;width:32%;background:#E6DCC8;transform-origin:left;animation:growx 1s cubic-bezier(.2,.8,.2,1) 2.4s both"></div><span style="position:absolute;left:18px;top:14px;font:600 22px Jost;color:{G}">NO</span><span class="cnt" data-to="32" data-t="2.4" data-suf="%" style="position:absolute;right:18px;top:14px;font:600 22px Jost;color:{G}">0%</span></div>
  <div class="a" style="--k:pop;--t:1.9s;--d:.5s;position:absolute;right:120px;top:150px;width:40px;height:40px;border-radius:50%;background:rgba(30,58,47,.25);border:3px solid #fff"></div>
 </div>
</div></div>
<div class="abs a" {A('up',1.2,.8,'left:80px;top:930px;width:480px')}><div style="font:500 24px Jost;letter-spacing:.2em;color:{GO}">ALTRE IDEE</div><div class="p" style="font-size:29px;margin-top:10px">Un reel di 15 secondi · una foto del team, con il consenso di tutti</div></div>'''))
# 6 PREVENZIONE
tips=[('spark','Botti e petardi','Proteggere mani, occhi e udito, soprattutto dei bambini.'),('glass','Alcol e guida','Un promemoria semplice che può salvare una vita.'),('plate','A tavola','Consigli per chi ha diabete, ipertensione o reflusso.'),('eye','La tua specialità','Ogni medico parla di ciò che conosce meglio.')]
tc=''.join(f'<div class="a card" {A("left",.8+k*.35,.8,"display:flex;gap:28px;align-items:center;padding:26px 32px;margin-bottom:18px")}>{ic(I[a],72,GO,2.6,.9+k*.35)}<div><div style="font:500 32px Jost;color:{G}">{b}</div><div style="font:300 25px/1.35 Jost;color:{MUT};margin-top:4px">{c}</div></div></div>' for k,(a,b,c) in enumerate(tips))
S.append(frame(6,f'''{sym(700,-40,560,G,GO,.05,.10)}
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">IDEA · IL CONSIGLIO DEL MEDICO</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>Prevenzione,</div><div class="h a" {A('up',.4)}><em>la notte di Capodanno.</em></div></div>
<div class="abs" style="left:80px;top:530px;width:920px">{tc}</div>'''))
# 7 NOTES CHECKLIST
items=['Prenotare il check-up annuale','Fare lo screening rimandato','Muoversi 30 minuti al giorno','Dormire almeno 7 ore']
li=''
for k,t in enumerate(items):
    tt=1.4+k*.55
    li+=f'''<div class="a" style="--k:up;--t:{.9+k*.2}s;display:flex;align-items:center;gap:22px;padding:20px 0;border-bottom:1px solid #EEE9E2">
 <svg width="44" height="44" viewBox="0 0 44 44"><circle cx="22" cy="22" r="19" fill="none" stroke="{GO}" stroke-width="2.5"/><circle cx="22" cy="22" r="19" fill="{G}" style="animation:pop .35s ease-out {tt}s both"/><path d="M13 23 L19 29 L31 16" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="dr" style="--t:{tt+.1}s;animation-duration:.4s"/></svg>
 <span style="font:400 31px Jost;color:{INK};position:relative">{t}</span></div>'''
S.append(frame(7,f'''
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">IDEA · I PROPOSITI</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>I propositi di salute</div><div class="h a" {A('up',.4)}><em>consigliati dal medico.</em></div></div>
<div class="abs a" {A('zoom',.6,.9,'left:80px;top:540px;width:600px')}><div class="card" style="padding:32px 38px;border-radius:34px">
 <div style="display:flex;justify-content:space-between;align-items:center"><span style="font:600 22px Jost;color:#C9A13B">‹ Note</span><span style="font:400 20px Jost;color:{MUT}">31 dic</span></div>
 <div style="font:600 40px Jost;color:{INK};margin:18px 0 8px">Salute 2027 ✓</div>{li}
</div></div>
<div class="abs a" {A('pop',3.6,.6,'--r:5deg;left:700px;top:620px')}><div class="fl" style="width:300px;background:{G};color:{CR};border-radius:26px;padding:26px 26px 22px;text-align:center;box-shadow:0 24px 50px rgba(30,42,36,.25)">
 <div style="font:600 24px/1.25 Jost">Il tuo proposito di salute per il 2027?</div>
 <div style="margin-top:16px;background:rgba(255,255,255,.14);border-radius:14px;padding:16px;font:300 21px Jost;color:rgba(244,238,227,.75)">Scrivi qui<span class="blink">|</span></div>
</div></div>
<div class="abs a" {A('up',4.0,.8,'left:700px;top:920px;width:300px;font:300 25px/1.4 Jost;color:{MUT}')}>Le risposte diventano idee per i contenuti di <b style="color:{G};font-weight:500">gennaio</b>.</div>'''))
# 8 NOTIFICA ORARI
S.append(frame(8,f'''{sym(-150,-30,700,G,GO,.05,.10)}
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k">IDEA · INFO UTILI</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>Orari dello studio</div><div class="h a" {A('up',.4)}><em>e reperibilità.</em></div></div>
<div class="abs a" {A('drop',.9,.9,'left:80px;top:540px;width:920px')}><div style="background:rgba(255,255,255,.82);backdrop-filter:blur(10px);border-radius:34px;padding:26px 30px;display:flex;gap:22px;align-items:flex-start;box-shadow:0 24px 60px rgba(30,42,36,.16)">
 <div style="width:74px;height:74px;border-radius:18px;background:{G};display:flex;align-items:center;justify-content:center;flex:none">{ic(I['bell'],46,CR,5)}</div>
 <div style="flex:1"><div style="display:flex;justify-content:space-between"><span style="font:600 25px Jost;color:{INK}">Studio medico</span><span style="font:400 20px Jost;color:{MUT}">ora</span></div>
 <div style="font:400 26px/1.35 Jost;color:{INK};margin-top:6px">Orari delle feste: il 31 siamo aperti fino alle 13:00. Ci rivediamo il 2 gennaio ✨</div></div>
</div></div>
<div class="abs a card" {A('up',1.8,.8,'left:80px;top:800px;width:920px;padding:30px 44px')}>
 <div style="display:flex;justify-content:space-between;font:300 30px Jost;padding-bottom:18px;border-bottom:1px solid rgba(179,152,116,.35)"><span>31 dicembre</span><span style="color:{G};font-weight:500">fino alle 13:00</span></div>
 <div style="display:flex;justify-content:space-between;font:300 30px Jost;padding:18px 0;border-bottom:1px solid rgba(179,152,116,.35)"><span>1 gennaio</span><span style="color:{G};font-weight:500">chiuso</span></div>
 <div style="display:flex;justify-content:space-between;font:300 30px Jost;padding-top:18px"><span>Emergenze</span><span class="pulse" style="color:{RED};font-weight:600;display:inline-block">112 · 118</span></div>
</div>
<div class="abs a" {A('fade',2.6,.8,'left:80px;top:1190px;font:400 21px Jost;color:{MUT}')}>Orari di esempio: adattali al tuo studio.</div>'''))
# 9 RED FLAG
flags=['Sconti e promo di fine anno sulle prestazioni','Promesse di risultati per il 2027','Foto di pazienti senza consenso','Il post improvvisato alle 23:50']
fl=''
for k,t in enumerate(flags):
    tt=.9+k*.45
    fl+=f'''<div class="a card" {A('right',tt,.7,'display:flex;align-items:center;gap:24px;padding:24px 30px;margin-bottom:18px;position:relative')}><div class="wig" style="flex:none">{ic(I['flag'],56,RED,4)}</div><span style="font:400 30px/1.3 Jost">{t}</span><i style="position:absolute;left:110px;right:30px;top:50%;height:2px;background:{RED};transform-origin:left;animation:growx .5s ease-out {tt+1.8}s both;opacity:.6"></i></div>'''
S.append(frame(9,f'''
<div class="abs a" {A('up',.1,.8,'left:80px;top:220px')}><div class="k" style="background:#F2D9D3;color:{RED}">RED FLAG</div></div>
<div class="abs" style="left:76px;top:300px"><div class="h a" {A('up',.25)}>Cosa un medico</div><div class="h a" {A('up',.4)}><em>non dovrebbe postare.</em></div></div>
<div class="abs" style="left:80px;top:530px;width:920px">{fl}</div>
<div class="abs a" {A('pop',4.2,.6,'--r:-3deg;left:80px;top:1105px')}><div class="stk" style="background:{G};color:{CR}">{ic(I['shield'],34,GO2,5)} La medicina non va in saldo.</div></div>'''))
# 10 CTA
S.append(frame(10,f'''{sym(-150,-60,980,'#3E6B57','#E8DCC4',.32,.09)}
<svg class="abs" style="left:0;top:0" width="1080" height="1350">{burst(860,300,130,GO2,.4)}{burst(700,180,70,LIL,1.2,12,2)}</svg>
<div class="abs a" {A('up',.1,.8,'left:80px;top:330px')}><div class="k">LA TUA MOSSA</div></div>
<div class="abs" style="left:76px;top:410px"><div class="h a" {A('up',.25,.9,'font-size:104px')}>Chiudi il 2026</div><div class="h a" {A('up',.4,.9,'font-size:104px')}>da <em class="mark">medico autorevole.</em></div></div>
<div class="abs a" {A('up',.9,.8,'left:80px;top:690px;width:920px')}><div style="background:rgba(255,255,255,.08);border:1.5px solid rgba(244,238,227,.3);border-radius:999px;padding:24px 34px;display:flex;align-items:center;gap:20px">
 <div style="width:54px;height:54px;border-radius:50%;background:linear-gradient(135deg,{GO2},{LIL});flex:none"></div>
 <span id="typed" data-word="CAPODANNO" data-t="1.6" style="font:500 36px Jost;color:{CR};letter-spacing:.06em"></span><span class="blink" style="font:300 36px Jost;color:{GO2}">|</span>
 <span style="margin-left:auto;font:600 24px Jost;color:{GO2}">Pubblica</span>
</div></div>
<div class="abs a" {A('up',1.2,.8,'left:80px;top:830px;width:880px')}><div class="p" style="color:rgba(244,238,227,.85)">Commenta <b style="color:{GO2};font-weight:600">CAPODANNO</b> e ti aiutiamo a preparare il post giusto per la tua specialità.</div></div>
<div class="abs" style="left:80px;top:1000px;display:flex;gap:28px">
 {''.join(f'<div class="a" {A("pop",2.6+k*.25,.6)}><div class="{c}" style="display:flex;flex-direction:column;align-items:center;gap:10px;width:150px;padding:20px 0;border-radius:24px;background:rgba(255,255,255,.07);border:1px solid rgba(244,238,227,.2)">{ic(I[n],52,GO2,4)}<span style="font:500 17px Jost;letter-spacing:.2em;color:{CR}">{l}</span></div></div>' for k,(n,l,c) in enumerate([("bookmark","SALVA","fl"),("send","CONDIVIDI","fl2"),("comment","COMMENTA","fl")]))}
</div>
<div class="abs a" {A('fade',3.4,.8,'left:640px;top:1020px;display:flex;align-items:center;gap:20px')}>
 <div style="width:96px;height:96px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px {GO2}"><img src="../../../logo.webp" style="width:100%;height:100%;object-fit:cover"></div>
 <div style="font:italic 500 34px/1.15 'Cormorant Garamond';color:{GO2}">Buon 2027,<br>dottori.</div>
</div>''',dark=True,last=True))
JS='''
function ease(x){return 1-Math.pow(1-x,3)}
window.setT=function(t){
 document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});
 document.querySelectorAll('.cnt').forEach(e=>{const to=+e.dataset.to,t0=+e.dataset.t,d=1.4;let x=Math.max(0,Math.min(1,(t-t0)/d));const v=Math.round(to*ease(x));e.textContent=String(v).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.')+(e.dataset.suf||'')});
 const ty=document.getElementById('typed');if(ty){const w=ty.dataset.word,n=Math.max(0,Math.min(w.length,Math.floor((t-+ty.dataset.t)/0.12)));ty.textContent=w.slice(0,n)}
 const c=document.getElementById('clock');if(c){let s=Math.min(59,50+Math.floor(t*2.2));c.textContent=t<4.6?'23:59:'+s:'00:00:00';c.style.color=t<4.6?'':'#D9BE8C'}
};
'''
open('carosello.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}<script>{JS}</script></body></html>')
