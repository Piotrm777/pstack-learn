@@pl-guide
**Po co jest.** Wyjaśnia podział pracy między punktem wejścia, playbookami, skillami narzędziowymi i zasadami.

**Kiedy użyć.** Gdy chcesz wiedzieć, który plik decyduje o działaniu agenta lub gdzie dodać własną zmianę.

**Co daje w praktyce.** Możesz prześledzić drogę od jednego polecenia `/poteto-mode` do konkretnych instrukcji. Wiesz też, za co odpowiada czat prowadzący, a co otrzymują subagenci.

@@en-guide
**Purpose.** Explains how work is divided between the entry point, playbooks, tool skills, and principles.

**When to use.** When you want to know which file determines the agent's behavior or where to add your own change.

**In practice.** You can trace the path from a single `/poteto-mode` command to specific instructions. You also know what the leading chat is responsible for and what subagents receive.

@@pl
## Cztery warstwy

<FlowDiagram name="architecture" />

Ten podział pomaga czytać pstack. Warstwy nie są osobnymi programami: wszystkie są plikami Markdown, które agent czyta podczas pracy.

### 1. Wejście

[`/poteto-mode`](site:entry/poteto-mode) otrzymuje zadanie użytkownika. Określa cel i najmniejszą zmianę, która go spełnia, czyta indeks zasad i wybiera playbook. Czat, który otrzymał to polecenie, sam prowadzi playbook, utrzymuje listę zadań i uruchamia wszystkich subagentów.

Dwa inne skille pomagają użytkownikowi: `/setup-pstack` zapisuje wybór modeli, a `/poteto-help` odpowiada, którego skilla użyć, bez rozpoczynania pracy.

### 2. Playbooki

Playbook określa **kolejność kroków**. `poteto-mode` kopiuje jego kroki dosłownie do listy zadań. Jeśli praca jest duża, obejmuje wiele obszarów, odbywa się bez nadzoru lub nie pasuje do żadnego playbooka, zadanie trafia do `figure-it-out`, który projektuje osobny playbook.

### 3. Skille narzędziowe

Skill narzędziowy określa, **jak wykonać konkretną czynność**. `poteto-mode` wskazuje na przykład `architect`, gdy zmiana przekracza granicę funkcji, `swarm` przy pracy równoległej i `arena` przy porównywaniu konkurencyjnych rozwiązań. Większość skilli uruchamia się wtedy, gdy wymaga tego krok playbooka.

### 4. Zasady

Zasady określają, **według jakich kryteriów agent podejmuje decyzje**. Indeks w `poteto-mode` podaje, kiedy dana zasada ma zastosowanie. Przed zastosowaniem zasady agent czyta cały jej plik `SKILL.md`, a w odpowiedzi podaje, którą decyzję ta zasada zmieniła.

## Delegowanie

| Uczestnik | Odpowiedzialność |
|---|---|
| Czat prowadzący | Playbook, lista zadań, uruchamianie subagentów, przegląd diffa i końcowa odpowiedź. |
| [`poteto-agent`](site:agents/poteto-agent) | Delegowane pisanie kodu lub prace pomocnicze. Czyta cały `poteto-mode` przed rozpoczęciem pracy. |
| [Comment Sicko](site:agents/comment-sicko) | Przegląd komentarzy. Nie pisze kodu aplikacji. |
| Inne skille, np. `swarm` i `interrogate` | Same wybierają rodzaj uruchamianych subagentów. |

Każdy uruchamiany agent otrzymuje najpierw polecenie przeczytania [`worker.md`](site:agents/worker). Dzięki temu reguły operatora docierają do agentów, które nie wczytują `poteto-mode` przez polecenie użytkownika.

## Dostosowanie i inne środowiska

Plik konfiguracji zapisany przez `/setup-pstack` przypisuje modele do ról. `/automate-me` tworzy własny tryb użytkownika, który nadal kieruje pracę przez pstack. W [Claude Code](site:entry/claude-code) osobny adapter przypisuje nazwom z Cursora odpowiednie narzędzia i ścieżki.

## Zobacz też

- [Struktura plików](site:structure/physical)
- [Przebieg zadania w dziesięciu krokach](site:structure/lifecycle)

@@en
## Four layers

<FlowDiagram name="architecture" />

This division helps you read pstack. The layers are not separate programs: all of them are Markdown files that the agent reads while working.

### 1. Entry

[`/poteto-mode`](site:entry/poteto-mode) receives the user's task. It states the goal and the smallest change that meets it, reads the principles index, and chooses a playbook. The chat that received the command runs the playbook itself, maintains the todo list, and starts all subagents.

Two other skills help the user: `/setup-pstack` saves the choice of models, and `/poteto-help` answers which skill to use without starting the work.

### 2. Playbooks

A playbook defines **the sequence of steps**. `poteto-mode` copies its steps verbatim into the todo list. If the work is large, cross-cutting, unattended, or does not fit any playbook, the task goes to `figure-it-out`, which designs a separate playbook.

### 3. Tool skills

A tool skill defines **how to perform a specific activity**. For example, `poteto-mode` calls for `architect` when a change crosses a function boundary, `swarm` for parallel work, and `arena` for comparing competing solutions. Most skills run when a playbook step needs them.

### 4. Principles

Principles define **the criteria the agent uses to make decisions**. The index in `poteto-mode` says when each principle applies. Before applying a principle, the agent reads its entire `SKILL.md` file, and in its reply states which decision the principle changed.

## Delegation

| Participant | Responsibility |
|---|---|
| Leading chat | Playbook, todo list, starting subagents, reviewing the diff, and final reply. |
| [`poteto-agent`](site:agents/poteto-agent) | Delegated coding or helper work. Reads the entire `poteto-mode` skill before starting. |
| [Comment Sicko](site:agents/comment-sicko) | Comment review. Does not write application code. |
| Other skills, such as `swarm` and `interrogate` | Choose the type of subagents they start themselves. |

Every agent that is started first receives an instruction to read [`worker.md`](site:agents/worker). This delivers the operator's rules to agents that do not load `poteto-mode` through a user command.

## Customization and other environments

The configuration file written by `/setup-pstack` assigns models to roles. `/automate-me` creates the user's own mode, which still routes work through pstack. In [Claude Code](site:entry/claude-code), a separate adapter maps Cursor names to the corresponding tools and paths.

## See also

- [File structure](site:structure/physical)
- [Task lifecycle in ten steps](site:structure/lifecycle)
