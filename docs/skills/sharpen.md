---
title: "sharpen"
description: "Skill narzędziowy sharpen z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# sharpen

<span class="doc-tag">Skill narzędziowy · <code>sharpen</code></span>

<GuideBox>

**Po co jest ten skill.** Pogłębia zadanie bez zwiększania jego zakresu, a następnie przepisuje prompt zgodnie z tym podejściem.

**Kiedy go użyć.** Gdy masz wstępny prompt i chcesz, aby agent pracował tak jak najlepszy specjalista w danej dziedzinie. Wywołaj go poleceniem `/sharpen`.

**Co daje w praktyce.** Otrzymujesz prompt oparty na źródłowych materiałach, konkretnych metodach i niezależnym sposobie sprawdzenia wyniku. Kwestie rozstrzygalne eksperymentem trafiają do prototypowania, a wybory dotyczące produktu i preferencji pozostają przy tobie.

</GuideBox>

## Tłumaczenie

**Opis:** Spraw, by zadanie było głębsze, a nie większe, a następnie przepisz prompt. Używaj dla `/sharpen`.

Chcę głębszej wersji tego zadania, a nie większej. Przed przepisaniem zrób cztery rzeczy:

1. Powiedz, co zrobiłby tutaj najlepszy specjalista w tej dziedzinie, a o co ja nie proszę.
2. Wskaż najbardziej surowy materiał, od którego zacząłby taki specjalista, zamiast materiału już dla mnie przetworzonego.
3. Wskaż konkretne metody i narzędzia, których by użył.
4. Powiedz, co, poza tobą lub mną, pokazałoby, że wynik jest prawidłowy.

Następnie przepisz mój prompt tak, aby wymagał dokładnie tego.

Spraw, aby przepisany prompt wymagał od agenta zbudowania prototypu dla każdego wyboru, który można rozstrzygnąć eksperymentem, i zarekomendowania opcji na podstawie poczynionych obserwacji. Wybory dotyczące produktu lub preferencji, których nie rozstrzygnie żaden eksperyment, pozostaw mnie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/sharpen/SKILL.md</div>

<<< @/sources/skills/sharpen/SKILL.md {md}

</details>
