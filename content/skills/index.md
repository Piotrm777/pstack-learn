@@pl-guide
**Po co są skille narzędziowe.** Skill narzędziowy określa, jak agent ma wykonać konkretną czynność: wyjaśnić kod, zaprojektować zmianę, rozdzielić pracę, sprawdzić wynik lub poprawić tekst.

**Kiedy ich użyć.** Opisz cel w trybie `/poteto-mode`, a agent sam użyje potrzebnych skilli. Możesz też wywołać konkretny skill bezpośrednio, na przykład `/how`. Jeśli nie wiesz, który wybrać, zapytaj `/poteto-help`.

**Co daje w praktyce.** Każda czynność ma określony przebieg i oczekiwany wynik. Wyjaśnienie opiera się na kodzie lub historii zmian, a weryfikacja kończy się dowodami z działania programu.

@@en-guide
**Purpose.** A tool skill defines how an agent performs a specific activity: explaining code, designing a change, distributing work, checking a result, or improving writing.

**When to use them.** Describe your goal in `/poteto-mode` and the agent uses the skills it needs. You can also invoke a specific skill directly, such as `/how`. If you do not know which one to choose, ask `/poteto-help`.

**What they give you.** Each activity has a defined process and an expected result. Explanations are based on code or the history of changes, and verification ends with runtime evidence.

@@pl
<SectionHero section="skills" />

## Jak działają skille narzędziowe {#how-tool-skills-work}

W pstack 0.15.51 jest 35 skilli narzędziowych. Każdy znajduje się w osobnym katalogu `skills/<name>/` i ma główny plik `SKILL.md`. Niektóre zawierają dodatkowe materiały w katalogu `references/`, na przykład przykłady map funkcji lub wskazówki dotyczące pisania promptów. Strony tego przewodnika obejmują te dodatkowe pliki.

[Playbooki](site:playbooks/index) określają **kolejność kroków**, a skille narzędziowe określają, **jak wykonać dany krok**. Gdy zmiana przekracza granicę jednej funkcji, agent używa [`architect`](site:skills/architect). Gdy trzeba porównać konkurencyjne rozwiązania, uruchamia [`arena`](site:skills/arena), a przy pracy równoległej [`swarm`](site:skills/swarm). W trakcie tych czynności kieruje się [zasadami](site:principles/index).

### Uruchamianie {#invocation}

- **W ramach playbooka.** [`/poteto-mode`](site:entry/poteto-mode) uruchamia większość skilli wtedy, gdy wymagają tego jego kroki. Nie uruchamia jednak każdego skilla.
- **Bezpośrednio.** Wpisz polecenie z ukośnikiem, na przykład `/interrogate`, gdy chcesz uzyskać więcej lub mniej, niż daje playbook. W dobrym prompcie nie trzeba wymieniać całej sekwencji skilli.
- **Na podstawie słów użytkownika.** Tylko [`/setup-pstack`](site:skills/setup-pstack) wczytuje się na podstawie słów użytkownika. Pozostałe wymagają wywołania przez użytkownika lub przez `/poteto-mode`.

### Od czego zacząć {#getting-started}

| Sytuacja | Zacznij od |
|---|---|
| Konfigurujesz pstack po raz pierwszy | [`setup-pstack`](site:skills/setup-pstack) |
| Chcesz zrozumieć nieznany podsystem | [`how`](site:skills/how), następnie [`why`](site:skills/why) |
| Projektujesz zmianę obejmującą kilka modułów | [`architect`](site:skills/architect) |
| Chcesz sprawdzić zmianę przed scaleniem | [`interrogate`](site:skills/interrogate) i [`blast-radius`](site:skills/blast-radius) |
| Projekt nie ma sposobu sterowania aplikacją przez agenta | [`create-verification-skill`](site:skills/create-verification-skill) |
| Chcesz dostosować pstack do własnego stylu pracy | [`automate-me`](site:skills/automate-me) |

## Katalog skilli narzędziowych {#catalog}

Podział na siedem kategorii ułatwia przeglądanie listy. Każda strona zawiera omówienie, pełne polskie tłumaczenie i zwijany angielski oryginał.

