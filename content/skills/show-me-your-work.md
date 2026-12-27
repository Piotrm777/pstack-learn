@@pl-guide
**Po co jest ten skill.** Prowadzi jeden dziennik decyzji dla długiej pracy lub pracy bez nadzoru. Każdy wiersz zapisuje, co zrobiono, dlaczego, na podstawie jakich dowodów i z jakim wynikiem.

**Kiedy go użyć.** Przy autonomicznych lub wieloetapowych zadaniach oraz wtedy, gdy człowiek będzie przeglądał pracę po pewnym czasie. Wywołaj go poleceniem `/show-me-your-work`.

**Co daje w praktyce.** Dziennik TSV, który można tylko uzupełniać, sprawdzony względem zapisu rozmowy i przejrzany przez model innego dostawcy. Końcowa odpowiedź wskazuje sprawy wymagające uwagi.

@@en-guide
**Purpose.** Keeps a single decision log for long-running or unattended work. Each row records what was done, why, on what evidence, and with what result.

**When to use it.** For autonomous or multi-phase tasks, and when a human will review the work later. Invoke it with `/show-me-your-work`.

**What it gives you.** An append-only TSV log, checked against the conversation transcript and reviewed by a model from another vendor. The final reply points out matters that need attention.

@@pl
**Opis:** Prowadź możliwy do przejrzenia ślad decyzji dla długotrwałej pracy lub pracy bez nadzoru: dziennik TSV z jednym wierszem na decyzję (co, dlaczego, dowody, wynik). Domyślnie lokalny; zatwierdź go commitem, gdy osoba przeprowadzająca przegląd potrzebuje tego śladu, aby zaufać wynikowi. Używaj dla `/show-me-your-work`, autonomicznych lub wieloetapowych prac albo pracy, którą człowiek przegląda po odejściu od zadania.

Prowadź jeden kanoniczny dziennik.

### Format

Jeden plik TSV, jeden wiersz na decyzję. Komórki pozostają jednowierszowe. Dowód jest wskazaniem, a nie opisem.

Skopiuj `references/decision-log-template.tsv` (wiersz nagłówka), aby rozpocząć nowy dziennik. Kolumny:

- **ts.** Znacznik czasu ISO8601.
- **phase.** Faza lub strumień pracy.
- **decision.** Co wybrano lub zrobiono, w jednym wierszu.
- **why.** Powód wyrażony prostymi słowami. Jeśli o decyzji przesądziła zasada, napisz to wprost, a nie jako żargonową etykietę.
- **evidence.** Odnośnik lub ścieżka, które to udowadniają: skrót SHA commita, numer PR, `file:line` albo ścieżka do artefaktu, śladu wykonania lub zrzutu ekranu. Nigdy akapit.
- **result.** Rezultat lub stan warunku: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

Przykład napisany prostym językiem, aby osoba przeprowadzająca przegląd mogła go odczytać jednym spojrzeniem.

[[copy-code-1]]

### Zapisywanie wiersza

Każdy wpis pisz tak, jak opowiadałbyś współpracownikowi, co zrobiono. Proste słowa, konkretne działania, bez języka typowego dla AI i bez abstrakcyjnego żargonu (skill **unslop** dotyczy również tekstu dziennika).

