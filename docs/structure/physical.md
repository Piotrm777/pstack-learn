---
title: "Struktura plików"
description: "Struktura plików"
---

# Struktura plików

<GuideBox>

**Po co jest.** Pokazuje, gdzie w pstack 0.15.51 znajdują się poszczególne rodzaje instrukcji i plików pomocniczych.

**Kiedy użyć.** Gdy chcesz znaleźć źródło konkretnej reguły, zmienić własną kopię pstack lub sprawdzić, które pliki są rejestrowane jako skille.

**Co daje w praktyce.** Odróżniasz skille wywoływane poleceniem z ukośnikiem od playbooków, dokumentacji i plików Benny, które agent czyta bezpośrednio ze ścieżki.

</GuideBox>

## Mapa katalogów

```text
pstack/
├── plugin.json
├── .cursor-plugin/
│   └── plugin.json
├── README.md
├── LICENSE
├── .gitignore
├── agents/
│   ├── poteto-agent.md
│   └── comment-sicko.md
├── assets/
│   └── logo.png
├── automations/
│   └── benny/
│       ├── README.md
│       ├── FOR_AGENTS.md
│       ├── skills/
│       │   ├── setup-benny/SKILL.md
│       │   ├── triage-issue-reports/
│       │   │   ├── SKILL.md
│       │   │   └── references/routing.example.md
│       │   └── reproduce-and-fix-issues/
│       │       ├── SKILL.md
│       │       └── references/
│       │           ├── control-adapter.md
│       │           ├── feature-map.example.md
│       │           └── verify-existing-fix.md
│       └── templates/
│           ├── configuration.example.yaml
│           ├── triage-automation-prompt.md
│           └── reproduce-automation-prompt.md
├── docs/
│   ├── guide/
│   │   ├── README.md
│   │   ├── 01-setup.md ... 10-recipes-and-pitfalls.md
│   │   └── images/                 (6 × .jpg)
│   └── harness/
│       └── claude-code.md
└── skills/
    ├── poteto-mode/
    │   ├── SKILL.md
    │   ├── worker.md
    │   ├── playbooks/              (22 × .md)
    │   ├── references/
    │   │   └── bugbot-triage.md
    │   └── scripts/
    │       ├── bootstrap.ts
    │       ├── package.json
    │       ├── bun.lock
    │       ├── watch-pr/
    │       └── worktree-audit.sh
    ├── principle-*/                (24)
    │   └── SKILL.md
    └── <tool skill>/               (35)
        ├── SKILL.md
        ├── references/             (selected skills)
        └── scripts/                (selected skills)
```

Lokalna kopia instalacyjna zawiera też pusty plik `.cache-complete`, który oznacza zakończenie zapisu w pamięci podręcznej i nie należy do dokumentacji wtyczki.

## Pliki główne

| Ścieżka | Zawartość |
|---|---|
| `plugin.json` | Manifest wtyczki: nazwa `pstack`, wersja `0.15.51`, autor Lauren Tan, licencja MIT. |
| `.cursor-plugin/plugin.json` | Manifest dla Cursora. Wskazuje `./skills/` jako katalog skilli i `./agents/` jako katalog agentów. `poteto-agent` porównuje pole `version` z tego pliku, gdy znajdzie kilka kopii pstack. |
| `README.md` | [Opis wtyczki](/entry/readme): instalacja, użycie i katalogi playbooków, skilli oraz zasad. |
| `LICENSE` | Licencja MIT. |
| `.gitignore` | Wyklucza z Git katalog `node_modules/`, pliki `.DS_Store` i logi. |
| `assets/logo.png` | Logo wtyczki. |

## Agenci

| Plik | Zawartość |
|---|---|
| `agents/poteto-agent.md` | [Subagent wykonujący delegowaną pracę](/agents/poteto-agent). Przed rozpoczęciem czyta cały `poteto-mode`. |
| `agents/comment-sicko.md` | [Subagent przeglądający komentarze](/agents/comment-sicko). |

## Skille

Katalog `skills/` zawiera 60 katalogów, każdy z plikiem `SKILL.md`:

- **`poteto-mode`**: [główny punkt wejścia](/entry/poteto-mode).
- **24 katalogi `principle-*`**: po jednej zasadzie w każdym, na przykład [`principle-fix-root-causes`](/principles/fix-root-causes).
- **35 pozostałych katalogów**: skille narzędziowe, na przykład `how`, `architect`, `swarm` i `tdd`.

Wewnątrz `skills/poteto-mode/`:

| Ścieżka | Zawartość |
|---|---|
| `SKILL.md` | Reguły bezwzględne, indeks zasad, zasady samodzielności, wybór modeli i lista playbooków. |
| `worker.md` | [Wspólne reguły](/agents/worker) przekazywane każdemu uruchamianemu agentowi. |
| `playbooks/` | 22 playbooki, od `investigation.md` po `opening-a-pr.md`. Nie są osobnymi skillami; `poteto-mode` otwiera je według ścieżki. |
| `references/bugbot-triage.md` | [Obsługa komentarzy Bugbota](/entry/bugbot-triage). |
| `scripts/bootstrap.ts`, `package.json`, `bun.lock` | Skrypt przygotowujący i zależności skryptów. |
| `scripts/watch-pr/` | Narzędzie w TypeScript do obserwowania PR, z obsługą GitHuba, regułami i testami. |
| `scripts/worktree-audit.sh` | Skrypt sprawdzający worktree. |

Pozostałe skille mają dodatkowe pliki tylko w kilku przypadkach:

| Katalog | Zawartość |
|---|---|
| `skills/create-verification-skill/references/feature-map-example/` | Przykładowa mapa funkcji: 3 pliki. |
| `skills/poteto-help/references/` | `prompting.md` i `recipes.md`. |
| `skills/show-me-your-work/references/` i `scripts/` | Szablon dziennika decyzji `decision-log-template.tsv` i skrypt `log.sh`. |
| `skills/statechart/references/` i `scripts/` | `render.md` oraz narzędzie generujące diagramy stanów, z obsługą TLA+ i Lean, w tym 496 plików w katalogu skryptów razem z testami. |
| `skills/typescript-best-practices/references/` | `patterns.md`. |

## Dokumentacja

- `docs/guide/README.md`: [spis treści oficjalnego przewodnika](/guide/).
- `docs/guide/01-setup.md` do `docs/guide/10-recipes-and-pitfalls.md`: dziesięć rozdziałów przewodnika.
- `docs/guide/images/`: sześć ilustracji do rozdziałów 2, 3, 4, 6, 7 i 10.
- `docs/harness/claude-code.md`: [odpowiedniki narzędzi i ścieżek w Claude Code](/entry/claude-code).

## Automatyzacje

`automations/benny/` zawiera 12 plików. [Benny](/benny/) jest nieaktywny, dopóki nie zostanie skopiowany do docelowego repozytorium. Jego trzy pliki `SKILL.md` znajdują się poza katalogiem `skills/` wtyczki, więc nie pojawiają się jako polecenia z ukośnikiem. Automatyzacje czytają je bezpośrednio z `.cursor/automations/benny/`.

## Czego nie ma w pakiecie

`/deslop`, `control-ui` i `control-cli` należą do osobnej wtyczki `cursor-team-kit`. Skrypt `scripts/generate-pstack-harness-trees.mjs`, który generuje kopię pstack dla Claude Code, znajduje się w katalogu głównym repozytorium `cursor/plugins`, poza samym katalogiem pstack.
