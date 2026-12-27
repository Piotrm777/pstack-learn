---
title: "why"
description: "Skill narzędziowy why z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# why

<span class="doc-tag">Skill narzędziowy · <code>why</code></span>

<GuideBox>

**Po co jest ten skill.** Wyjaśnia, dlaczego system działa w określony sposób, na podstawie historii decyzji: commitów, dyskusji w PR i innych zapisów.

**Kiedy go użyć.** Gdy pytasz o uzasadnienie projektu, analizujesz regresję, przygotowujesz analizę po awarii albo sprawdzasz, skąd wzięła się wartość progowa oparta na danych.

**Co daje w praktyce.** Otrzymujesz wyjaśnienie z odwołaniami do źródeł. Oddziela ono to, co zapisali autorzy, od wniosków samego agenta i wskazuje pytania, na które historia nie odpowiada.

</GuideBox>

## Tłumaczenie

**Opis:** Używaj dla pytań „dlaczego X działa w ten sposób”, „dlaczego wybraliśmy Y”, do ustalania uzasadnienia projektu, analizy regresji, analiz po awariach lub wartości progowych opartych na danych. Zwraca opartą na źródłach analizę decyzji i kompromisów. Do wyjaśniania działania programu użyj `how`.

Odpowiadaj na podstawie zapisów, a nie kodu: przeczytaj commity i dyskusje w PR, które wprowadziły badany element oraz każdą późniejszą zmianę, a jeśli śladów jest niewiele, także inne źródła. Cytuj to, co napisali autorzy, oznaczaj własne wnioski jako wnioski i powiedz, na co zapisy nie dają odpowiedzi.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/why/SKILL.md</div>

<<< @/sources/skills/why/SKILL.md {md}

</details>

Zobacz też: [how](/skills/how), [teach](/skills/teach).
