---
title: "Protokół lenistwa"
description: "Zasada Laziness Protocol z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Protokół lenistwa

<span class="doc-tag">Zasada · <code>principle-laziness-protocol</code></span>

<GuideBox>

**Po co jest ta zasada.** Ogranicza ilość kodu i liczbę miejsc, w których podejmowana jest ta sama decyzja. Agent ma rozwiązać problem najmniejszą możliwą zmianą.

**Kiedy jej użyć.** Podczas porządkowania kodu, oceny wielkości zmian oraz wtedy, gdy pojawia się pomysł dodania nowej warstwy lub abstrakcji.

**Co daje w praktyce.** Jeśli trzy komponenty osobno sprawdzają, czy użytkownik jest administratorem, agent ustala to w jednym miejscu i przekazuje dalej gotowy wynik. Nie tworzy przy tym dodatkowych klas ani interfejsów.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas refaktoryzacji, oceny rozmiaru diffa lub gdy masz pokusę dodania abstrakcji, warstw albo przekazywania sygnałów przez kolejne elementy. Preferuj usuwanie i najmniejszą zmianę rozwiązującą problem.

### Laziness Protocol — protokół lenistwa {#laziness-protocol}

- **Konsoliduj decyzje.** Nie powtarzaj tego samego wyboru w kilku miejscach. Umieść go w jednym źródle prawdy i przekazuj wynik jako prostą flagę.
- **Minimalizuj diff.** Wprowadź najmniejszą zmianę, która rozwiązuje problem. Mniej linii jest lepsze niż „elegancki” kod szablonowy.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-laziness-protocol/SKILL.md</div>

<<< @/sources/skills/principle-laziness-protocol/SKILL.md {md}

</details>

Zobacz też: [Usuń, zanim dodasz](/principles/subtract-before-you-add), [Zmniejsz wysiłek czytelnika](/principles/minimize-reader-load).
