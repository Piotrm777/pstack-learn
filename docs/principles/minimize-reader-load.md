---
title: "Zmniejsz wysiłek czytelnika"
description: "Zasada Minimize Reader Load z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Zmniejsz wysiłek czytelnika

<span class="doc-tag">Zasada · <code>principle-minimize-reader-load</code></span>

<GuideBox>

**Po co jest ta zasada.** Ocenia kod z perspektywy osoby, która czyta go po raz pierwszy. Im mniej pośrednich warstw i ukrytego stanu, tym łatwiej zrozumieć działanie programu.

**Kiedy jej użyć.** Podczas przeglądu kodu oraz podczas pisania lub porządkowania kodu, w którym trudno prześledzić przepływ danych.

**Co daje w praktyce.** Jeśli liczba produktów w koszyku jest przechowywana osobno i aktualizowana w kilku miejscach, agent może zamiast tego wyliczać ją z listy produktów. Czytelnik nie musi wtedy sprawdzać, czy obie wartości są zgodne.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas przeglądania lub kształtowania kodu, którego działanie trudno prześledzić. Policz warstwy między pytaniem a odpowiedzią oraz ukryty stan, który czytelnik musi pamiętać; usuń opakowania mające tylko jedno wywołanie i ogranicz zakres danych modyfikowalnych.

### Minimize Reader Load — zmniejsz wysiłek czytelnika {#minimize-reader-load}

Wysiłek czytelnika to praca, którą czytelnik musi wykonać, aby zrozumieć kod. Ma dwa niezależne wymiary: warstwy, które trzeba prześledzić między pytaniem a odpowiedzią, oraz ukryty lub modyfikowalny stan, który trzeba utrzymać w pamięci. Pilnuj obu wymiarów.

- Usuwaj warstwy, które tylko przekazują wywołania dalej: opakowania mające jedno wywołanie, adaptery bez drugiej implementacji, metody przekazujące wywołanie. Wstaw ich treść bezpośrednio w miejsce wywołania.
- Ograniczaj zakres stanu: preferuj zwracanie wartości zamiast modyfikowania danych, zmienne lokalne zamiast pól, pola zamiast stanu modułu, a stan modułu zamiast zmiennych globalnych. Wyliczaj wartości zamiast je synchronizować.
- Nazwij niezmiennik raz, na granicy, a nie u każdego odbiorcy.

Test: czy nowy czytelnik potrafi w mniej niż 30 sekund odpowiedzieć na pytania „skąd pochodzi X?” i „co może zmienić X?”. Jeśli nie, ogranicz liczbę warstw lub zakres stanu.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-minimize-reader-load/SKILL.md</div>

<<< @/sources/skills/principle-minimize-reader-load/SKILL.md {md}

</details>

Zobacz też: [Protokół lenistwa](/principles/laziness-protocol), [Modeluj domenę](/principles/model-the-domain).
