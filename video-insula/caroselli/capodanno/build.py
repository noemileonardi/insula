L='M356 152 C348 150 336 152 324 162 C306 178 300 204 280 222 C256 246 240 262 242 292 C244 326 278 346 304 366 C322 380 330 396 318 418 C338 414 352 402 356 392 Z'
R='M374 190 C374 172 384 166 396 170 C410 176 418 196 428 222 C440 252 472 268 486 296 C500 328 488 372 458 398 C436 418 410 426 392 426 C380 426 374 418 374 406 Z'
G,GO,CR,INK,LIL,MUT='#1E3A2F','#B39874','#F4EEE3','#1E2A24','#CDB8D8','#5B6760'
N=10
def sym(x,y,h,lc,rc,lo,ro,extra=''):
    sc=h/276
    return f'<svg class="abs" style="left:{x}px;top:{y}px" width="{250*sc+20}" height="{h+20}" viewBox="236 146 260 286"><path d="{L}" fill="{lc}" fill-opacity="{lo}"/><path d="{R}" fill="{rc}" fill-opacity="{ro}"/>{extra}</svg>'
def ic(paths,size=96,c=GO,sw=2.2):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'
I=dict(
 chart='<path d="M14 84 H88"/><path d="M24 84 V58"/><path d="M42 84 V40"/><path d="M60 84 V50"/><path d="M78 84 V26"/><path d="M20 46 L40 30 L58 38 L82 16"/><path d="M72 16 H82 V26"/>',
 heart='<path d="M50 84 C20 64 10 46 14 32 C18 18 36 14 50 30 C64 14 82 18 86 32 C90 46 80 64 50 84 Z"/>',
 team='<circle cx="34" cy="34" r="11"/><circle cx="66" cy="34" r="11"/><path d="M14 80 Q34 50 54 80"/><path d="M46 80 Q66 50 86 80"/>',
 phone='<rect x="30" y="10" width="40" height="80" rx="8"/><path d="M45 82 H55"/><path d="M44 17 H56"/>',
 shield='<path d="M50 10 L82 22 V48 Q82 74 50 90 Q18 74 18 48 V22 Z"/><path d="M36 50 L46 60 L66 38"/>',
 cal='<rect x="16" y="22" width="68" height="62" rx="6"/><path d="M16 40 H84"/><path d="M33 14 V30"/><path d="M67 14 V30"/><path d="M40 62 L48 70 L62 54"/>',
 clock='<circle cx="50" cy="50" r="36"/><path d="M50 50 V26"/><path d="M50 50 L60 42"/>',
 spark='<path d="M50 10 V34 M50 66 V90 M10 50 H34 M66 50 H90 M22 22 L36 36 M64 64 L78 78 M78 22 L64 36 M36 64 L22 78"/>',
 x='<circle cx="50" cy="50" r="34"/><path d="M38 38 L62 62 M62 38 L38 62"/>',
 eye='<path d="M8 50 Q50 14 92 50 Q50 86 8 50 Z"/><circle cx="50" cy="50" r="13"/>',
 hand='<path d="M30 86 V48 Q30 42 36 42 Q42 42 42 48 V30 Q42 24 48 24 Q54 24 54 30 V44 V26 Q54 20 60 20 Q66 20 66 26 V46 V34 Q66 28 72 28 Q78 28 78 34 V62 Q78 86 56 88 Q38 88 30 76"/>',
 glass='<path d="M30 14 H70 L64 46 Q58 60 50 60 Q42 60 36 46 Z"/><path d="M50 60 V84"/><path d="M36 86 H64"/><path d="M34 30 H66"/>',
 msg='<path d="M18 22 H82 Q88 22 88 28 V62 Q88 68 82 68 H44 L28 82 V68 H18 Q12 68 12 62 V28 Q12 22 18 22 Z"/><path d="M28 38 H72 M28 52 H60"/>',
)
CSS=f'''
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@300;400;500&display=swap');
*{{box-sizing:border-box}}html,body{{margin:0;background:#ddd}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Jost;color:{INK};margin-bottom:20px;
 background:radial-gradient(55% 32% at 12% 10%,#EDE3F1 0%,rgba(237,227,241,0) 70%),radial-gradient(48% 30% at 90% 32%,#F2E7D4 0%,rgba(242,231,212,0) 70%),radial-gradient(60% 34% at 22% 88%,#E3ECE4 0%,rgba(227,236,228,0) 70%),radial-gradient(40% 26% at 86% 94%,#EFE4D2 0%,rgba(239,228,210,0) 70%),#F8F4EE}}
.s.dk{{background:radial-gradient(70% 45% at 70% 30%,#2A4A3C 0%,#1A3329 55%,#132820 100%);color:{CR}}}
.abs{{position:absolute}}
.top{{position:absolute;left:80px;right:80px;top:64px;display:flex;align-items:center;font:500 20px Jost;letter-spacing:.34em;color:{G}}}
.top small{{font:400 15px Jost;letter-spacing:.24em;color:{GO};margin-left:22px}}
.top b{{margin-left:auto;font:400 18px Jost;letter-spacing:.12em;color:{GO}}}
.dk .top{{color:{CR}}}
.bot{{position:absolute;left:80px;right:80px;bottom:58px;display:flex;align-items:center;font:400 17px Jost;letter-spacing:.22em;color:{MUT}}}
.dk .bot{{color:rgba(244,238,227,.6)}}
.bot i{{margin-left:auto;font-style:normal;display:flex;align-items:center;gap:14px;color:{GO};letter-spacing:.2em}}
.k{{font:500 20px Jost;letter-spacing:.36em;color:{GO};text-transform:uppercase}}
.h{{font:500 92px/1.02 'Cormorant Garamond';color:{G};letter-spacing:-.01em}}
.h em{{font-style:italic;color:{GO}}}
.dk .h{{color:{CR}}}
.p{{font:300 34px/1.45 Jost;color:{INK}}}
.p b{{font-weight:500;color:{G}}}
.card{{background:rgba(255,255,255,.62);border:1px solid rgba(255,255,255,.85);border-radius:28px;box-shadow:0 24px 60px rgba(30,42,36,.08);backdrop-filter:blur(8px)}}
.chip{{display:inline-block;padding:10px 22px;border-radius:999px;border:1.5px solid {GO};font:400 22px Jost;letter-spacing:.08em;color:{G};margin:0 10px 12px 0;background:rgba(255,255,255,.5)}}
.line{{height:1px;background:linear-gradient(90deg,{GO},rgba(179,152,116,0))}}
.ex{{font:italic 500 38px/1.3 'Cormorant Garamond';color:{G}}}
.tick li{{list-style:none;position:relative;padding-left:52px;margin-bottom:26px;font:300 32px/1.38 Jost}}
.tick li:before{{content:"";position:absolute;left:0;top:14px;width:24px;height:24px;border-radius:50%;border:2px solid {GO};background:radial-gradient(circle,{GO} 0 4px,transparent 5px)}}
.tick{{margin:0;padding:0}}
.no li:before{{border-color:#B9837A;background:linear-gradient(45deg,transparent 45%,#B9837A 45% 55%,transparent 55%),linear-gradient(-45deg,transparent 45%,#B9837A 45% 55%,transparent 55%)}}
'''
def frame(i,body,dark=False,last=False):
    arrow='' if last else f'<i>SCORRI <svg width="46" height="14" viewBox="0 0 46 14" fill="none" stroke="{GO}" stroke-width="1.6"><path d="M0 7 H44 M37 1 L44 7 L37 13"/></svg></i>'
    return f'''<section class="s{' dk' if dark else ''}">
<div class="top">INSULA<small>MEDICAL COMMUNICATION</small><b>{i:02d} / {N:02d}</b></div>
{body}
<div class="bot">@INSULAMEDICALAGENCY{arrow}</div></section>'''
def dots(seed):
    import random; r=random.Random(seed); out=''
    for _ in range(14):
        x,y,s=r.choice([r.randint(40,70),r.randint(1010,1040)]),r.randint(160,1250),r.choice([3,4,5,6])
        out+=f'<circle cx="{x}" cy="{y}" r="{s/2}" fill="{GO}" opacity="{r.uniform(.3,.7):.2f}"/>'
    for _ in range(4):
        x,y,s=r.randint(900,1010),r.randint(180,1200),r.randint(10,16)
        out+=f'<path d="M{x} {y-s} V{y+s} M{x-s} {y} H{x+s}" stroke="{GO}" stroke-width="1.4" opacity=".6"/>'
    return f'<svg class="abs" style="left:0;top:0" width="1080" height="1350">{out}</svg>'
