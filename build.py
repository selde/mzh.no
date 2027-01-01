"""Bygger mzh.no fra kildene i sider/ til ferdig statisk HTML i out/.

Kjør: python3 build.py
"""
import re, os, shutil, hashlib
ROOT=os.path.dirname(os.path.abspath(__file__))
S=os.path.join(ROOT,'sider')
OUT=os.path.join(ROOT,'out')
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
LOGO='<svg aria-hidden="true" width="28" height="28" viewBox="2 3 28 26"><path d="M6.5 7 L14 13 L16.5 25 L25.5 17.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g fill="currentColor"><circle cx="6.5" cy="7" r="3.1"/><circle cx="14" cy="13" r="3.1"/><circle cx="16.5" cy="25" r="3.1"/><circle cx="25.5" cy="17.5" r="3.1"/></g></svg>'
def nav(cur):
    items=[('/utstyr/','utstyr'),('/kom-i-gang/','kom-i-gang'),('/nettene/','nettene'),('https://meshno.github.io/','meshno ↗')]
    return ''.join(f'<a href="{h}"{" aria-current=\"page\"" if t==cur else ""}>{t}</a>' for h,t in items)
CSSV=hashlib.sha1(open(os.path.join(ROOT,'site.css'),'rb').read()).hexdigest()[:8]
OGV=hashlib.sha1(open(os.path.join(ROOT,'delingsbilde','og.png'),'rb').read()).hexdigest()[:8]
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
<meta property="og:image" content="https://mzh.no/og.png?v={OGV}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="mzh.no – MeshCore i Norge">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://mzh.no/og.png?v={OGV}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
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
# Sidene: kildemappe, adresse, tittel, beskrivelse, delingstittel, aksentfarge, aktiv menylenke
PAGES=[
    ('forside','/','MeshCore i Norge','Meldinger over radio, uten mobilnett, internett eller abonnement. Kom i gang, finn utstyr og se de regionale nettene i Norge.','MeshCore i Norge','red',''),
    ('nettene','/nettene/','Nettene – mzh.no','Stamnettsprosjekter og regionale MeshCore-nett i Norge, med lenker til sider og kontakter.','MeshCore-nettene i Norge','red','nettene'),
    ('skikk-og-bruk','/skikk-og-bruk/','God skikk på nettet – mzh.no','Gode vaner for MeshCore i Norge: korte meldinger, riktige kanaler og regioner, boter i bot-kanaler og hensyn til nybegynnere.','God skikk på MeshCore-nettet','red',''),
    ('utstyr','/utstyr/','Utstyr for MeshCore – mzh.no','Anbefalt utstyr for MeshCore i Norge: companion, repeater, antenner og hvor du kan kjøpe.','Utstyr for MeshCore','red','utstyr'),
    ('kom-i-gang','/kom-i-gang/','Kom i gang med MeshCore – mzh.no','En enkel guide for å komme i gang med MeshCore i Norge: utstyr, flashing, oppsett etter MeshNO, kanaler og første melding.','Kom i gang med MeshCore','red','kom-i-gang'),
    ('vardenett','/vardenett/','Vardenett – mzh.no','Vardenett er en idé til et stamnett av MeshCore-repeatere på fjelltopper fra Lyefjell i Stavanger til Vassfjellet ved Trondheim.','Vardenett','orange',''),
    ('innlandet','/innlandet/','Innlandet – mzh.no','MeshCore i Innlandet fylke: kontakt, oppsett, regioner og kanaler.','Innlandet','blue',''),
    ('vestlandsnett','/vestlandsnett/','Vestlandsnett – mzh.no','Vestlandsnett er MeshCore i Vestland fylke: oppsett, kanaler, bot-kanaler og kart.','Vestlandsnett','blue',''),
]

for src,path,title,desc,ogtitle,accent,cur in PAGES:
    d=os.path.join(S,src)
    body=open(os.path.join(d,'index.html'),encoding='utf-8').read()[:-1]
    page(path,title,desc,ogtitle,accent,body,cur=cur)
    for f in os.listdir(d):
        if f!='index.html':
            shutil.copy(os.path.join(d,f),os.path.join(OUT,path.strip('/'),f))

# Felles filer
os.makedirs(f'{OUT}/assets',exist_ok=True)
shutil.copy(os.path.join(ROOT,'site.css'),f'{OUT}/assets/site.css')
shutil.copytree(os.path.join(ROOT,'fonts'),f'{OUT}/assets/fonts')
for f in ('favicon.svg','favicon.ico','apple-touch-icon.png','icon-192.png','_redirects'):
    shutil.copy(os.path.join(ROOT,f),os.path.join(OUT,f))
shutil.copy(os.path.join(ROOT,'apple-touch-icon.png'),f'{OUT}/apple-touch-icon-precomposed.png')
shutil.copy(os.path.join(ROOT,'delingsbilde','og.png'),f'{OUT}/og.png')
for f in sorted(os.listdir(os.path.join(ROOT,'trykksaker'))):
    if f.endswith('.pdf'):
        shutil.copy(os.path.join(ROOT,'trykksaker',f),os.path.join(OUT,f))

# 404
body=open(os.path.join(S,'404','index.html'),encoding='utf-8').read()[:-1]
page('/404/','Fant ikke siden – mzh.no','Siden finnes ikke, eller har flyttet.','Fant ikke siden','red',body)
d404=open(f'{OUT}/404/index.html',encoding='utf-8').read().replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex">',1)
d404=re.sub(r'\s*<link rel="canonical"[^>]*>','',d404)
open(f'{OUT}/404.html','w',encoding='utf-8').write(d404)
shutil.rmtree(f'{OUT}/404')

# Sitemap og robots
open(f'{OUT}/sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>https://mzh.no{p[1]}</loc></url>\n' for p in PAGES)+'</urlset>\n')
open(f'{OUT}/robots.txt','w',encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: https://mzh.no/sitemap.xml\n')
print('built')
