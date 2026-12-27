---
title: "Modeluj domenę"
description: "Zasada Model the Domain z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Modeluj domenę

<span class="doc-tag">Zasada · <code>principle-model-the-domain</code></span>

<GuideBox>

**Po co jest ta zasada.** Porządkuje wiedzę o dziedzinie w jednej strukturze danych. Dzięki temu kod ma mniej warunków i trudniej w nim zapisać sprzeczny stan.

**Kiedy jej użyć.** Gdy kod obsługuje zmieniający się stan, zawiera wiele rozgałęzień lub w różnych plikach zakłada tę samą strukturę danych.

**Co daje w praktyce.** Zamówienie opisane osobnymi flagami „wysłane”, „anulowane” i „opłacone” może trafić w sprzeczny stan. Jeden typ określający dozwolone stany zamówienia eliminuje takie połączenia.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas pisania logiki ze stanem lub gdy kod ma wiele rozgałęzień albo powtarza w różnych plikach założenia dotyczące struktury danych.

### Model the Domain — modeluj domenę {#model-the-domain}

Zapisz domenę w strukturze danych zamiast rozpraszać ją po instrukcjach warunkowych. Właściwa struktura sprawia, że niedozwolonych stanów nie da się wyrazić, i usuwa rozgałęzienia.

Sięgaj po automat stanów zamiast rozproszonych wartości logicznych lub sprawdzania etapów, po model z typami zamiast luźnych parametrów, po mapę, rejestr lub unię rozróżnialną zamiast rozgałęzień rozproszonych po plikach, po reduktor zamiast doraźnych modyfikacji oraz po indeks, kolejkę lub znormalizowaną kolekcję, gdy wymaga tego sposób dostępu do danych.

Nie rób tego na siłę. Zachowaj prosty kod, gdy jego struktura jest jasna, lokalna i prawdopodobnie nie będzie się rozrastać, i nie ufaj abstrakcji, która dodaje pośrednie warstwy, nie usuwając rozgałęzień ani niedozwolonych stanów.

Oznaką pominięcia tej zasady jest funkcja, która dodaje kolejną gałąź do łańcucha if/else, albo druga wartość logiczna, która musi pozostawać zgodna z pierwszą.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-model-the-domain/SKILL.md</div>

<<< @/sources/skills/principle-model-the-domain/SKILL.md {md}

</details>

Zobacz też: [Dyscyplina systemu typów](/principles/type-system-discipline), [Myślenie o podstawach](/principles/foundational-thinking).
