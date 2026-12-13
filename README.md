# mzh.no

Kildekoden til [mzh.no](https://mzh.no) – MeshCore i Norge.

Nettstedet er ren statisk HTML, bygget av et lite Python-skript uten avhengigheter. Cloudflare Pages bygger og publiserer automatisk ved hver push til `main`.

## Struktur

| Mappe / fil | Innhold |
|---|---|
| `sider/` | Én mappe per side. `index.html` inneholder innholdet på siden. Andre filer i mappa, som kart, publiseres sammen med siden. |
| `build.py` | Setter sammen sidene med felles header, meny, footer og metadata, og skriver resultatet til `out/`. Tittel, beskrivelse og aksentfarge for hver side står i lista `PAGES`. |
| `site.css` | Felles stil, med lys og mørk modus. |
| `fonts/` | Inter, JetBrains Mono og Space Grotesk. |
| `trykksaker/` | Flyere og merkemal for repeatere: HTML-kilder og ferdige PDF-er. |
| `delingsbilde/` | Kilden til bildet som vises når siden deles. |
| `favicon.svg` | Ikonet. `favicon.ico`, `apple-touch-icon.png` og `icon-192.png` lages fra det. |
| `lag-bilder.py` | Lager PDF-ene, delingsbildet og ikonfilene på nytt. |

## Bygge lokalt

```sh
python3 build.py
```

Resultatet havner i `out/`. Krever bare Python 3.

## Publisering

Push til `main` publiseres til mzh.no i løpet av et par minutter. Push til en annen gren gir en forhåndsvisning på en egen adresse, uten å endre den publiserte siden.

Cloudflare Pages er satt opp med byggekommando `python3 build.py` og publiseringsmappe `out`.

## Bidra

Forslag til endringer er velkomne, for eksempel et nett som mangler, en død lenke eller en skrivefeil.

- **Uten GitHub:** si fra på [Discord](https://discord.gg/yKq3z8vMJk) eller i Facebook-gruppen [Meshcore Norway](https://www.facebook.com/groups/meshcorenorway).
- **Med GitHub:** fork repoet, gjør endringen og send en pull request. Enkle tekstendringer kan gjøres rett i nettleseren.

Nye nett legges til som et kort i `sider/nettene/index.html`. Kopier et eksisterende kort.

## Trykksaker og delingsbilde

Etter endringer i `trykksaker/*.html` eller `delingsbilde/og.html`:

```sh
pip install playwright && python -m playwright install chromium
python3 lag-bilder.py
```
