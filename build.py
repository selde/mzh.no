import re, os, shutil, html
ROOT=os.path.dirname(os.path.abspath(__file__))
S=os.path.join(ROOT,'sider')
OUT=os.path.join(ROOT,'out')
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
def main_inner(p):
    s=open(p,encoding='utf-8').read()
    m=s[s.index('<main>')+6:s.index('</main>')]
    m=re.sub(r'\s*<footer>.*?</footer>','',m,flags=re.S)
    return m
LOGO='<svg aria-hidden="true" width="28" height="28" viewBox="2 3 28 26"><path d="M6.5 7 L14 13 L16.5 25 L25.5 17.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g fill="currentColor"><circle cx="6.5" cy="7" r="3.1"/><circle cx="14" cy="13" r="3.1"/><circle cx="16.5" cy="25" r="3.1"/><circle cx="25.5" cy="17.5" r="3.1"/></g></svg>'
def nav(cur):
    items=[('/utstyr/','utstyr'),('/kom-i-gang/','kom-i-gang'),('/nettene/','nettene'),('https://meshno.github.io/','meshno ↗')]
    return ''.join(f'<a href="{h}"{" aria-current=\"page\"" if t==cur else ""}>{t}</a>' for h,t in items)
import hashlib
CSSV=hashlib.sha1(open(os.path.join(ROOT,'site.css'),'rb').read()).hexdigest()[:8]
def page(path,title,desc,ogtitle,accent,body,cur='',footer_extra=''):
    url='https://mzh.no'+path
    doc=f'''<!DOCTYPE html>
<html lang="nb" data-accent="{accent}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="nb_NO">
<meta property="og:site_name" content="mzh.no">
<meta property="og:image" content="https://mzh.no/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="mzh.no – MeshCore i Norge">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="color-scheme" content="light dark">
<script>try{{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="preload" href="/assets/fonts/i400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
</head>
<body>
<header class="site-header"><div class="in">
  <a class="logo" href="/">{LOGO}<span>mzh<b>.</b>no</span></a>
  <nav class="site-nav" aria-label="Hovedmeny">{nav(cur)}</nav><div class="theme" role="group" aria-label="Fargetema"><button type="button" data-t="auto">auto</button><button type="button" data-t="light">lys</button><button type="button" data-t="dark">mørk</button></div>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="in">mzh.no · MeshCore i Norge · LB4OK</div></footer>
<script>(function(){{var r=document.documentElement,bs=document.querySelectorAll('.theme button');function cur(){{return r.dataset.theme||'auto'}}function sync(){{bs.forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.t===cur()?'true':'false')}})}}bs.forEach(function(b){{b.addEventListener('click',function(){{var t=b.dataset.t;if(t==='auto'){{delete r.dataset.theme}}else{{r.dataset.theme=t}}try{{if(t==='auto'){{localStorage.removeItem('theme')}}else{{localStorage.setItem('theme',t)}}}}catch(e){{}}sync()}})}});sync()}})();</script>
</body>
</html>
'''
    d=os.path.join(OUT,path.strip('/'))
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(doc)
def fix(m):
    for a,b in [('https://vardenett.pages.dev/','/vardenett/'),('https://vestlandsnett.pages.dev/','/vestlandsnett/'),('https://mc868.pages.dev/','/'),('href="../#regionale-nett"','href="/nettene/#regionale-nett"'),('href="../"','href="/"'),('href="kom-i-gang/"','href="/kom-i-gang/"')]:
        m=m.replace(a,b)
    return m

