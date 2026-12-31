"""Maakt de kleuren van de nachtmodus (zwart en zilver) uit het gewone stijlblok in index.html.

Gebruik na elke wijziging van kleuren in het eerste <style>-blok:  python3 gereedschap/nachtmodus.py
Het script neemt elke kleur over, zet grijs om naar zwart metaal en blauw naar zilver metaal, en schrijft
het blok <style id="nacht"> opnieuw. Eigen aanpassingen voor de nacht staan onderaan, in HAND.
"""
import re,colorsys,pathlib
P=pathlib.Path(__file__).resolve().parent.parent/'index.html'
def hx(c):
    c=c[1:]
    if len(c) in(3,4):c=''.join(x*2 for x in c)
    return[int(c[i:i+2],16)/255 for i in(0,2,4)],c[6:8]
def g(l,al,warm=0):
    l=max(0,min(1,l));v=[l*.985,l*.995,min(1,l*1.02)]
    return'#'+''.join('%02x'%round(x*255) for x in v)+al
def conv(c,prop):
    (r,gg,bb),al=hx(c);h,l,sat=colorsys.rgb_to_hls(r,gg,bb);h*=360
    if not(190<=h<=240) and sat>.25 and max(r,gg,bb)-min(r,gg,bb)>.08: # rood, groen, geel
        if prop=='color' and l<.5: return'#'+''.join('%02x'%round(x*255) for x in colorsys.hls_to_rgb(h/360,.72,min(sat,.8)))+al
        if l>.85: return'#'+''.join('%02x'%round(x*255) for x in colorsys.hls_to_rgb(h/360,.16,.45))+al
        return c
    chroma=max(r,gg,bb)-min(r,gg,bb)
    if prop=='shadow':
        if l<.5: return g(0 if al else .32,al or '') if al else g(.42,'')
        if al: return g(1,'%02x'%round(int(al,16)*.14))
        return g(1,'2e') if l>.97 else g(.29,'')
    if prop=='color': # tekst en lijnen
        if chroma>.5: return g(.84,al)
        return g(.95-.5*l,al) if l<.7 else c
    if chroma>.5 and .2<l<.85: return g(.50+(l-.28)*.95,al) # blauw wordt zilver
    if l>.7: # licht metaal wordt zwart metaal
        if al: return g(1,'%02x'%round(int(al,16)*.07))
        return g(.055+(l-.78)*.72 if l>.78 else .05,'')
    if l<.35: return g(.03,al)
    return g(.35,al)
def decl(p,v):
    if 'url(' in v and 'svg' in v: # pijltje
        v=v.replace('%230050e6','%23d5d8dd')
        if 'gradient' not in v:return p+':'+v
    k='shadow' if 'shadow' in p else 'color' if p in('color','fill','stroke','--ink','--dim','--act','--blue') else 'bg'
    if p in('--bad',): return p+':#ff8a80'
    if p in('--line',) or p.startswith('border'): return p+':'+re.sub(r'#[0-9a-fA-F]{3,8}\b',lambda q:g(.25,''),v)
    return p+':'+re.sub(r'(?<!%23)#[0-9a-fA-F]{3,8}\b',lambda q:conv(q.group(0),k),v)