Używaj skryptu pomocniczego `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. Wstawia on `ts`, przy pierwszym użyciu zapisuje nagłówek, usuwa zbędne tabulatory i znaki nowego wiersza oraz poprzedza pojedynczym cudzysłowem każdą komórkę zaczynającą się od `=`, `+`, `-` lub `@`. Zwykłe `printf` dopisujące wiersz również działa, ale zwróć uwagę na te same bajty, jeśli komórki pochodzą z tekstu wygenerowanego lub dostarczonego przez użytkownika.

Zapisuj punkty decyzyjne i punkty kontrolne, a nie każde działanie: wybór jednej z dróg, ukończenie jednostki wraz z wynikiem jej weryfikacji, zmianę kierunku lub wycofanie zmiany wraz z czynnikiem, który je wywołał, wykrycie przeszkody, naprawę punktu kontrolnego. Przy pracy w pętli zapisuj jeden wiersz na iterację. Pomijaj rzeczy trywialne i oczywiste.

Jedno uruchomienie to jedna rozmowa z agentem, włącznie z jej późniejszymi turami i każdym jej podsumowaniem. Przejęcie pracy, agent zastępczy lub nowy czat rozpoczynają nowe uruchomienie. Gdy uruchomienie dopisuje dane do dziennika, który ma już wiersze, jego pierwszy wiersz ma fazę `start`, podobnie jak jego pierwszy wiersz po wierszu `start` innego uruchomienia. Dlatego uruchomienie, które wraca do dziennika w późniejszej turze, najpierw czyta ostatnie wiersze dziennika, aby sprawdzić, czy od tego czasu pisało inne uruchomienie. Wiersz `start` podaje zakres `ts` poprzedzających go wierszy, których to uruchomienie nie zapisało, a jego dowód wskazuje to uruchomienie, na przykład przez identyfikator agenta. Nie używaj fazy `start` do niczego innego.

### Gdzie przechowywać dziennik

Domyślnie dziennik jest artefaktem roboczym i nie jest zatwierdzany commitem. Przechowuj go jako `decisions.tsv` w katalogu roboczym lub jako `.audit/<task-slug>.tsv`, gdy równolegle trwa kilka prac, i nie dodawaj go do Git.

Zatwierdź go commitem tylko wtedy, gdy praca jest na tyle ambitna, że osoba przeprowadzająca przegląd potrzebuje tego śladu, aby zaufać wynikowi.

### Reguły

- Tylko dopisywanie. Błędna decyzja otrzymuje nowy wiersz, który ją zastępuje. Nigdy nie edytuj ani nie usuwaj historii.
- Preferuj dowody wytworzone przez skrypty zatwierdzone commitami zamiast jednorazowych dowodów tworzonych ręcznie (skill zasady **encode-lessons-in-structure**).

### Skontroluj dziennik względem zapisu rozmowy

Na końcu uruchomienia, przed przekazaniem wyniku, sprawdź, czy dziennik mówi prawdę. Przeczytaj zapis rozmowy tego uruchomienia w katalogu `agent-transcripts/` aktywnego obszaru roboczego (prompt systemowy wskazuje ścieżkę). Nie wyszukuj plików wzorcem w `~/.cursor/projects/*/`. Powoduje to odczyt niepowiązanych prywatnych czatów. Porównaj wiersze tego uruchomienia z tym, co rzeczywiście się wydarzyło. Każdy ich ciąg zaczyna się od jednego z wierszy `start` tego uruchomienia albo od pierwszego wiersza, jeśli to uruchomienie utworzyło dziennik, i kończy się na następnym wierszu `start` innego uruchomienia:

- Sprawdź, czy każdy wiersz odpowiada rzeczywistej decyzji lub działaniu.
- Sprawdź, czy dowód każdego wiersza prowadzi do istniejącego miejsca i pokazuje to, co twierdzi dany wiersz.
- Wybór drogi, zmiana kierunku lub porzucone podejście, które wpłynęły na pracę, ale nie zostały zapisane, są luką. Uzupełnij ją.

Poprawiaj dziennik, a nie opowieść. Audyt nigdy nie edytuje ani nie usuwa wiersza, nawet zmyślonego. Gdy wiersz nie zapisuje ani rzeczywistej decyzji, ani rzeczywistego działania albo jego twierdzenie lub dowód są błędne, dodaj wiersz zastępujący go opisem tego, co rzeczywiście się wydarzyło, wraz ze wskazaniem prowadzącym do istniejącego miejsca. Ten audyt nie sprawdza wierszy spoza ciągów tego uruchomienia. Jeśli praca tego uruchomienia pokazuje, że jeden z nich jest błędny, zastąp go tak jak każdą błędną decyzję.

### Przegląd śladu decyzji przez inny model

Przed przekazaniem wyniku uruchom subagenta na modelu innego dostawcy niż model, który wykonał pracę. Samodzielny przegląd nie jest jego zamiennikiem. Subagent czyta ślad audytowy i zapis rozmowy z uruchomienia, a następnie wskazuje to, na co użytkownik powinien zwrócić uwagę. Nie jest to ponowne wykonanie pracy, lecz przegląd w poszukiwaniu rzeczy nieoptymalnych lub ryzykownych. Dobierz poziom rozumowania każdego subagenta do zadania zgodnie z sekcją Subagents skilla **poteto-mode**.

- Decyzje zapisane ze słabymi dowodami lub bez dowodów.
- Kroki weryfikacji pominięte lub zadeklarowane bez dowodu w zapisie rozmowy.
- Wybory, które z perspektywy czasu wyglądają na ryzykowne (przedwczesne, rozszerzające zakres, maskujące objaw).
- Luki, które użytkownik przeoczyłby przy pobieżnym przejrzeniu.

Każda odpowiedź dotycząca uruchomienia, które utworzyło ślad decyzji, kończy się sekcją „Attention”. Zacznij od modelu osoby lub agenta przeprowadzającego przegląd w osobnym wierszu (`reviewed by <model>`), a następnie wymień każde zgłoszenie, wskazując konkretne wiersze lub momenty. „No flags” jest prawidłową wartością. Sama nazwa modelu nie jest.

### Przeglądanie śladu decyzji

Czytaj od góry do dołu, podążaj za wskazaniami dowodów i sprawdzaj wyrywkowo. GitHub wyświetla zatwierdzony commitem plik TSV jako tabelę. `column -s$'\t' -t decisions.tsv` wyświetla go w terminalu.

### Łączenie tego skilla z innymi

Inne skille kierują tutaj swój ślad audytowy zamiast wymyślać własny. Odwołuj się do niego po nazwie i pozwól mu określać format. Nie powtarzaj opisu kolumn.