S=[]
# 1 COVER
fw=''.join(f'<path d="M{540+int(170*__import__("math").cos(a/12*6.283))} {300+int(170*__import__("math").sin(a/12*6.283))} L{540+int(250*__import__("math").cos(a/12*6.283))} {300+int(250*__import__("math").sin(a/12*6.283))}"/>' for a in range(12))
S.append(frame(1,f'''{sym(-140,-60,980,'#3E6B57','#E8DCC4',.35,.10)}
<svg class="abs" style="left:0;top:0" width="1080" height="1350" fill="none" stroke="{GO}" stroke-width="2" stroke-linecap="round" opacity=".9">
 <g transform="translate(250 60)">{fw}<circle cx="540" cy="300" r="6" fill="{GO}"/></g>
 <g transform="translate(-100 80) scale(.5)" opacity=".7">{fw}</g>
</svg>{dots(1)}
<div class="abs" style="left:80px;top:470px"><div class="k" style="color:#D9BE8C">31 DICEMBRE · GUIDA PER MEDICI</div></div>
<div class="abs h" style="left:76px;top:530px;font-size:116px;color:{CR}">Cosa pubblicare<br>l’<em style="color:#D9BE8C">ultimo giorno</em><br>dell’anno.</div>
<div class="abs p" style="left:80px;top:960px;width:820px;color:rgba(244,238,227,.85)">Idee semplici, eleganti e nel rispetto del codice deontologico, per chiudere il 2026 sui social.</div>
<div class="abs" style="left:80px;top:1110px;display:flex;align-items:center;gap:26px;font:500 64px 'Cormorant Garamond';color:{CR}">2026 <svg width="120" height="20" viewBox="0 0 120 20" fill="none" stroke="#D9BE8C" stroke-width="2"><path d="M0 10 H116 M106 2 L116 10 L106 18"/></svg> <span style="font-style:italic;color:#D9BE8C">2027</span></div>
''',dark=True))
# 2 PERCHE
S.append(frame(2,f'''{sym(-120,40,760,G,GO,.06,.12)}{dots(2)}
<div class="abs" style="left:80px;top:250px"><div class="k">PERCHÉ È UN BUON MOMENTO</div></div>
<div class="abs h" style="left:76px;top:310px">L’ultimo dell’anno<br>le persone <em>si fermano</em><br>a guardarsi indietro.</div>
<div class="abs p" style="left:80px;top:690px;width:860px">È il giorno dei bilanci, dei grazie e dei buoni propositi. Un medico che si racconta con sincerità oggi viene ricordato <b>domani</b>.</div>
<div class="abs card" style="left:80px;top:930px;width:920px;padding:40px 46px;display:flex;gap:36px;align-items:center">
 {ic(I['clock'],110)}
 <div><div class="k" style="font-size:17px">IL TONO GIUSTO</div><div class="ex" style="margin-top:12px">Umano, misurato, riconoscente.<br>Niente vendita, niente promesse.</div></div>
</div>'''))
# 3 BILANCIO
stats=[('chart','Interventi o visite','in numeri aggregati'),('cal','Congressi e corsi','a cui hai partecipato'),('msg','Le domande più frequenti','ricevute dai pazienti')]
cards=''.join(f'<div class="card" style="padding:34px 30px;width:296px;height:330px">{ic(I[a],84)}<div style="font:500 30px/1.2 Jost;color:{G};margin:26px 0 10px">{b}</div><div style="font:300 24px/1.35 Jost;color:{MUT}">{c}</div></div>' for a,b,c in stats)
S.append(frame(3,f'''{sym(640,-80,620,G,GO,.05,.10)}{dots(3)}
<div class="abs" style="left:80px;top:230px"><div class="k">IDEA · IL BILANCIO</div></div>
<div class="abs h" style="left:76px;top:290px">Il tuo 2026<br><em>in un carosello.</em></div>
<div class="abs p" style="left:80px;top:540px;width:880px">Racconta l’anno con pochi dati significativi: mostrano esperienza e impegno, senza bisogno di autocelebrarsi.</div>
<div class="abs" style="left:80px;top:770px;display:flex;gap:22px">{cards}</div>
<div class="abs" style="left:80px;top:1150px;font:400 22px Jost;color:{MUT};letter-spacing:.02em">Solo dati aggregati: mai riferimenti a singoli pazienti.</div>'''))
# 4 GRAZIE
S.append(frame(4,f'''{dots(4)}
<div class="abs" style="left:80px;top:230px"><div class="k">IDEA · IL RINGRAZIAMENTO</div></div>
<div class="abs h" style="left:76px;top:290px">Un <em>grazie</em><br>vale più di<br>mille promo.</div>
<div class="abs" style="left:640px;top:250px">{ic(I['heart'],330,GO,1.6)}</div>
<div class="abs p" style="left:80px;top:640px;width:880px">Ringrazia chi ha reso possibile il tuo anno:</div>
<div class="abs" style="left:80px;top:730px;width:920px">
 <span class="chip">il team dello studio</span><span class="chip">i colleghi</span><span class="chip">la segreteria</span><span class="chip">i pazienti, per la fiducia</span><span class="chip">chi ti ha formato</span>
</div>
<div class="abs card" style="left:80px;top:950px;width:920px;padding:40px 46px">
 <div class="k" style="font-size:17px">ESEMPIO DI APERTURA</div>
 <div class="ex" style="margin-top:14px">«Quest’anno ho imparato che nessuna cura funziona da sola: dietro ogni visita c’è una squadra.»</div>
</div>'''))
# 5 DIETRO LE QUINTE
S.append(frame(5,f'''{sym(-150,600,800,G,GO,.05,.10)}{dots(5)}
<div class="abs" style="left:80px;top:230px"><div class="k">IDEA · DIETRO LE QUINTE</div></div>
<div class="abs h" style="left:76px;top:290px">Mostra chi<br><em>non si ferma.</em></div>
<div class="abs p" style="left:80px;top:530px;width:470px">Lo studio che chiude l’anno, il reparto di turno, il collega di guardia la notte di Capodanno.</div>
<ul class="tick abs" style="left:80px;top:830px;width:470px"><li>Stories dal vivo</li><li>Un reel di 15 secondi</li><li>Una foto del team, con il consenso di tutti</li></ul>
<div class="abs" style="left:610px;top:250px;width:390px;height:780px;border-radius:56px;border:2px solid {GO};background:linear-gradient(160deg,#21423A,#16302A);box-shadow:0 40px 80px rgba(30,42,36,.25);padding:30px">
 <div style="display:flex;gap:6px">{''.join('<i style="flex:1;height:4px;border-radius:2px;background:rgba(244,238,227,'+('.9' if k<2 else '.3')+')"></i>' for k in range(5))}</div>
 <div style="margin-top:110px;text-align:center">{ic(I['clock'],150,'#D9BE8C',2)}</div>
 <div style="text-align:center;font:italic 500 50px/1.15 'Cormorant Garamond';color:{CR};margin-top:30px">Ultimo turno<br>del 2026</div>
 <div style="text-align:center;font:400 20px Jost;letter-spacing:.28em;color:#D9BE8C;margin-top:26px">23:59 IN REPARTO</div>
 <div style="position:absolute;left:30px;right:30px;bottom:34px;border:1.5px solid rgba(244,238,227,.4);border-radius:999px;padding:16px 24px;font:300 20px Jost;color:rgba(244,238,227,.7)">Invia un messaggio…</div>
</div>'''))
# 6 CONSIGLI
tips=[('spark','Botti e petardi','Come proteggere mani, occhi e udito, soprattutto dei bambini.'),('glass','Alcol e guida','Un promemoria semplice che può fare la differenza.'),('heart','A tavola','Consigli pratici per chi ha diabete, ipertensione o reflusso.'),('eye','Per specialità','L’oculista sugli occhi, l’ortopedico sulle mani, il pediatra sui più piccoli.')]
rows=''.join(f'<div style="display:flex;gap:30px;align-items:flex-start;padding:28px 0;border-bottom:1px solid rgba(179,152,116,.35)">{ic(I[a],76)}<div><div style="font:500 32px Jost;color:{G}">{b}</div><div style="font:300 26px/1.4 Jost;color:{MUT};margin-top:6px">{c}</div></div></div>' for a,b,c in tips)
S.append(frame(6,f'''{sym(700,-60,560,G,GO,.05,.10)}
<div class="abs" style="left:80px;top:230px"><div class="k">IDEA · UN CONSIGLIO UTILE</div></div>
<div class="abs h" style="left:76px;top:290px">Prevenzione,<br><em>la notte di Capodanno.</em></div>
<div class="abs" style="left:80px;top:520px;width:920px">{rows}</div>'''))
# 7 PROPOSITI
S.append(frame(7,f'''{dots(7)}
<div class="abs" style="left:80px;top:230px"><div class="k">IDEA · I BUONI PROPOSITI</div></div>
<div class="abs h" style="left:76px;top:290px">Un proposito<br>di salute <em>per il 2027.</em></div>
<div class="abs p" style="left:80px;top:530px;width:880px">Invita a un gesto concreto: un controllo da programmare, uno screening da non rimandare, un’abitudine da cambiare.</div>
<div class="abs card" style="left:80px;top:770px;width:500px;padding:40px;text-align:center">
 <div style="font:400 18px Jost;letter-spacing:.26em;color:{GO}">STICKER DOMANDA</div>
 <div style="margin-top:22px;background:{G};color:{CR};border-radius:20px;padding:28px 24px;font:500 32px/1.3 Jost">Qual è il tuo proposito di salute per il 2027?</div>
 <div style="margin-top:18px;border:1.5px dashed {GO};border-radius:16px;padding:20px;font:300 24px Jost;color:{MUT}">Scrivi qui…</div>
</div>
<div class="abs" style="left:640px;top:790px;width:360px">
 <div style="font:500 30px Jost;color:{G}">Perché funziona</div>
 <div style="font:300 26px/1.45 Jost;color:{MUT};margin-top:14px">Le risposte ti danno idee per i contenuti di gennaio e aprono un dialogo con chi ti segue.</div>
</div>'''))
# 8 ORARI
S.append(frame(8,f'''{sym(-140,-40,700,G,GO,.05,.10)}{dots(8)}
<div class="abs" style="left:80px;top:230px"><div class="k">IDEA · INFORMAZIONI PRATICHE</div></div>
<div class="abs h" style="left:76px;top:290px">Orari e<br><em>reperibilità.</em></div>
<div class="abs p" style="left:80px;top:520px;width:880px">Il contenuto più semplice è spesso il più utile: comunica quando lo studio è chiuso e a chi rivolgersi.</div>
<div class="abs card" style="left:80px;top:740px;width:920px;padding:44px 50px">
 <div style="display:flex;justify-content:space-between;font:300 30px Jost;padding-bottom:22px;border-bottom:1px solid rgba(179,152,116,.35)"><span>31 dicembre</span><span style="color:{G};font-weight:500">aperto fino alle 13:00</span></div>
 <div style="display:flex;justify-content:space-between;font:300 30px Jost;padding:22px 0;border-bottom:1px solid rgba(179,152,116,.35)"><span>1 gennaio</span><span style="color:{G};font-weight:500">chiuso</span></div>
 <div style="display:flex;justify-content:space-between;font:300 30px Jost;padding-top:22px"><span>2 gennaio</span><span style="color:{G};font-weight:500">riapertura</span></div>
 <div style="display:flex;gap:18px;align-items:center;margin-top:34px;padding:22px 26px;border-radius:18px;background:rgba(30,58,47,.07)">{ic(I['shield'],56)}<span style="font:400 25px Jost;color:{G}">Per le emergenze: <b style="font-weight:500">112</b> o <b style="font-weight:500">118</b></span></div>
</div>
<div class="abs" style="left:80px;top:1215px;font:400 21px Jost;color:{MUT}">Orari di esempio: adattali al tuo studio.</div>'''))
# 9 EVITARE
S.append(frame(9,f'''{dots(9)}
<div class="abs" style="left:80px;top:230px"><div class="k">ATTENZIONE</div></div>
<div class="abs h" style="left:76px;top:290px">Cosa è meglio<br><em>evitare.</em></div>
<div class="abs" style="left:700px;top:240px">{ic(I['x'],250,'#B9837A',1.6)}</div>
<ul class="tick no abs" style="left:80px;top:560px;width:900px">
 <li><b style="font-weight:500">Sconti e promozioni di fine anno</b> sulle prestazioni sanitarie.</li>
 <li><b style="font-weight:500">Promesse di risultati</b> o frasi come «nel 2027 tornerai come nuovo».</li>
 <li><b style="font-weight:500">Foto o storie di pazienti</b> senza un consenso esplicito.</li>
 <li><b style="font-weight:500">Contenuti improvvisati</b> pubblicati alle 23:50, solo per esserci.</li>
</ul>
<div class="abs card" style="left:80px;top:1080px;width:920px;padding:30px 40px;display:flex;gap:26px;align-items:center">{ic(I['shield'],64)}<div class="ex" style="font-size:34px">L’autorevolezza non va in vacanza, nemmeno a Capodanno.</div></div>'''))
# 10 CTA
S.append(frame(10,f'''{sym(-150,-70,980,'#3E6B57','#E8DCC4',.35,.10)}{dots(10)}
<div class="abs" style="left:80px;top:420px"><div class="k" style="color:#D9BE8C">IL NOSTRO AUGURIO</div></div>
<div class="abs h" style="left:76px;top:480px;font-size:104px;color:{CR}">Chiudi l’anno<br>con la tua voce,<br><em style="color:#D9BE8C">non con il rumore.</em></div>
<div class="abs p" style="left:80px;top:880px;width:860px;color:rgba(244,238,227,.85)">Salva questo carosello per il 31 dicembre e scrivici <b style="color:#D9BE8C;font-weight:500">«CAPODANNO»</b> in direct: ti aiutiamo a preparare il contenuto giusto.</div>
<div class="abs" style="left:80px;top:1090px;display:flex;align-items:center;gap:28px">
 <div style="width:110px;height:110px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px #D9BE8C"><img src="../../../logo.webp" style="width:100%;height:100%;object-fit:cover"></div>
 <div><div style="font:500 26px Jost;letter-spacing:.28em;color:{CR}">INSULA MEDICAL AGENCY</div><div style="font:italic 500 32px 'Cormorant Garamond';color:#D9BE8C;margin-top:6px">Buon 2027, dottori.</div></div>
</div>''',dark=True,last=True))
open('carosello_capodanno.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
