@@pl-guide
**Po co jest ta zasada.** Pomaga włączyć nowe wymaganie do systemu bez dokładania kolejnych wyjątków. Agent rozważa projekt, w którym nowe wymaganie istniałoby od początku.

**Kiedy jej użyć.** Gdy nowa potrzeba nie pasuje do obecnego rozwiązania, na przykład gdy aplikacja obsługująca jedną walutę ma zacząć obsługiwać wiele walut.

**Co daje w praktyce.** Agent czyta wszystkie powiązane pliki, planuje spójną całość i aktualizuje także dokumentację oraz przykłady. Samą zmianę może dostarczać etapami.

@@en-guide
**Purpose.** Helps integrate a new requirement into a system without adding more exceptions. The agent considers a design in which the new requirement existed from the start.

**When to use it.** When a new need does not fit the current solution, for example when an application that supports one currency must start supporting several.

**What it gives you.** The agent reads all affected files, plans a coherent whole, and also updates documentation and examples. It can deliver the change itself in stages.

@@pl
### Opis

Stosuj podczas włączania nowego wymagania do istniejącego projektu.

### Redesign From First Principles — projektuj od podstaw

Włączając zmianę, nie doklejaj jej do istniejącego projektu. Zaprojektuj całość tak, jakby to wymaganie było podstawowym założeniem od początku.

- Przeczytaj wszystkie pliki, których dotyczy zmiana, i zrozum obecny projekt
- Zapytaj: „gdybyśmy pisali to od zera z tym nowym wymaganiem, co byśmy zbudowali?”
- Przenieś zmianę do wszystkich odwołań: typów, dokumentacji, przykładów i sekcji z uzasadnieniem
- Przemyśl całe przeprojektowanie, a następnie dostarczaj je stopniowo

To metoda zachowywania swobody dalszych zmian (wartości opcji) podczas włączania zmian do istniejącego projektu.

@@pl-after
Zobacz też: [Myślenie o podstawach](site:principles/foundational-thinking), [Refaktoryzacja](site:playbooks/refactoring).

@@en-after
See also: [Foundational Thinking](site:principles/foundational-thinking), [Refactoring](site:playbooks/refactoring).

