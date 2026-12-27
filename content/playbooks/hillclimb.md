@@pl-guide
**Po co jest ten playbook.** Prowadzi serię kontrolowanych eksperymentów, które stopniowo poprawiają jeden mierzalny wskaźnik. Każda zmiana zostaje zachowana tylko wtedy, gdy pomiar potwierdzi poprawę.

**Kiedy go użyć.** Gdy chcesz osiągnąć określony cel, na przykład skrócić czas uruchamiania aplikacji o połowę, i jedna poprawka prawdopodobnie nie wystarczy.

**Co daje w praktyce.** Agent najpierw buduje i zamraża środowisko pomiarowe. Następnie zapisuje każdą próbę w dzienniku decyzji, wycofuje nieskuteczne zmiany i pilnuje, aby dotychczasowe testy nadal przechodziły.

@@en-guide
**Purpose.** Runs a series of controlled experiments that gradually improve one measurable metric. A change is kept only if measurement confirms an improvement.

**When to use it.** When you want to reach a specific target, such as cutting an application's startup time in half, and a single fix is unlikely to be enough.

**What it gives you.** The agent first builds and freezes the measurement setup. It then records every attempt in a decision log, reverts ineffective changes, and makes sure existing tests keep passing.

@@pl
### Hillclimb

**Ty odpowiadasz za wskaźnik i rzetelność eksperymentu. Nadzoruj i przeglądaj. Deleguj próby.** Służy do długotrwałej, iteracyjnej poprawy jednej mierzalnej wielkości w kierunku określonego celu. Jednorazowa poprawka to Bug fix lub Perf issue. Tutaj chodzi o pętlę.

Podstawowa dyscyplina: jedna zmiana, jeden pomiar, zachowanie lub wycofanie. Nigdy nie nakładaj na siebie nieprzetestowanych zmian i nigdy nie ogłaszaj sukcesu na podstawie przeglądania kodu (skill zasady **prove-it-works**).

1. Zanim wybierzesz wskaźnik, rozpoznaj obciążenie i architekturę. Prześledź badany element, nazwij realistyczne wymiary obciążenia, które mogą zmienić wynik (rozmiar danych, historia, stan, współbieżność), i wybierz przypadek odtwarzający problem zgłoszony przez użytkownika. Jeśli żaden przypadek go nie odtwarza, popraw sposób odtworzenia zamiast rozpoczynać stopniową poprawę. Następnie ustal jeden wskaźnik, kierunek oznaczający poprawę oraz sprawdzalny warunek zatrzymania, który łączy cel z minimalną liczbą prób, aby przypadkowy wczesny sukces nie zakończył pracy (przykład „co najmniej 50% lepiej niż wartość bazowa i co najmniej 10 iteracji” ma taką postać). Użyj liczb podanych przez użytkownika, a jeśli ich nie podał, uzgodnij je.
2. Zbuduj środowisko pomiarowe (measurement harness), udowodnij jego czułość, a następnie je zamroź (skill zasady **build-the-lever**). Uruchom kontrastujące ze sobą realistyczne obciążenia i potwierdź, że przypadek docelowy odtwarza objaw, a łatwiejsze przypadki dają zgodnie z oczekiwaniami odrębne wyniki. Jeśli środowisko pomiarowe nie potrafi ich rozróżnić, zmień obciążenie lub wskaźnik. Przed zamrożeniem sprawdź środowisko pomiarowe za pomocą skilla **benchmark-checklist** i spraw, aby wypisywało liczbę błędów oraz liczbę wykonanych operacji. Po zamrożeniu jedno powtarzalne polecenie zwraca wartość wskaźnika na podstawie próby wystarczającej do wyeliminowania szumu (mediana z N uruchomień, a nie pojedyncze uruchomienie). Przed jakąkolwiek zmianą zapisz bazową wartość wskaźnika i pomyślny wynik kontroli regresji (testów, które muszą nadal przechodzić).
3. Otwórz dziennik decyzji za pomocą skilla **show-me-your-work**. Jest to plik `decision.tsv`, z jednym wierszem na próbę: identyfikator, hipoteza, zmiana, wartość przed, wartość po, różnica, testy, werdykt (zachowano lub wycofano), notatka. Czytaj go przed każdą próbą. Trzymaj go poza drzewem plików śledzonych przez Git (w plikach ignorowanych przez gitignore).
4. Oprzyj każdą hipotezę na modelu architektury z kroku 1, tak aby wskazywała konkretny mechanizm („przenieś X poza ścieżkę uruchamiania, ponieważ blokuje pierwsze wyrenderowanie”), a nie brzmiała „spróbuj coś zapamiętać w pamięci podręcznej”. Dla wskaźnika wydajności uporządkuj hipotezy według sposobów poprawy wydajności z kroku 2 playbooka Perf issue (`playbooks/perf-issue.md`). Przejmij z niego tylko kolejność, a nie regułę zatrzymania.
5. Powtarzaj pętlę, sprawdzając jedną hipotezę w każdej iteracji:
   - Przekaż zmianę subagentowi, używając skonfigurowanego modelu do stopniowej poprawy wyników (domyślnie `claude-opus-5-5-xhigh-fast`), i wyznacz mu wąski zakres. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents. Nadzoruj i przeglądaj diff zamiast pisać go samodzielnie (skill zasady **guard-the-context-window**). Gdy kilka niezależnych hipotez jest aktualnych, rozdziel je między równolegle działające subagenty, każdy we własnym worktree (osobnym katalogu roboczym Git) (skill zasady **separate-before-serializing-shared-state**).
   - Zmierz wynik przed zmianą i po niej za pomocą zamrożonego środowiska pomiarowego oraz uruchom kontrolę regresji.
   - Zaakceptuj zmianę tylko wtedy, gdy wskaźnik zmieni się bardziej niż wynika to z szumu, a kontrola regresji nadal zakończy się powodzeniem. W przeciwnym razie wycofaj całą zmianę. Drobnej modyfikacji, która „może pomóc”, nie zachowuje się.
   - Jeden commit na każdą zaakceptowaną poprawkę; dodawaj do indeksu Git tylko zmienione przez siebie pliki (`git add <files>`, nigdy `-A`). Zapisz wiersz w dzienniku w obu przypadkach: zarówno po zachowaniu, jak i po wycofaniu zmiany.
   Każda iteracja kończy się kontrolą, zanim rozpocznie się następna (skill zasady **sequence-verifiable-units**). Jeśli praca przebiega bez nadzoru, przejmij z playbooka Autonomous run (`playbooks/autonomous-run.md`) tylko mechanizm wznawiania pracy, a nie jego regułę zatrzymania.
