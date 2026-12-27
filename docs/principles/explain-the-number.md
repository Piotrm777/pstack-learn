---
title: "Wyjaśnij liczbę"
description: "Zasada Explain the Number z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Wyjaśnij liczbę

<span class="doc-tag">Zasada · <code>principle-explain-the-number</code></span>

<GuideBox>

**Po co jest ta zasada.** Uczy oceniać, czy zmierzona liczba rzeczywiście mówi to, co się wydaje. Każdy wynik powinien mieć wyjaśnienie i informacje o warunkach pomiaru.

**Kiedy jej użyć.** Przed rozpoczęciem pomiaru oraz przed opublikowaniem wyniku lub podjęciem decyzji na jego podstawie.

**Co daje w praktyce.** Jeśli strona po zmianie ładuje się dwa razy szybciej, agent sprawdza, czy nie jest to skutek pamięci podręcznej albo pominiętych żądań. Do wyniku dołącza liczbę uruchomień i rozrzut pomiarów.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj przed pomiarem oraz zanim zaufasz zmierzonej liczbie, zaraportujesz ją lub podejmiesz na jej podstawie działanie: przyspieszenie, pogorszenie wyników, przepustowość, opóźnienie lub wynik ewaluacji. Znajdź czynnik, który ją ogranicza, i wyklucz, że pomiar dotyczył czegoś innego niż praca, którą zamierzałeś zmierzyć.

### Explain the Number — wyjaśnij liczbę {#explain-the-number}

- **Zapisz decyzję przed uruchomieniem.** Określ wynik, który by ją zmienił, oraz poziom szumu. Zatrzymaj się, gdy rozrzut między uruchomieniami jest większy niż efekt.
- **Zapytaj „dlaczego nie dwa razy więcej?”.** Wskaż zasób lub ścieżkę kodu, które ograniczają wynik, na podstawie profilu lub liczników zebranych podczas uruchomienia. Przypuszczenie wynikające z czytania kodu nie wskazuje czynnika ograniczającego.
- **Wymień, co jeszcze może mierzyć ta liczba** (błędy, pominiętą pracę lub pracę obsłużoną z pamięci podręcznej, kod, który nigdy się nie uruchomił, niedostrojoną stronę porównania, szum, fragment zbyt mały, by miał znaczenie), i wyklucz każdą z tych możliwości za pomocą dowodów.
- **Zachowaj przy liczbie liczbę uruchomień, rozrzut i czynnik ograniczający.**

Dla liczby dotyczącej wydajności uruchom skill [benchmark-checklist](/skills/benchmark-checklist). Dla wyniku ewaluacji zapytaj, czy każde uruchomienie wykonało zadanie, czy różnica utrzymuje się w kolejnych próbach i na różnych modelach oraz czy scenariusz ma znaczenie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-explain-the-number/SKILL.md</div>

<<< @/sources/skills/principle-explain-the-number/SKILL.md {md}

</details>

Zobacz też: [Problem z wydajnością](/playbooks/perf-issue), [Stopniowa poprawa wyników](/playbooks/hillclimb), [Ewaluacja](/playbooks/eval).
