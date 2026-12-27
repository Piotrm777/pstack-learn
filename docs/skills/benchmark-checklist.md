---
title: "benchmark-checklist"
description: "Skill narzędziowy benchmark-checklist z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# benchmark-checklist

<span class="doc-tag">Skill narzędziowy · <code>benchmark-checklist</code></span>

<GuideBox>

**Po co jest ten skill.** Sprawdza, czy pomiar wydajności jest wiarygodny, zanim agent poda wynik lub podejmie na jego podstawie decyzję.

**Kiedy go użyć.** Przy każdym benchmarku, porównaniu przed zmianą i po niej, zgłoszeniu przyspieszenia lub regresji oraz wyborze biblioteki albo konfiguracji.

**Co daje w praktyce.** Raport zaczyna się od jednoznacznego werdyktu i podaje liczby wraz z liczbą uruchomień, zakresem wyników oraz czynnikiem ograniczającym wydajność.

</GuideBox>

## Tłumaczenie

**Opis:** Sprawdź pomiar wydajności (czynnik ograniczający, dostrojenie, limity, błędy, powtarzalność, znaczenie oraz to, czy praca rzeczywiście się wykonała), zanim go zaraportujesz lub podejmiesz na jego podstawie działanie. Używaj, gdy uruchamiasz benchmark lub raportujesz zmierzone przyspieszenie albo regresję.

Używaj tej listy, gdy uzyskujesz liczbę opisującą wydajność: wynik PR przed zmianą i po niej, twierdzenie o regresji, środowisko pomiarowe do stopniowej optymalizacji lub wybór biblioteki czy konfiguracji. Na każde pytanie odpowiedz na podstawie dowodów z uruchomienia, a nie przypuszczeń dotyczących kodu.

Do szybkiego oszacowania, o które poprosił użytkownik, wystarczy jedno uruchomienie. Mimo to sprawdź pytania 4 i 7 oraz zaznacz, że było to jedno uruchomienie. Pomiń pozostałe, chyba że to uruchomienie wygląda na nieprawidłowe. Wybór między opcjami nigdy nie jest szybkim oszacowaniem.

### Zanim cokolwiek uruchomisz {#before-you-run-anything}

- Zapisz twierdzenie, które spodziewasz się sformułować, słowami, których użyłbyś w opublikowanym wyniku („eksport jest o 30% szybszy dla p50 na zbiorze 60 tys. wierszy”). Pytania sprawdzają właśnie to zdanie.
- Przeczytaj skrypt pomiarowy. Zwróć uwagę, co mierzy w czasie, co zlicza i co pomija.
- Sprawdź średnie obciążenie poleceniem `uptime`, a liczbę rdzeni poleceniem `nproc`. Jeśli maszyna jest zajęta, ustal, co na niej działa. Jeśli nie możesz tego zatrzymać, uruchamiaj porównywane warianty naprzemiennie, aby oba podlegały tym samym zakłóceniom, i napisz o tym w raporcie.

### Pytania {#the-questions}

