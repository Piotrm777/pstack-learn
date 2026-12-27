@@pl-guide
**Po co jest ta zasada.** Uczy oceniać, czy zmierzona liczba rzeczywiście mówi to, co się wydaje. Każdy wynik powinien mieć wyjaśnienie i informacje o warunkach pomiaru.

**Kiedy jej użyć.** Przed rozpoczęciem pomiaru oraz przed opublikowaniem wyniku lub podjęciem decyzji na jego podstawie.

**Co daje w praktyce.** Jeśli strona po zmianie ładuje się dwa razy szybciej, agent sprawdza, czy nie jest to skutek pamięci podręcznej albo pominiętych żądań. Do wyniku dołącza liczbę uruchomień i rozrzut pomiarów.

@@en-guide
**Purpose.** Helps determine whether a measured number actually says what it appears to say. Every result should come with an explanation and information about the measurement conditions.

**When to use it.** Before starting a measurement, and before publishing a result or making a decision based on it.

**What it gives you.** If a page loads twice as fast after a change, the agent checks whether this is due to caching or skipped requests. It attaches the number of runs and the spread of measurements to the result.

@@pl
### Opis

Stosuj przed pomiarem oraz zanim zaufasz zmierzonej liczbie, zaraportujesz ją lub podejmiesz na jej podstawie działanie: przyspieszenie, pogorszenie wyników, przepustowość, opóźnienie lub wynik ewaluacji. Znajdź czynnik, który ją ogranicza, i wyklucz, że pomiar dotyczył czegoś innego niż praca, którą zamierzałeś zmierzyć.

### Explain the Number — wyjaśnij liczbę

- **Zapisz decyzję przed uruchomieniem.** Określ wynik, który by ją zmienił, oraz poziom szumu. Zatrzymaj się, gdy rozrzut między uruchomieniami jest większy niż efekt.
- **Zapytaj „dlaczego nie dwa razy więcej?”.** Wskaż zasób lub ścieżkę kodu, które ograniczają wynik, na podstawie profilu lub liczników zebranych podczas uruchomienia. Przypuszczenie wynikające z czytania kodu nie wskazuje czynnika ograniczającego.
- **Wymień, co jeszcze może mierzyć ta liczba** (błędy, pominiętą pracę lub pracę obsłużoną z pamięci podręcznej, kod, który nigdy się nie uruchomił, niedostrojoną stronę porównania, szum, fragment zbyt mały, by miał znaczenie), i wyklucz każdą z tych możliwości za pomocą dowodów.
- **Zachowaj przy liczbie liczbę uruchomień, rozrzut i czynnik ograniczający.**

Dla liczby dotyczącej wydajności uruchom skill [benchmark-checklist](../benchmark-checklist/SKILL.md). Dla wyniku ewaluacji zapytaj, czy każde uruchomienie wykonało zadanie, czy różnica utrzymuje się w kolejnych próbach i na różnych modelach oraz czy scenariusz ma znaczenie.

@@pl-after
Zobacz też: [Problem z wydajnością](site:playbooks/perf-issue), [Stopniowa poprawa wyników](site:playbooks/hillclimb), [Ewaluacja](site:playbooks/eval).

@@en-after
See also: [Perf issue](site:playbooks/perf-issue), [Hillclimb](site:playbooks/hillclimb), [Eval](site:playbooks/eval).