HAND=r'''.volg,.volg small,.volg b{color:#14161a;text-shadow:none}
.contact .los{color:#ff9d92}
:root{color-scheme:dark;--n0:#2b2e34;--n1:#565c66;--n2:#8b929d;--n3:#c3c9d1;--n4:#fff;--m0:#f1f3f6;--m1:#fff;--m2:#101114;--m3:#101114;--m4:#101114;--n9:#1b1d21;--m9:#a3aab5;--r1:#fff;--r2:#cfd4db;--r3:#8b929d;--rb1:#15161a;--rb2:#33373e;--rv:#101114;--rd:#6b727d;--rt:#f1f3f6;--zg:#33373e;--ink:#f1f3f6;--dim:#b3b9c3;--act:#dfe3e8;--card:#1b1d21;--btn:#c9ced6;--btnink:#14161a;--soft:#25282e;--field:#0d0e11}
body{background:repeating-linear-gradient(90deg,#ffffff05 0 1px,#0000 1px 4px),linear-gradient(100deg,#0c0d0f,#1a1c20 28%,#0a0b0d 52%,#181a1e 76%,#0b0c0e) fixed}
section.part,#poort,.catch,.empty,.figs>div,.cols>div,#v-start button,nav{background:linear-gradient(135deg,#2a2d33 0,#1f2126 38%,#131418 62%,#24272c 100%);box-shadow:inset 0 1px #ffffff2e,0 0 0 1px #3a3e46,0 10px 24px #0009}
button,.wx span,.strip,#v-start svg,.pillen span,.knop span{background:linear-gradient(#3a3e45,#2a2d33 52%,#1f2126 53%,#2c2f35);box-shadow:inset 0 1px #ffffff2e,0 0 0 1px #474c55;color:#f1f3f6}
button.plain,nav button,#toast button,.contact>button,#m-lijst button,.keuze button{background:none;box-shadow:none}
input,select,textarea{background-color:#0e0f12;border-color:#474c55;box-shadow:inset 0 2px 4px #0009;color:#f1f3f6}
.tools input,.tools select{background-color:#0e0f12}
button.main,.knopje,.pillen input:checked+span,.keuze button[aria-pressed=true],#w-dagen button[aria-pressed=true],nav button[aria-current=page]{background:linear-gradient(#f6f8fa,#d3d8df 48%,#aab1bb 52%,#d9dde3)!important;box-shadow:inset 0 1px #fff,inset 0 -1px #7d848f,0 0 0 1px #8b929d,0 6px 16px #0008!important;color:#14161a!important;text-shadow:0 1px #ffffff80!important}
#v-start button.main{background:linear-gradient(112deg,#a9b0ba 0,#cfd4db 30%,#fbfcfd 44%,#cdd2d9 56%,#9da4af 78%,#e3e6ea)!important}
#v-start .main svg{background:linear-gradient(#3a3e45,#1f2126 52%,#141519 53%,#2c2f35);color:#f1f3f6;box-shadow:0 0 0 1px #14161a}
#w-dagen button[aria-pressed=true] span,#w-dagen button[aria-pressed=true] b{color:#14161a!important}
.ava,#menu .ava svg{background:linear-gradient(#f3f5f7,#aab1bb);color:#14161a;box-shadow:0 0 0 2px #1b1d21,0 0 0 3px #8b929d}#menu .ava svg{background:none;box-shadow:none}
.board{background:repeating-linear-gradient(90deg,#ffffff08 0 1px,#0000 1px 3px),linear-gradient(115deg,#04102e 0,#0a2460 22%,#17408f 38%,#0b2768 50%,#071a48 64%,#143a85 82%,#051538);color:#fff;box-shadow:inset 0 -1px #ffffff40,0 10px 26px #000a}
.board .say{text-shadow:0 1px 3px #000c}.board .say small,.board .dim{color:#d5def0}
header,header h1{color:#fff;text-shadow:0 1px 3px #000a}
#m-knop{color:#fff;background:linear-gradient(#ffffff40,#ffffff1a 50%,#ffffff10 51%,#ffffff2b);box-shadow:inset 0 1px #ffffff66,0 0 0 1px #ffffff40}
.board .lucht{opacity:.38}
.board .nacht{position:absolute;inset:0;width:100%;height:100%}
.board .maan{position:absolute;left:min(63%,calc(50% + 190px));top:20px;width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 30% 34%,#c9cfdb 0 9%,#0000 10%),radial-gradient(circle at 62% 60%,#cdd3de 0 13%,#0000 14%),radial-gradient(circle at 60% 24%,#d3d8e2 0 6%,#0000 7%),radial-gradient(circle at 40% 38%,#fffdf0,#e6e9ef 70%,#c3cad8);box-shadow:0 0 18px 5px #dfe8ff66,0 0 60px 22px #9dbcff33}
.board .visser{filter:brightness(.66) saturate(.85) contrast(1.05)}
.board .gloed{position:absolute;pointer-events:none;right:max(0px,calc(50% - 560px));bottom:0;width:var(--b);height:calc(var(--b)*.6);background:radial-gradient(circle at 82% 34%,#fff3c4 0 1.6%,#ffd77acc 3%,#ffc24a4d 8%,#ffb93a1a 14%,#0000 20%);mix-blend-mode:screen}
.board .nacht,.board .maan,.board .gloed{display:block}
.leaflet-tile{filter:brightness(.72)}
.board .water{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='14' preserveAspectRatio='none'%3E%3Cpath d='M0 8c30-9 60-9 90-1s60 8 90 1 40-6 60 0v6H0Z' fill='%23cfe0ff' opacity='.6'/%3E%3Cpath d='M0 10c30-9 60-9 90-1s60 8 90 1 40-6 60 0v6H0Z' fill='%23133a86'/%3E%3C/svg%3E") 0 0/240px 14px repeat-x,linear-gradient(#0000 13px,#133a86 13px,#071c4e 45%,#1d4a9c 62%,#04102e)}
#toast{background:#f1f3f6;color:#14161a}#toast button{color:#14161a;text-decoration:underline}
#m-lijst{background:linear-gradient(135deg,#2a2d33,#1f2126 45%,#15161a 65%,#24272c);box-shadow:inset 0 1px #ffffff2e,0 0 0 1px #474c55,0 18px 44px #000c}
.tel .t1 b{color:#14161a!important;text-shadow:none!important}
:focus-visible{outline-color:#fff}.bar i,.meter i{background:linear-gradient(#fff,#cfd4db 50%,#a4abb6 51%,#dfe3e8)}
.aan input{background:linear-gradient(#15161a,#33373e);box-shadow:inset 0 0 0 1px #565c66}.aan input:checked{background:linear-gradient(#aab1bb,#f3f5f7)}.aan input:checked::after{background:linear-gradient(#3a3e45,#14161a)}
@media(min-width:760px){nav{background:linear-gradient(#0b1020b3,#0b102080)}nav button{color:#fff}.board .maan{left:24%;top:92px}}'''