1. **Dlaczego nie dwa razy szybciej?** Wskaż czynnik ograniczający. Profiluj podczas uruchomienia, którego nie raportujesz, ponieważ profilery i narzędzia śledzące spowalniają pracę. Sprawdź użycie CPU przez poszczególne procesy (`top`, `pidstat`), użyj profilera środowiska uruchomieniowego (`node --cpu-prof`, `py-spy`, `perf`), sprawdź czas oczekiwania na operacje wejścia i wyjścia oraz liczbę wywołań systemowych (`strace -c` w Linuksie), a następnie przypisz miejsce największego obciążenia do kodu źródłowego. Obserwuj też generator obciążenia: jeśli to on pierwszy osiągnie nasycenie, zmierzyłeś generator obciążenia. Jeśli zmiana nie wpłynęła na wynik, czynnik ograniczający wyjaśnia dlaczego, więc znajdź go, zanim uznasz zmianę za bezużyteczną.
2. **Czy konfiguracja była dostrojona?** Uruchom każdy wariant tak, jak działa on w środowisku produkcyjnym: kompilacje produkcyjne, produkcyjne flagi i zmienne środowiskowe, ustawienia przetwarzania wsadowego i transakcji, pule połączeń, pamięci podręczne w takim samym stanie rozgrzania lub wychłodzenia jak w środowisku produkcyjnym oraz te same wersje i dane. Jeśli jeden wariant działa z ustawieniami domyślnymi, porównano konfiguracje, a nie implementacje. Czynnik ograniczający wynikający z ustawienia (zatwierdzanie transakcji dla każdego wiersza, kompilacja debugowania, brakujący indeks) oznacza, że dany wariant nie jest dostrojony. Dostrój go i zmierz ponownie, zanim wybierzesz zwycięzcę. Jeśli nie możesz go dostroić, nie wybieraj zwycięzcy na podstawie tego uruchomienia. Gdy użytkownik wybiera rozwiązanie do wdrożenia, zawężenie twierdzenia do kodu w postaci dostarczanej obecnie nie rozwiązuje tego problemu, ponieważ użytkownik przyjmuje daną opcję, a nie dzisiejsze ustawienia.
3. **Czy przekroczono limity?** Wykonaj obliczenia. Porównaj liczbę bajtów na sekundę z przepustowością dysku i sieci, liczbę operacji na sekundę pomnożoną przez koszt jednej operacji z dostępnymi rdzeniami, a zaoszczędzony czas z czasem, który zajmował zmieniony fragment. Usunięcie fragmentu zajmującego 10% czasu wykonania może przyspieszyć wykonanie najwyżej o około 11%. Wynik przekraczający limit oznacza, że zmierzono coś innego niż właściwą pracę, na przykład pamięć podręczną, operację pustą lub błąd.
4. **Czy wystąpiły błędy?** Zlicz niepowodzenia i odpowiedzi inne niż pomyślne oraz sprawdź, czy wyniki są poprawne, a nie tylko czy istnieją. Odrzucenia często są szybkie, a przekroczenia limitu czasu i ponowne próby są wolne. Jeśli skrypt nie zlicza błędów, dodaj ich zliczanie.
5. **Czy wynik jest powtarzalny?** Uruchom każdy wariant co najmniej 5 razy, naprzemiennie (A, B, A, B itd.), aby rozgrzewanie, leniwa inicjalizacja, pamięci podręczne i dryf wyników nie faworyzowały żadnego z nich. Podaj medianę i zakres. Różnica mniejsza niż zmienność między uruchomieniami oznacza brak mierzalnej różnicy. Gdy rozstrzygnięcie jest niejednoznaczne, użyj testu sumy rang lub statystyk samego środowiska pomiarowego.
6. **Czy to ma znaczenie?** Obok każdego wyniku mikrobenchmarku zmierz pełną ścieżkę, na której zakończenie czeka użytkownik, przy realistycznych rozmiarach danych i współbieżności, a wynik mikrobenchmarku przedstaw jako udział w całości. Funkcja pomocnicza zajmująca 1% czasu żądania może przyspieszyć to żądanie najwyżej o 1%, niezależnie od tego, jak bardzo stanie się szybka.
7. **Czy praca w ogóle się wykonała?** Potwierdź, że praca wykonała się w mierzonym przedziale czasu: żądanie dotarło do serwera, wiersze zostały zapisane, bajty zostały odczytane, a kod użył wyniku. Kod wykonywany leniwie (generatory, których nikt nie iteruje, obietnice, na które nikt nie czeka, wyniki, które kompilator JIT może odrzucić) oraz przekroczenia limitu czasu dają liczby dla pracy, która nigdy się nie wykonała.

### Raport {#report}

- Zacznij od werdyktu: szybciej, wolniej, brak mierzalnej różnicy lub wynik nierozstrzygający.
- Podaj liczbę z jednostką, liczbę uruchomień, zakres i czynnik ograniczający. Na przykład: „p50 41 ms → 33 ms, mediana z 7 uruchomień dla każdego wariantu, zakres po zmianie od 32 do 35 ms, ograniczenie stanowi parsowanie JSON na jednym rdzeniu”.
- Uznaj werdykt za nierozstrzygający, gdy twierdzisz, że istnieje różnica, ale nie potrafisz wskazać czynnika ograniczającego, gdy któryś wariant działał bez dostrojenia lub gdy nie udało się sprawdzić pytań 4 i 7. Wskaż, czego brakuje.
- W treści PR podaj tylko jedną główną liczbę. Uruchomienia, zakres i dowody dotyczące czynnika ograniczającego umieść w podlinkowanym artefakcie lub pliku z notatkami.

### Inne materiały dotyczące wydajności {#other-perf-material}

- Sprawdź pomiar bazowy playbooka **Perf issue**, zanim playbook zacznie na jego podstawie planować, a następnie sprawdzaj każdą kolejną liczbę.
- Sprawdź środowisko pomiarowe playbooka **Hillclimb**, zanim zostanie ono zamrożone. Zamrożone środowisko wypisuje następnie liczbę błędów i wykonanej pracy, więc każda decyzja o zachowaniu lub wycofaniu zmiany sprawdza pytania 4 i 7 bez dodatkowego wysiłku.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/benchmark-checklist/SKILL.md</div>

<<< @/sources/skills/benchmark-checklist/SKILL.md {md}

</details>