# FRONT
m=fix(main_inner(f'{S}/mc868/index.html'))
hero_bg='''<svg class="bg" aria-hidden="true" viewBox="0 0 520 380"><g stroke="currentColor" stroke-width="1"><line x1="60" y1="40" x2="200" y2="150"/><line x1="200" y1="150" x2="380" y2="80"/><line x1="200" y1="150" x2="260" y2="320"/><line x1="380" y1="80" x2="500" y2="220"/><line x1="260" y1="320" x2="500" y2="220"/><line x1="260" y1="320" x2="120" y2="360"/></g><g stroke="var(--accent)" stroke-width="1.6"><line x1="60" y1="40" x2="200" y2="150"/><line x1="200" y1="150" x2="260" y2="320"/><line x1="260" y1="320" x2="500" y2="220"/></g><g fill="var(--bg)" stroke="var(--accent)" stroke-width="2"><circle cx="60" cy="40" r="6"/><circle cx="200" cy="150" r="6"/><circle cx="260" cy="320" r="6"/><circle cx="500" cy="220" r="6"/></g><g fill="currentColor"><circle cx="380" cy="80" r="5"/><circle cx="120" cy="360" r="5"/></g><circle cx="260" cy="320" r="28" fill="none" stroke="var(--accent)" stroke-opacity=".35"/><circle cx="260" cy="320" r="52" fill="none" stroke="var(--accent)" stroke-opacity=".18"/></svg>'''
hero=f'''<section class="hero">
  {hero_bg}
  <div class="kicker">EU/UK&nbsp;Narrow · 869,618&nbsp;MHz</div>
  <h1>MeshCore i Norge</h1>
  <p class="lead">Et nett av repeatere på fjelltopper, tak og hytter, bygget av frivillige over hele landet.</p>
  <div class="actions"><a class="btn" href="/kom-i-gang/">Kom i gang</a><a class="btn ghost" href="/utstyr/">Se utstyr</a></div>
</section>'''
src=m
cards_kontakt=re.search(r'<h2>Kontakter</h2>.*?(<div class="cards">.*?</div>)\s*\n\s*<h2>',src,re.S).group(1)
front_body=hero+'''

  <h2>Hvorfor MeshCore?</h2>
  <p>MeshCore sender tekstmeldinger over radio fra node til node, uten mobilnett, internett eller abonnement. Når strømmen eller mobilnettet faller ut, kan meldingene fortsatt komme fram, og repeatere på solcelle og batteri står uavhengig av strømnettet. Direktemeldinger er krypterte, og du kan lage private kanaler med egen nøkkel for samtaler som ikke er for alle.</p>
  <div class="roles">
    <div class="role"><b>Radioreléene bærer nettet</b><span>Faste radioreléer, kalt repeatere, står på høye punkter og sender meldingene videre, ikke mobilen i lomma di. Plasseringen av dem bestemmer hvor langt nettet når.</span></div>
    <div class="role"><b>Felles norsk oppsett</b><span><a href="https://meshno.github.io/">MeshNO</a> gir alle noder de samme innstillingene, regionene og kanalene, så nettene rundt i landet kan kobles sammen.</span></div>
    <div class="role"><b>Bygget av frivillige</b><span>Nettet finnes fordi folk setter ut noder. MeshCore blir aldri bedre enn communityet som bygger det.</span></div>
  </div>

  <h2>Bli med</h2>
  <div class="cards">
    <a class="card" href="/nettene/"><b>Finn nettet ditt</b><span>Kart over hele landet, og regionale nett og stamnett med egne sider, kanaler og lokale kontakter.</span></a>
    <a class="card" href="/kom-i-gang/"><b>Bruk nettet</b><span>Skaff en liten radio for 868 MHz, flash MeshCore og sett den opp med MeshNO. Så kan du sende din første melding.</span></a>
    <a class="card" href="/kom-i-gang/#neste-steg"><b>Bygg nettet</b><span>Har du tilgang til en topp, en hytte eller et tak med god utsikt? En repeater der er det beste bidraget du kan gi.</span></a>
  </div>

  <h2 id="kontakt">Kontakt</h2>
  <p>Her møtes MeshCore-miljøet i Norge for spørsmål, hjelp og samarbeid.</p>
  '''+cards_kontakt+'''
'''
page('/','MeshCore i Norge','MeshCore i Norge: et nett av repeatere bygget av frivillige. Kom i gang, finn utstyr og se nettene rundt i landet.','MeshCore i Norge','red',front_body)

# NETTENE
st=src.index('<h2>Stamnettsprosjekter</h2>')
nb=src[st:]
nb=re.sub(r'\s*<!--.*?-->','',nb)
nb=nb.replace('<h2>Stamnettsprosjekter</h2>','<h2 id="stamnett">Stamnettsprosjekter</h2>')
nb=nb.replace('<p style="margin-top:20px">','<p class="note">')
_st,_rest=nb.split('<h2 id="regionale-nett">',1)
_reg,_note=_rest.split('<p class="note">',1)
nb='<h2 id="regionale-nett">'+_reg.rstrip()+'\n\n  '+_st.strip()+'\n\n  <p class="note">'+_note
nettene='''  <div class="kicker">MeshCore · Nettene</div>
  <h1>Nettene</h1>
  <p class="lead">Rundt i landet bygges det både regionale nett med egne sider, kart og kanaler, og stamnett som binder regionene sammen.</p>

  <h2 id="kart">Kart og oversikt</h2>
  <p>Tre kart viser nettet fra hver sin side: hva som skjer akkurat nå, hvor nettet faktisk når, og hvor nodene står.</p>
  <div class="cards">
    <a class="card" href="https://corescope.eth0.no/"><b>CoreScope</b><span>Nettet live: pakker, noder, kanaler og statistikk i sanntid.</span></a>
    <a class="card" href="https://meshmapper.net/"><b>MeshMapper</b><span>Dekningskart fra wardriving. Viser hvor nettet faktisk når, målt fra bil og til fots.</span></a>
    <a class="card" href="https://map.meshcore.io/"><b>MeshCore Map</b><span>Det offisielle kartet over noder som deler posisjon, med verktøy for å beregne dekning og terrengprofil.</span></a>
  </div>

  '''+nb.strip()
