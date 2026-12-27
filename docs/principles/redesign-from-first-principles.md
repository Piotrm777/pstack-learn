---
title: "Projektuj od podstaw"
description: "Zasada Redesign From First Principles z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Projektuj od podstaw

<span class="doc-tag">Zasada · <code>principle-redesign-from-first-principles</code></span>

<GuideBox>

**Po co jest ta zasada.** Pomaga włączyć nowe wymaganie do systemu bez dokładania kolejnych wyjątków. Agent rozważa projekt, w którym nowe wymaganie istniałoby od początku.

**Kiedy jej użyć.** Gdy nowa potrzeba nie pasuje do obecnego rozwiązania, na przykład gdy aplikacja obsługująca jedną walutę ma zacząć obsługiwać wiele walut.

**Co daje w praktyce.** Agent czyta wszystkie powiązane pliki, planuje spójną całość i aktualizuje także dokumentację oraz przykłady. Samą zmianę może dostarczać etapami.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas włączania nowego wymagania do istniejącego projektu.

### Redesign From First Principles — projektuj od podstaw {#redesign-from-first-principles}

Włączając zmianę, nie doklejaj jej do istniejącego projektu. Zaprojektuj całość tak, jakby to wymaganie było podstawowym założeniem od początku.

- Przeczytaj wszystkie pliki, których dotyczy zmiana, i zrozum obecny projekt
- Zapytaj: „gdybyśmy pisali to od zera z tym nowym wymaganiem, co byśmy zbudowali?”
- Przenieś zmianę do wszystkich odwołań: typów, dokumentacji, przykładów i sekcji z uzasadnieniem
- Przemyśl całe przeprojektowanie, a następnie dostarczaj je stopniowo

To metoda zachowywania swobody dalszych zmian (wartości opcji) podczas włączania zmian do istniejącego projektu.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-redesign-from-first-principles/SKILL.md</div>

<<< @/sources/skills/principle-redesign-from-first-principles/SKILL.md {md}

</details>

Zobacz też: [Myślenie o podstawach](/principles/foundational-thinking), [Refaktoryzacja](/playbooks/refactoring).