### Zrozumienie kodu i kontekstu {#skills-understand}

<CatalogGrid section="skills" category="understand" />

### Formułowanie zadań {#skills-frame}

<CatalogGrid section="skills" category="frame" />

### Projektowanie i praca równoległa {#skills-design}

<CatalogGrid section="skills" category="design" />

### Przegląd i jakość kodu {#skills-review}

<CatalogGrid section="skills" category="review" />

### Weryfikacja i ślad decyzji {#skills-verify}

<CatalogGrid section="skills" category="verify" />

### Pisanie i komunikacja {#skills-writing}

<CatalogGrid section="skills" category="writing" />

### Konfiguracja i dostosowanie pstack {#skills-setup}

<CatalogGrid section="skills" category="setup" />

## Powiązane strony {#related}

- [Agenci](site:agents/poteto-agent): subagenci, którym skille przekazują pracę.
- [Architektura czterech warstw](site:structure/architecture): miejsce skilli narzędziowych w całym pstack.
- [Claude Code](site:entry/claude-code): odpowiedniki narzędzi i poleceń w innym harnessie.

@@en
<SectionHero section="skills" />

## How tool skills work {#how-tool-skills-work}

pstack 0.15.51 has 35 tool skills. Each lives in its own `skills/<name>/` directory and has a main `SKILL.md` file. Some include additional material in a `references/` directory, such as example feature maps or guidance on writing prompts. The pages in this guide include those additional files.

[Playbooks](site:playbooks/index) define the **order of steps**, while tool skills define **how to perform a step**. When a change crosses a function boundary, the agent uses [`architect`](site:skills/architect). When competing solutions need to be compared, it runs [`arena`](site:skills/arena), and for parallel work it uses [`swarm`](site:skills/swarm). Throughout these activities it follows the [principles](site:principles/index).

### Invocation {#invocation}

- **Within a playbook.** [`/poteto-mode`](site:entry/poteto-mode) runs most skills when its steps need them. It does not, however, run every skill.
- **Directly.** Type a slash command, such as `/interrogate`, when you want more or less than the playbook provides. A good prompt does not need to list an entire sequence of skills.
- **From the user's words.** Only [`/setup-pstack`](site:skills/setup-pstack) loads from the user's words. The others load when the user types them or when `/poteto-mode` runs them.

### Where to start {#getting-started}

| Situation | Start with |
|---|---|
| You are setting up pstack for the first time | [`setup-pstack`](site:skills/setup-pstack) |
| You want to understand an unfamiliar subsystem | [`how`](site:skills/how), then [`why`](site:skills/why) |
| You are designing a change that spans several modules | [`architect`](site:skills/architect) |
| You want to check a change before merging | [`interrogate`](site:skills/interrogate) and [`blast-radius`](site:skills/blast-radius) |
| The project has no way for an agent to drive the application | [`create-verification-skill`](site:skills/create-verification-skill) |
| You want to adapt pstack to your own working style | [`automate-me`](site:skills/automate-me) |

## Tool skill catalog {#catalog}

The seven categories make the list easier to browse. Each page contains an overview followed by the complete original documentation.

### Understanding code and context {#skills-understand}

<CatalogGrid section="skills" category="understand" />

### Framing tasks {#skills-frame}

<CatalogGrid section="skills" category="frame" />

### Design and parallel work {#skills-design}

<CatalogGrid section="skills" category="design" />

### Code review and quality {#skills-review}

<CatalogGrid section="skills" category="review" />

### Verification and decision trails {#skills-verify}

<CatalogGrid section="skills" category="verify" />

### Writing and communication {#skills-writing}

<CatalogGrid section="skills" category="writing" />

### Setting up and customizing pstack {#skills-setup}

<CatalogGrid section="skills" category="setup" />

## Related pages {#related}

- [Agents](site:agents/poteto-agent): the subagents to which skills delegate work.
- [Four-layer architecture](site:structure/architecture): where tool skills fit within pstack.
- [Claude Code](site:entry/claude-code): equivalent tools and commands in another harness.
