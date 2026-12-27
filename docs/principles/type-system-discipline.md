---
title: "Dyscyplina systemu typów"
description: "Zasada Type System Discipline z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Dyscyplina systemu typów

<span class="doc-tag">Zasada · <code>principle-type-system-discipline</code></span>

<GuideBox>

**Po co jest ta zasada.** Wykorzystuje kompilator do wykrywania błędów jeszcze przed uruchomieniem programu. Typy opisują znaczenie danych, a nie tylko ich podstawowy format.

**Kiedy jej użyć.** Podczas projektowania typów, przeglądu argumentów funkcji i pisania kodu w języku ze statycznym typowaniem.

**Co daje w praktyce.** Identyfikator klienta i identyfikator faktury mogą być zwykłymi ciągami znaków. Nadanie im osobnych typów sprawia, że kompilator nie pozwoli przekazać jednego w miejsce drugiego.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas projektowania typów, przeglądania sygnatury funkcji lub pisania kodu w dowolnym języku ze statycznym typowaniem. Spraw, by niedozwolonych stanów nie dało się wyrazić, wyróżniaj typy proste za pomocą znaczników, parsuj dane zewnętrzne na granicach, obsługuj wszystkie warianty i wyprowadzaj typy z miarodajnych schematów.

### Type System Discipline — dyscyplina systemu typów {#type-system-discipline}

Spraw, aby kompilator odrzucał niemożliwe stany, niedopasowane typy proste i nieobsłużone warianty.

- **Wyróżniaj znacznikami typy proste o określonym znaczeniu.** Jeśli dwa argumenty mają ten sam typ prosty, ale oznaczają co innego, nadaj każdemu własny typ. Przeprowadź walidację raz, przy tworzeniu.
- **Dane zewnętrzne nie mają typu, dopóki nie zostaną sparsowane.** JSON, dane przesyłane przez RPC, argumenty CLI, konfiguracja, zmienne środowiskowe i wiersze bazy danych przechodzą na granicy przez funkcję parsującą, która zwraca model z typami.
- **Wyprowadzaj typy z miarodajnych schematów.** Gdy plik schematu definiuje strukturę danych, wyprowadź z niego typ zamiast ręcznie tworzyć równoległy.

Składnię TypeScript znajdziesz w skillu **typescript-best-practices**.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-type-system-discipline/SKILL.md</div>

<<< @/sources/skills/principle-type-system-discipline/SKILL.md {md}

</details>

Zobacz też: [Dyscyplina na granicach](/principles/boundary-discipline), [Modeluj domenę](/principles/model-the-domain).
