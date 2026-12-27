---
title: "Architektura czterech warstw"
description: "Architektura czterech warstw"
---

# Architektura czterech warstw

<GuideBox>

**Po co jest.** Wyjaśnia podział pracy między punktem wejścia, playbookami, skillami narzędziowymi i zasadami.

**Kiedy użyć.** Gdy chcesz wiedzieć, który plik decyduje o działaniu agenta lub gdzie dodać własną zmianę.

**Co daje w praktyce.** Możesz prześledzić drogę od jednego polecenia `/poteto-mode` do konkretnych instrukcji. Wiesz też, za co odpowiada czat prowadzący, a co otrzymują subagenci.

</GuideBox>

## Cztery warstwy

<FlowDiagram name="architecture" />

Ten podział pomaga czytać pstack. Warstwy nie są osobnymi programami: wszystkie są plikami Markdown, które agent czyta podczas pracy.

### 1. Wejście

[`/poteto-mode`](/entry/poteto-mode) otrzymuje zadanie użytkownika. Określa cel i najmniejszą zmianę, która go spełnia, czyta indeks zasad i wybiera playbook. Czat, który otrzymał to polecenie, sam prowadzi playbook, utrzymuje listę zadań i uruchamia wszystkich subagentów.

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
| [`poteto-agent`](/agents/poteto-agent) | Delegowane pisanie kodu lub prace pomocnicze. Czyta cały `poteto-mode` przed rozpoczęciem pracy. |
| [Comment Sicko](/agents/comment-sicko) | Przegląd komentarzy. Nie pisze kodu aplikacji. |
| Inne skille, np. `swarm` i `interrogate` | Same wybierają rodzaj uruchamianych subagentów. |

Każdy uruchamiany agent otrzymuje najpierw polecenie przeczytania [`worker.md`](/agents/worker). Dzięki temu reguły operatora docierają do agentów, które nie wczytują `poteto-mode` przez polecenie użytkownika.

## Dostosowanie i inne środowiska

Plik konfiguracji zapisany przez `/setup-pstack` przypisuje modele do ról. `/automate-me` tworzy własny tryb użytkownika, który nadal kieruje pracę przez pstack. W [Claude Code](/entry/claude-code) osobny adapter przypisuje nazwom z Cursora odpowiednie narzędzia i ścieżki.

## Zobacz też

- [Struktura plików](/structure/physical)
- [Przebieg zadania w dziesięciu krokach](/structure/lifecycle)