6. Nie zatrzymuj się na pierwszym zastoju. Gdy postęp ustanie, a kilka kolejnych prób zostanie odrzuconych, zmień kategorię rozwiązań, połącz próby, które były bliskie sukcesu, przeczytaj ponownie kod źródłowy albo wypróbuj coś bardziej radykalnego, zanim uznasz, że osiągnięto maksimum. Poprawność i prostota są ważniejsze niż liczba. Wycofaj zmianę poprawiającą wynik, jeśli psuje działanie programu, a zachowaj uproszczenie, które utrzymuje dotychczasowy wynik (skill zasady **laziness-protocol**).
7. Zatrzymaj się, gdy warunek zatrzymania zostanie spełniony albo gdy pozostałe pomysły dają marginalne korzyści i nie są warte swojego kosztu. Nie łagodź warunku zatrzymania po to, by go spełnić, i nie kończ pracy, dopóki pozostają tanie, niewypróbowane hipotezy. Jeśli utkniesz, zgłoś to zamiast kręcić się w kółko.
8. Uruchom **Opening a PR** z zaakceptowanymi commitami ułożonymi w stos w kolejności, w jakiej zostały wprowadzone.

**Odpowiedź:** wskaźnik i cel, wartość od bazowej do końcowej wraz z różnicą procentową, wykonane iteracje (zachowane i wycofane), każda zaakceptowana poprawka w jednej linii, ścieżka do `decision.tsv` oraz najlepszy pomysł, który wypróbowałbyś jako następny, gdyby praca miała być kontynuowana.

@@pl-after
Zobacz też: [Problem z wydajnością](site:playbooks/perf-issue), [Zbuduj narzędzie](site:principles/build-the-lever), [Wyjaśnij liczbę](site:principles/explain-the-number).

@@en-after
See also: [Perf issue](site:playbooks/perf-issue), [Build the Lever](site:principles/build-the-lever), [Explain the Number](site:principles/explain-the-number).

