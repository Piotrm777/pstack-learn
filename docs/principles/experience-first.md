---
title: "Najpierw doświadczenie użytkownika"
description: "Zasada Experience First z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Najpierw doświadczenie użytkownika

<span class="doc-tag">Zasada · <code>principle-experience-first</code></span>

<GuideBox>

**Po co jest ta zasada.** Rozstrzyga kompromisy na korzyść osoby korzystającej z produktu. Użytkownikiem może być także programista używający biblioteki lub utrzymujący kod.

**Kiedy jej użyć.** Gdy trzeba wybrać zakres funkcji, sposób obsługi interfejsu albo zdecydować, ile szczegółów dopracować przed dostarczeniem zmian.

**Co daje w praktyce.** Zamiast dodawać dziesięć opcji filtrowania, agent może dopracować trzy najczęściej używane, wraz z czytelnym komunikatem, gdy filtr nie zwraca wyników.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj, gdy pojawiają się kompromisy dotyczące produktu, UX lub zakresu funkcji. Wybieraj to, co zachwyci użytkownika, zamiast wygody implementacji; dostarczaj mniej dopracowanych funkcji zamiast większej liczby niedopracowanych.

### Experience First — najpierw doświadczenie użytkownika {#experience-first}

Gdy wygoda implementacji jest sprzeczna z zachwytem użytkownika, wybierz zachwyt.

- Każda funkcja, każdy element sterujący i każda opcja muszą być uzasadnione
- Dostarczaj mniej, dostarczaj lepiej (dopracowane rozwiązanie z trzema funkcjami jest lepsze niż niedopracowane z dziesięcioma)
- Prototypuj przed podjęciem decyzji (decyzje projektowe są tańsze w jednorazowym HTML niż w kodzie produkcyjnym)
- Dopracuj szczegóły (przejścia, wyrównanie, odstępy, informacje zwrotne, stany błędów)
- Usprawniaj główny cykl korzystania z produktu (każda funkcja powinna służyć głównemu procesowi pracy albo nie przeszkadzać)

Użytkownikiem jest każdy, kto korzysta z efektów pracy. W przypadku UI jest to użytkownik końcowy. W przypadku biblioteki lub wewnętrznego API jest to współpracownik, który je importuje. Programista, który będzie później utrzymywał kod, również jest użytkownikiem. Tak samo uwzględniaj ich doświadczenia i wyjaśniaj skutki z ich perspektywy.

Podstawy powinny służyć doświadczeniu użytkownika. Myślenie o podstawach określa *kolejność* pracy. Ta zasada określa *cel*.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-experience-first/SKILL.md</div>

<<< @/sources/skills/principle-experience-first/SKILL.md {md}

</details>

Zobacz też: [Prototyp](/playbooks/prototype), [Myślenie o podstawach](/principles/foundational-thinking).
