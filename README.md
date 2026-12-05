# mzh.no – kilde

Kildene til mzh.no. Siden bygges til ren statisk HTML av `build.py`, og Cloudflare Pages bygger og publiserer automatisk hver gang noe pushes til `main`.

## Mapper

- `sider/` – innholdet på hver side. Bare det som står inne i `<main>` blir brukt.
  - `mc868/index.html` – forsiden. Kontakt-kortene og nettene hentes herfra. Selve forsiden (hero, «Hvorfor MeshCore?», «Bli med») står i `build.py`.
  - `mc868/kom-i-gang/`, `mc868/utstyr/` – undersidene.
  - `vardenett/`, `vestlandsnett/` – nettsidene, med kart.
- `build.py` – setter sammen alt med felles header, meny, footer, temaknapp og metadata, og skriver resultatet til `out/`.
- `site.css` – felles stil for alle sider, med lys og mørk modus.
- `fonts/` – fontene (Inter, JetBrains Mono, Space Grotesk), som ligger på mzh.no i stedet for hos Google.
- `favicon.svg` – ikonet.
- `delingsbilde/` – `og.html` er kilden til delingsbildet `og.png`.
- `flyere/` – HTML-kildene og ferdige PDF-er for grunneier- og kommuneflyerne.
- `redirect/` – de tre små sidene som sender gamle pages.dev-adresser videre til mzh.no.
- `lag-bilder.py` – lager delingsbildet og flyer-PDF-ene på nytt.

## Oppdatere siden

1. Rediger filene i `sider/` (eller `build.py` for forsiden).
2. Test lokalt ved å kjøre `python3 build.py`. Resultatet havner i `out/`, som ikke ligger i Git.
3. Commit og push til `main`. Cloudflare Pages bygger og publiserer siden i løpet av et par minutter.

Vil du se endringer før de går ut, push til en egen gren. Cloudflare lager da en forhåndsvisning på en egen adresse, og endringen går ut på mzh.no først når grenen flettes inn i `main`.

`build.py` trenger bare Python 3, ingen pakker.

## Cloudflare Pages

- Byggekommando: `python3 build.py`
- Mappe som publiseres: `out`
- Produksjonsgren: `main`

## Flyere og delingsbilde

Endrer du `flyere/*.html` eller `delingsbilde/og.html`, kjør `python3 lag-bilder.py` og så `python3 build.py`. Det krever Playwright (se toppen av `lag-bilder.py`).

## Verdt å vite

- Lenker til de gamle `*.pages.dev`-adressene i `sider/` skrives automatisk om til `/vardenett/`, `/vestlandsnett/` og `/` når siden bygges.
- Stilarket får et versjonsnummer i adressen ut fra innholdet, så endringer i `site.css` slår igjennom med en gang hos alle.
- Aksentfargen per side settes i `build.py`: rød for forsiden, oransje for Vardenett, turkis for Vestlandsnett.
