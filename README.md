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
- `flyere/` – HTML-kildene og ferdige PDF-er for grunneier- og kommuneflyerne, og malen for merking av repeatere.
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

## Foreslå endringer

Alle kan foreslå endringer på mzh.no, for eksempel et regionalt nett som mangler, en død lenke eller en skrivefeil.

**Enklest:** Si fra i [Discord](https://discord.gg/yKq3z8vMJk) eller i Facebook-gruppen [Meshcore Norway](https://www.facebook.com/groups/meshcorenorway).

**Med GitHub:**

1. Trykk **Fork** øverst på siden for å lage din egen kopi av repoet.
2. Gjør endringen i filen. Enkle tekstendringer kan gjøres rett i nettleseren med blyant-ikonet.
3. Send en **pull request** tilbake hit, med en kort beskrivelse av hva du har endret og hvorfor.

Endringen går ut på mzh.no når den er godkjent og flettet inn i `main`.

Noen tips:

- Innholdet på hver side ligger i `sider/`. Det er bare det som står inne i `<main>` som brukes. Header, meny og footer legges på av `build.py`.
- Nye nett legges til som et kort i `sider/mc868/index.html`, under «Regionale nett» eller «Stamnettsprosjekter». Kopier et eksisterende kort.
- Test gjerne med `python3 build.py` og åpne filene i `out/` før du sender inn.

## Flyere og delingsbilde

Endrer du `flyere/*.html` eller `delingsbilde/og.html`, kjør `python3 lag-bilder.py` og så `python3 build.py`. Det krever Playwright (se toppen av `lag-bilder.py`).

## Verdt å vite

- Lenker til de gamle `*.pages.dev`-adressene i `sider/` skrives automatisk om til `/vardenett/`, `/vestlandsnett/` og `/` når siden bygges.
- Stilarket får et versjonsnummer i adressen ut fra innholdet, så endringer i `site.css` slår igjennom med en gang hos alle.
- Aksentfargen per side settes i `build.py`: rød for forsiden, oransje for Vardenett, turkis for Vestlandsnett.
