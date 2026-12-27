@@pl-guide
**Po co jest.** Wyjaśnia, czym jest pstack i jaki problem rozwiązuje: agentów piszących dużo kodu, którego nikt nie sprawdził.

**Kiedy użyć.** Gdy pierwszy raz poznajesz pstack i chcesz zrozumieć, od czego zacząć.

**Co daje w praktyce.** Wiesz, że codzienna praca zaczyna się od `/poteto-mode`, a pozostałe skille agent dobiera sam. Znasz też ograniczenia: część funkcji działa tylko w Cursorze, a kilka narzędzi wymaga osobnej wtyczki.

@@en-guide
**Purpose.** Explains what pstack is and the problem it addresses: agents writing a lot of code that nobody has checked.

**When to use.** When you are first learning about pstack and want to know where to start.

**In practice.** You know that daily work starts with `/poteto-mode` and that the agent chooses the other skills itself. You also know the limitations: some features work only in Cursor, and a few tools require a separate plugin.

@@pl
## Mniej kodu, więcej dowodów

pstack to wtyczka autorstwa Lauren Tan, opublikowana na licencji MIT. Zawiera skille, czyli pliki instrukcji, których autorka używa do codziennej pracy z agentami programistycznymi. Ten serwis opisuje wersję **0.15.51**.

Według [README pstack](site:entry/readme) celem wtyczki jest pisanie mniejszej ilości kodu lepszej jakości. Dopiero gdy można zaufać jednemu agentowi, że napisze kod możliwy do zweryfikowania, warto uruchamiać wielu agentów równolegle.

## Z czego składa się pstack

| Element | Liczba | Rola |
|---|---|---|
| Punkt wejścia | 1 | `/poteto-mode` odbiera zadanie i wybiera sposób pracy. |
| Playbooki | 22 | Określają kolejność kroków dla konkretnych rodzajów zadań, na przykład naprawy błędu lub dostarczenia zmian. |
| [Skille narzędziowe](site:skills/index) | 35 | Wykonują określone czynności: wyjaśniają kod, projektują rozwiązanie, uruchamiają pracę równoległą lub porządkują tekst. |
| Zasady | 24 | Określają, jak agent ma podejmować decyzje, na przykład usuwać przyczynę źródłową zamiast ukrywać objaw. |

W katalogu `skills/` znajduje się 60 skilli: `poteto-mode`, 24 zasady i 35 skilli narzędziowych. Wtyczka zawiera też definicje dwóch subagentów, oficjalny przewodnik w dziesięciu rozdziałach i nieaktywną automatyzację [Benny](site:benny/index).

## Jak wygląda pierwsze zadanie

1. Zainstaluj wtyczkę poleceniem `/add-plugin pstack`.
2. Uruchom `/setup-pstack`, wybierz budżet rozumowania i modele.
3. Wybierz `/poteto-mode` z menu `/` i opisz cel oraz sposób sprawdzenia wyniku.

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

W tym przykładzie agent wybiera playbook [Naprawa błędu](site:playbooks/bug-fix). Najpierw odtwarza błąd, potem szuka przyczyny, deleguje implementację i ponownie sprawdza ten sam przypadek.

## Gdzie działa pstack

pstack powstał dla Cursora. Adapter opisany na stronie [pstack w Claude Code](site:entry/claude-code) pozwala używać tych samych skilli w Claude Code. Funkcje dostępne tylko w Cursorze, takie jak Cursor Automations, są tam pomijane.

Niektóre polecenia wymieniane przez `poteto-mode` nie należą do pstack: `/deslop`, `control-ui` i `control-cli` znajdują się we wtyczce `cursor-team-kit`.

## Co dalej

- [Jak czytać ten przewodnik](site:intro/how-to-read)
- [Architektura czterech warstw](site:structure/architecture)
- [Oficjalny przewodnik](site:guide/index)

@@en
## Less code, more evidence

pstack is a plugin by Lauren Tan, released under the MIT license. It contains skills, which are instruction files the author uses for daily work with coding agents. This site describes version **0.15.51**.

According to the [pstack README](site:entry/readme), the plugin aims to help you write less code of higher quality. Only when you can trust one agent to write verifiable code does it make sense to run many agents in parallel.

## What pstack contains

| Element | Count | Role |
|---|---|---|
| Entry point | 1 | `/poteto-mode` receives the task and chooses how to work on it. |
| Playbooks | 22 | Define the sequence of steps for specific kinds of tasks, such as fixing a bug or shipping changes. |
| [Tool skills](site:skills/index) | 35 | Perform specific activities: explain code, design a solution, run parallel work, or clean up writing. |
| Principles | 24 | Define how the agent makes decisions, for example by fixing the root cause instead of hiding the symptom. |

The `skills/` directory contains 60 skills: `poteto-mode`, 24 principles, and 35 tool skills. The plugin also includes definitions of two subagents, an official guide in ten chapters, and the dormant [Benny](site:benny/index) automation.

## Your first task

1. Install the plugin with `/add-plugin pstack`.
2. Run `/setup-pstack` and choose a reasoning budget and models.
3. Select `/poteto-mode` from the `/` menu and describe the goal and how to check the result.

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

In this example, the agent chooses the [Bug fix](site:playbooks/bug-fix) playbook. It first reproduces the bug, then looks for the cause, delegates implementation, and checks the same case again.

## Where pstack runs

pstack was created for Cursor. The adapter described in [pstack in Claude Code](site:entry/claude-code) lets you use the same skills in Claude Code. Cursor-only features, such as Cursor Automations, are skipped there.

Some commands mentioned by `poteto-mode` are not part of pstack: `/deslop`, `control-ui`, and `control-cli` are in the `cursor-team-kit` plugin.

## Next steps

- [How to read this guide](site:intro/how-to-read)
- [Four-layer architecture](site:structure/architecture)
- [Official guide](site:guide/index)