page('/nettene/','Nettene – mzh.no','Stamnettsprosjekter og regionale MeshCore-nett i Norge, med lenker til sider og kontakter.','MeshCore-nettene i Norge','red',nettene,cur='nettene')

# UTSTYR
m=main_inner(f'{S}/mc868/utstyr/index.html')
page('/utstyr/','Utstyr for MeshCore – mzh.no','Anbefalt utstyr for MeshCore i Norge: companion, repeater, antenner og hvor du kan kjøpe.','Utstyr for MeshCore','red',m.strip(),cur='utstyr')

# KOM I GANG
m=fix(main_inner(f'{S}/mc868/kom-i-gang/index.html'))
m=re.sub(r'\s*<a class="back"[^>]*>.*?</a>','',m)
m=m.replace(' style="margin-top:20px"','').replace('<p style="margin-top:16px">','<p>')
m=m.replace('<div class="kicker">MeshCore · Kom i gang</div>','<div class="kicker">MeshCore · Kom i gang</div>')
page('/kom-i-gang/','Kom i gang med MeshCore – mzh.no','En enkel guide for å komme i gang med MeshCore i Norge: utstyr, flashing, oppsett etter MeshNO, kanaler og første melding.','Kom i gang med MeshCore','red',m.strip(),cur='kom-i-gang')

# VARDENETT
m=fix(main_inner(f'{S}/vardenett/index.html'))
page('/vardenett/','Vardenett – mzh.no','Vardenett er en idé til et stamnett av MeshCore-repeatere på fjelltopper fra Lyefjell i Stavanger til Vassfjellet ved Trondheim.','Vardenett','orange',m.strip())
shutil.copy(f'{S}/vardenett/vardenett_map.svg',f'{OUT}/vardenett/')

# VESTLANDSNETT
m=fix(main_inner(f'{S}/vestlandsnett/index.html'))
page('/vestlandsnett/','Vestlandsnett – mzh.no','Vestlandsnett er MeshCore i Vestland fylke: oppsett, kanaler, bot-kanaler og kart.','Vestlandsnett','teal',m.strip())
shutil.copy(f'{S}/vestlandsnett/vestland_fingre.svg',f'{OUT}/vestlandsnett/')

os.makedirs(f'{OUT}/assets',exist_ok=True)
shutil.copy(os.path.join(ROOT,'site.css'),f'{OUT}/assets/site.css')
shutil.copytree(os.path.join(ROOT,'fonts'),f'{OUT}/assets/fonts')
shutil.copy(os.path.join(ROOT,'favicon.svg'),f'{OUT}/favicon.svg')
shutil.copy(os.path.join(ROOT,'delingsbilde','og.png'),f'{OUT}/og.png')
shutil.copy(os.path.join(ROOT,'flyere','grunneier-flyer.pdf'),f'{OUT}/grunneier-flyer.pdf')
shutil.copy(os.path.join(ROOT,'flyere','kommune-flyer.pdf'),f'{OUT}/kommune-flyer.pdf')
shutil.copy(os.path.join(ROOT,'flyere','repeater-merking.pdf'),f'{OUT}/repeater-merking.pdf')
page('/404/','Fant ikke siden – mzh.no','Siden finnes ikke, eller har flyttet.','Fant ikke siden','red','''  <div class="kicker">404</div>
  <h1>Fant ikke siden</h1>
  <p class="lead">Siden finnes ikke, eller har flyttet.</p>
  <div class="actions"><a class="btn" href="/">Til forsiden</a><a class="btn ghost" href="/nettene/">Se nettene</a></div>''')
d404=open(f'{OUT}/404/index.html',encoding='utf-8').read().replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex">',1)
d404=re.sub(r'\s*<link rel="canonical"[^>]*>','',d404)
open(f'{OUT}/404.html','w',encoding='utf-8').write(d404)
shutil.rmtree(f'{OUT}/404')
pages=['/','/kom-i-gang/','/utstyr/','/nettene/','/vardenett/','/vestlandsnett/']
open(f'{OUT}/sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>https://mzh.no{u}</loc></url>\n' for u in pages)+'</urlset>\n')
open(f'{OUT}/robots.txt','w',encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: https://mzh.no/sitemap.xml\n')
print('built')