PROP=re.compile(r'(background|color|box-shadow|text-shadow|border|outline|fill|stroke|--)(?!-(radius|collapse|spacing|width|linecap|linejoin|offset|dasharray))')
def delen(t):
    """declaraties splitsen op ; buiten aanhalingstekens"""
    return [x.strip() for x in re.findall(r'(?:"[^"]*"|[^;"])+',t) if x.strip()]
def regels(t):
    uit='';i=0
    while True:
        j=t.find('{',i)
        if j<0:return uit
        kop=t[i:j].strip();d=1;k=j+1
        while d:
            d+={'{':1,'}':-1}.get(t[k],0);k+=1
        body=t[j+1:k-1];i=k
        if kop.startswith('@media'):
            b=regels(body)
            if b:uit+=kop+'{'+b+'}\n'
        elif kop.startswith('@') or re.match(r'\.(board|visser|water|hengel|wolk|kring|spat|sprong|lamp|led|podium \.(blok|p\d)|plek)\b',kop):continue
        else:
            q=[]
            for x in delen(body):
                p,_,v=x.partition(':')
                if PROP.match(p) and p not in('--b','--kop'):q.append(decl(p.strip(),v.strip()))
            # witte tekst op blauw wordt zwarte tekst op zilver
            if re.search(r'background:[^;]*#(0a5cff|1565fa|0a51e2|0f5cf5|1f6dff|0050e6)',body) and re.search(r'(?<![-\w])color:#fff\b',body):q=['color:#14161a' if x.startswith('color:') else 'text-shadow:none' if x.startswith('text-shadow') else x for x in q]
            if q:uit+=kop+'{'+';'.join(q)+'}\n'
def main():
    h=P.read_text(encoding='utf8');a=h.index('<style>')+7;b=h.index('</style>',a)
    css=re.sub(r'/\*.*?\*/','',h[a:b],flags=re.S)
    blok='<style id="nacht" media="not all">/* gemaakt met gereedschap/nachtmodus.py, niet met de hand wijzigen */\n'+regels(css)+HAND.strip()+'\n</style>'
    h=re.sub(r'<style id="nacht".*?</style>',lambda m:blok,h,flags=re.S) if '<style id="nacht"' in h else h[:b+8]+'\n'+blok+h[b+8:]
    P.write_text(h,encoding='utf8')
main()
