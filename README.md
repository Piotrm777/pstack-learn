# pstack — przewodnik PL/EN · bilingual guide

## Polski

Nieoficjalny, niezależnie napisany dwujęzyczny przewodnik (PL/EN) po wtyczce **pstack 0.15.51**. Serwis ma 115 stron po polsku i 115 po angielsku: wprowadzenie, strukturę i architekturę, punkty wejścia, agentów, oficjalny przewodnik, automatyzację Benny, podsumowanie, 22 playbooki, 24 zasady i 35 skilli narzędziowych.

Każda polska strona źródłowa zawiera omówienie, pełne polskie tłumaczenie wykonane bezpośrednio z angielskiego oryginału oraz zwijany blok z oryginalnym tekstem angielskim. Wersja angielska zawiera omówienie i oryginalny tekst.

Oryginalny pstack jest autorstwa Lauren Tan i jest udostępniony na licencji MIT. Jej treść zachowano w pliku [`LICENSE-pstack`](LICENSE-pstack). Ten serwis nie jest oficjalną dokumentacją pstack.

**Wersja online:** https://piotrm777.github.io/pstack-learn/

### Uruchamianie lokalne

```bash
npm ci --ignore-scripts
npm run build
npm run preview
```

Podgląd deweloperski: `npm run dev`. Serwery działają tylko na `127.0.0.1` — nie udostępniaj ich w sieci.

Gotowa strona trafia do `docs/.vitepress/dist`. Domyślnie budowana jest dla ścieżki `/pstack-learn/` (GitHub Pages). Dla katalogu głównego, np. Cloudflare Pages lub własnej domeny, ustaw `SITE_BASE=/`:

```bash
SITE_BASE=/ npm run build
```

### Zawartość repozytorium

- `docs/` — wersja polska; `docs/en/` — wersja angielska.
- `docs/sources/` — niezmienione pliki źródłowe pstack 0.15.51 (licencja MIT).
- `content/` — polskie tłumaczenia i omówienia, z których generowane są strony.
- `GLOSSARY.md` — terminologia i zasady tłumaczenia.
- `SITE_MAP.json` — lista stron wraz ze wskazaniem plików źródłowych.
- `.github/workflows/deploy.yml` — automatyczna publikacja na GitHub Pages po każdym pushu do `main`.

## English

An unofficial, independently written bilingual guide (Polish and English) to the **pstack 0.15.51** plugin. The site has 115 pages in Polish and 115 in English: introduction, structure and architecture, entry points, agents, the official guide, Benny automation, takeaways, 22 playbooks, 24 principles and 35 tool skills.

Each Polish source page contains an overview, a full Polish translation made directly from the English original, and a collapsible block with the original English text. The English version contains an overview and the original text.

The original pstack was written by Lauren Tan and is released under the MIT license, kept in [`LICENSE-pstack`](LICENSE-pstack). This site is not the official pstack documentation.

**Live site:** https://piotrm777.github.io/pstack-learn/

### Local development

```bash
npm ci --ignore-scripts
npm run build
npm run preview
```

Dev server: `npm run dev`. Both servers listen on `127.0.0.1` only — do not expose them to a network.

The built site is written to `docs/.vitepress/dist`. By default it is built for the `/pstack-learn/` path (GitHub Pages). For a site root, such as Cloudflare Pages or a custom domain, set `SITE_BASE=/`:

```bash
SITE_BASE=/ npm run build
```

### Repository layout

- `docs/` — Polish version; `docs/en/` — English version.
- `docs/sources/` — unchanged pstack 0.15.51 source files (MIT license).
- `content/` — Polish translations and overviews used to generate the pages.
- `GLOSSARY.md` — terminology and translation rules.
- `SITE_MAP.json` — list of pages with their source files.
- `.github/workflows/deploy.yml` — automatic deployment to GitHub Pages on every push to `main`.
