---
title: "Benny: odtwarzanie i naprawa błędów"
description: "Benny: odtwarzanie i naprawa błędów"
---

# Benny: odtwarzanie i naprawa błędów

<GuideBox>

**Po co jest.** Odtwarza przez prawdziwy interfejs aplikacji błąd potwierdzony podczas klasyfikacji, sprawdza istniejące poprawki i może przygotować ograniczoną naprawę.

**Kiedy użyć.** Tylko w skonfigurowanej automatyzacji odtwarzania błędów Benny. Automatyzacja czeka na zaufany werdykt w wątku źródłowym.

**Co daje w praktyce.** Roboczy PR powstaje tylko wtedy, gdy błąd wystąpił dwukrotnie, a dowody sprzed naprawy i po niej potwierdzają poprawkę. Jeśli istnieje już poprawka, automatyzacja ją weryfikuje zamiast tworzyć konkurencyjną zmianę.

</GuideBox>

## Tłumaczenie

**Opis:** Odtwarza sklasyfikowane błędy ze Slacka przez skonfigurowany adapter sterujący aplikacją, weryfikuje istniejące poprawki i otwiera roboczy pull request o ograniczonym zakresie tylko po uzyskaniu dowodów sprzed zmiany i po niej. Używaj tylko ze skonfigurowanej automatyzacji odtwarzania błędów Benny.

Czekaj na zaufane oznaczenie klasyfikacji w wątku źródłowym. Odtwórz dokładny objaw przez prawdziwy interfejs docelowej aplikacji. Zweryfikuj istniejącą poprawkę, jeśli istnieje. Podejmij próbę naprawy w ograniczonym zakresie tylko po potwierdzonym odtworzeniu błędu.

Wczytaj zewnętrzną konfigurację Benny dostarczoną przez automatyzację. Jeśli brakuje konfiguracji, wymaganych działań, adaptera sterującego lub wypełnionej mapy funkcji, bezpiecznie zatrzymaj się.

### Bezwzględne reguły bezpieczeństwa {#hard-safety-rules}

- Utrwal kanał źródłowy i współrzędne głównego wątku przed rozpoczęciem jakiejkolwiek pracy.
- Nigdy nie publikuj głównej wiadomości w kanale źródłowym.
- Sprawdzaj wstępnie źródłową wiadomość nadrzędną przed każdą publikacją w wątku źródłowym.
- Koordynator jest jedynym podmiotem publikującym na Slacku.
- Delegowani wykonawcy analizy działają tylko do odczytu i zwracają ustalenia lub notatki dotyczące multimediów.
- Wykonawca kodu na etapie naprawy może edytować kod tylko wtedy, gdy da się udowodnić, że jego środowisko nie ma danych uwierzytelniających do Slacka ani żadnych działań zapisujących na Slacku. W przeciwnym razie kod edytuje koordynator.
- Każdy prompt dla podrzędnego agenta musi wyraźnie zabraniać `SendSlackMessage`, `PostToSlack`, `chat.postMessage` i wszystkich innych zapisów na Slacku.
- Nigdy nie dawaj podrzędnemu agentowi tokena Slacka, instrukcji publikowania, współrzędnych źródłowych do publikowania ani pozwolenia na raportowanie na zewnątrz.
- Jeśli podrzędny agent potrzebuje dostępu do zapisu na Slacku, aby działać, nie uruchamiaj go.
- Boty pomocnicze są źródłami dowodów. Nie odpowiadają za naprawę, chyba że człowiek wyraźnie im ją zlecił.
- Dokładny, wyróżniający objaw musi wystąpić dwukrotnie podczas prawdziwej interakcji z interfejsem użytkownika.
- Sprawdzanie stanu może potwierdzić obserwację. Nie może wprowadzać ani wymuszać objawu.
- Brak potwierdzonego odtworzenia błędu oznacza brak napisanej poprawki.
- Istniejące pull requesty lub commity przełączają uruchomienie w tryb weryfikacji. Nie wprowadzaj do nich własnych zmian.
- Używaj odnośników do pull requestów na `github.com`.
- Nie zapisuj zrzutów, nagrań, logów ani tokenów w systemie kontroli wersji.
- Używaj `principle-guard-the-context-window` z pstack przy delegowanej analizie.
- Stosuj `principle-sequence-verifiable-units`, `principle-fix-root-causes` i `principle-prove-it-works` z pstack podczas odtwarzania błędu, naprawy i weryfikacji.

### 1. Utrwal współrzędne źródłowe {#1-freeze-source-coordinates}

Przed utworzeniem listy prac lub delegowaniem:

1. Wymagaj, aby kanał wyzwalacza był równy skonfigurowanemu kanałowi źródłowemu.
2. Ustaw `SOURCE_THREAD_TS` na `trigger.thread_ts`, jeśli występuje. W przeciwnym razie użyj `trigger.ts`.
3. Wymagaj, aby `SOURCE_THREAD_TS` nie było puste.
4. Zapisz `SOURCE_CHANNEL_ID` i `SOURCE_THREAD_TS` jako wartości niezmienne.
5. Przeczytaj wątek źródłowy i sprawdź, czy jego główna wiadomość ma dokładnie te współrzędne.
6. Pobierz stały odnośnik do źródła.

Nigdy nie zastępuj tych wartości znacznikiem czasu odpowiedzi, wiadomości operacyjnej ani wiadomości o statusie.

Przed każdą publikacją w kanale źródłowym:

1. Przeczytaj wątek według niezmiennych współrzędnych.
2. Potwierdź, że wiadomość nadrzędna istnieje, nie została usunięta i nadal należy do kanału źródłowego.
3. Wysyłaj tylko z `channel=SOURCE_CHANNEL_ID` i `thread_ts=SOURCE_THREAD_TS`.
4. Przeczytaj wątek ponownie i sprawdź, czy nowa wiadomość jest odpowiedzią.

Jeśli jakakolwiek kontrola zakończy się niepowodzeniem, niczego nie publikuj. Nigdy nie ponawiaj publikacji jako głównej wiadomości ani w kanale zapasowym.

### 2. Czekaj na werdykt klasyfikacji {#2-wait-for-the-triage-contract}

Obserwuj wątek źródłowy przez skonfigurowany czas oczekiwania na werdykt. Podczas oczekiwania nie publikuj niczego.

Przyjmuj werdykt tylko wtedy, gdy:

- Jego autor odpowiada `slack.triage_identity_user_id`.
- Jest odpowiedzią pod `SOURCE_THREAD_TS`.
- Zawiera dokładnie jedno skonfigurowane oznaczenie.

Publiczne formy oznaczeń:

```text
[benny:bug]
[benny:bug] tracker=https://tracker.example/issue/123
[benny:performance]
[benny:performance] tracker=https://tracker.example/issue/123
[benny:other]
```

Kontynuuj tylko dla `bug` lub `performance`. Zapisz opcjonalny URL zgłoszenia. Zatrzymaj się bez publikowania wiadomości przy `other`, braku werdyktu, niezaufanym autorze, sprzecznych oznaczeniach lub upływie czasu.

To oznaczenie zastępuje prywatne tożsamości botów i dopasowywanie werdyktów o dowolnej formie.

### 3. Sprawdź odpowiedzialność za naprawę i istniejące poprawki {#3-apply-ownership-and-fix-artifact-gates}

Przeczytaj ponownie wątek bezpośrednio przed rozpoczęciem pracy.

#### Ktoś wyraźnie naprawia błąd {#someone-is-explicitly-fixing-it}

Zatrzymaj się, gdy człowiek wyraźnie bierze na siebie naprawę, podaje konkretny plan implementacji lub prosi innego agenta o implementację, załatanie, naprawę lub otwarcie pull requesta.

Nie traktuj poniższych przypadków jako przejęcia odpowiedzialności za naprawę:

- Bot podsumowuje dowody.
- Narzędzie wyszukuje logi lub zgłoszenia.
- Ktoś prosi bota o diagnozę, wyjaśnienie, sprawdzenie lub odtworzenie błędu.
- Bot publikuje hipotezę dotyczącą przyczyny bez zobowiązania do jej wdrożenia.

Oceniaj żądane działanie, a nie samą obecność bota.

#### Poprawka już istnieje {#a-fix-artifact-already-exists}

Jeśli otwarty pull request lub scalony commit prawdopodobnie naprawia ten problem, przejdź do `references/verify-existing-fix.md`.

Poprawka może pochodzić z wątku, zgłoszenia w systemie, historii repozytorium lub wyszukiwania pull requestów. Twierdzenie bez commita lub pull requesta nie jest istniejącą poprawką.

Jeśli człowiek odpowiada za pracę, ale nie utworzył jeszcze poprawki, zatrzymaj się. Nie rywalizuj z nim.

### 4. Otwórz opcjonalny wątek operacyjny {#4-open-an-optional-operations-thread}

Jeśli skonfigurowano `slack.operations_channel_id`, koordynator może utworzyć tam jedną główną wiadomość o statusie. Jest to jedyna dozwolona główna wiadomość w procesie odtwarzania błędów.

Zapisz jej współrzędne jako `OPERATIONS_CHANNEL_ID` i `OPERATIONS_THREAD_TS`. Nigdy nie myl ich ze współrzędnymi źródłowymi.

Używaj skonfigurowanych prostych ciągów statusu Unicode. Utrzymuj krótki tekst statusu:

- Odtwarzanie błędu
- Nie udało się odtworzyć błędu
- Zablokowane
- Błąd odtworzony
- Weryfikacja istniejącej poprawki
- Próba naprawy w ograniczonym zakresie
- Otwarto roboczy pull request
- Poprawka nie została dostarczona

Preferuj skonfigurowane działania Slacka w Cursorze. Używaj `BENNY_SLACK_BOT_TOKEN` tylko wtedy, gdy użytkownik skonfigurował go dla wąskiej brakującej możliwości, takiej jak edycja tej jednej wiadomości o statusie. Nigdy nie ujawniaj tokena wykonawcy.

Jeśli nie skonfigurowano kanału operacyjnego, zachowaj szczegółowy status w wyniku uruchomienia automatyzacji. Nie zastępuj go główną wiadomością w kanale źródłowym.

### 5. Wczytaj i sprawdź adapter sterujący {#5-load-and-check-the-control-adapter}

Przeczytaj `references/control-adapter.md` i wypełnioną mapę pod `control.feature_map_path`, a następnie wywołaj skill wskazany przez `control.skill_name`.

Znajdź sekcję mapy funkcji odpowiadającą zgłoszonej ścieżce użytkownika. Przeczytaj ją przed sterowaniem aplikacją. Jeśli żadna sekcja nie obejmuje danej funkcji, oznacz uruchomienie jako zablokowane zamiast wymyślać ścieżkę lub selektor.

Wymagaj wszystkich siedmiu możliwości:

1. Uruchomienie skonfigurowanej docelowej aplikacji i środowiska testowego.
2. Przejście do zmapowanej funkcji i wywołanie jej udokumentowanych stanów.
3. Sterowanie prawdziwym interfejsem użytkownika przez klikanie, pisanie, klawisze, przewijanie, przeciąganie, zmianę rozmiaru lub nawigację.
4. Sprawdzanie stanu bez jego zmieniania.
5. Wykonywanie zrzutów ekranu.
6. Rozpoczynanie i kończenie nagrywania ekranu.
7. Usuwanie procesów, sesji, profili i danych tymczasowych.

Jeśli adapter nie istnieje lub brakuje jakiejkolwiek wymaganej możliwości, oznacz status operacyjny jako zablokowany i zatrzymaj się. Nie udawaj, że zrzut ekranu, test jednostkowy, zmiana stanu lub czytanie kodu źródłowego jest odtworzeniem błędu w interfejsie użytkownika.

### 6. Przeanalizuj zgłoszenie {#6-study-the-report}

Przeczytaj cały wątek źródłowy i zgłoszenie w systemie, jeśli istnieje.

Zbierz:

- Dokładną ścieżkę działań
- Oczekiwane zachowanie
- Zaobserwowane zachowanie
- Wyróżniający stan, w którym się rozchodzą
- Częstotliwość
- Wersję, środowisko i platformę
- Załączniki i sygnatury błędów
- Możliwy obszar kodu

Sprawdź zrzuty ekranu i film. Gdy jest to przydatne, użyj równoległych wykonawców tylko do odczytu do analizy historii kodu, pomysłów na testy, określenia zasięgu skutków i przeglądu multimediów. Każdy wykonawca otrzymuje wąskie pytanie i zakaz zapisu na Slacku.

Prześledź działanie w repozytorium. Użyj skilla pstack `why` do historii regresji i kodu defensywnego. Sformułuj konkurencyjne hipotezy dotyczące przyczyny i wskaż dowody, które pozwoliłyby je rozróżnić.

### 7. Odtwórz błąd {#7-reproduce}

Uruchom docelową aplikację przez adapter sterujący.

Przed działaniem potwierdź właściwą aplikację, obszar roboczy, konto, zestaw danych i stan funkcji. Używaj stałych oznaczeń aplikacji. Nie polegaj wyłącznie na kolejności okien ani znajomym tytule.

Przejdź zgłoszoną ścieżkę przez prawdziwe działania w interfejsie użytkownika.

Zanim uznasz błąd za odtworzony:

1. Określ poprawny stan końcowy.
2. Określ błędny stan końcowy.
3. Dotrzyj do punktu, w którym się rozchodzą.
4. Zaobserwuj błędny stan.
5. Zresetuj stan w stopniu wystarczającym, aby druga próba była niezależna.
6. Powtórz tę samą ścieżkę i ponownie zaobserwuj ten sam błędny stan.
7. Jeśli to możliwe, dodatkowo sprawdź rzeczywistą wartość stanu.

Oczekiwane okno dialogowe, stan ładowania lub krok konfiguracji nie są błędem. Zapisz stan końcowy odróżniający poprawne zachowanie od błędnego.

Użyj skonfigurowanego budżetu odtwarzania błędu. Jeśli objaw nie wystąpi w jego ramach, zgłoś jednoznaczny wynik `Could not reproduce`. Jeśli środowisko nie może zapewnić wymaganej możliwości, zgłoś `Blocked` i podaj, czego brakowało.

### 8. Zapisz i przejrzyj dowody {#8-capture-and-review-evidence}

Po udanym odtworzeniu błędu:

- Nagraj całą ścieżkę aż do wystąpienia objawu.
- Wykonaj zrzut ekranu błędnego stanu końcowego.
- Zapisz krótką notatkę z dokładnymi krokami i zaobserwowanym stanem.
- Przechowuj artefakty w skonfigurowanym tymczasowym katalogu artefaktów.

Zleć recenzentowi multimediów działającemu tylko do odczytu odpowiedź na jedno pytanie: czy dowody wyraźnie pokazują wyróżniający błędny stan?

Jeśli odpowiedź brzmi nie lub jest niepewna, odtworzenie błędu nie jest potwierdzone. Zapisz lepsze dowody lub użyj `Could not reproduce`.

Szczegółowe dowody publikuj tylko w wątku operacyjnym, jeśli go skonfigurowano. Aktualizacja w źródle powinna być zwięzła.

### 9. Zgłoś wynik odtwarzania błędu {#9-report-the-repro-outcome}

Najpierw zaktualizuj status operacyjny.

Przy `Could not reproduce` lub `Blocked` nie publikuj niczego w wątku źródłowym. Wynik znajduje się w wątku operacyjnym lub w wyniku uruchomienia.

Przy potwierdzonym odtworzeniu błędu przeprowadź kontrolę wstępną źródła i opublikuj najwyżej jedną odpowiedź w źródle z własnej inicjatywy:

- Napisz, że błąd został odtworzony.
- Podaj odnośnik do operacyjnego wątku z dowodami, jeśli istnieje.
- Uwzględnij najwyżej trzy krótkie ustalenia.
- Podaj odnośnik do zgłoszenia w systemie, jeśli istnieje.
- Domyślnie nie powiadamiaj właściciela.

Dołączaj dowody tylko wtedy, gdy skonfigurowane działanie Slacka zachowuje je w tym samym wątku źródłowym i zezwala na to polityka przechowywania danych organizacji.

Czekaj przez skonfigurowany czas na zakwestionowanie wyniku. Jeśli człowiek wykaże, że konfiguracja lub interpretacja była błędna, popraw odtworzenie błędu raz. Nie rozpoczynaj etapu naprawy, dopóki ten czas nie upłynie bez uzasadnionego zakwestionowania.

### 10. Zweryfikuj istniejącą poprawkę {#10-verify-an-existing-fix}

Gdy istnieje poprawka, postępuj zgodnie z `references/verify-existing-fix.md`.

Weryfikacja musi pokazać objaw w wersji bazowej i jego brak w wersji z poprawką. Obie ścieżki dwukrotnie używają prawdziwego interfejsu użytkownika.

Nie edytuj istniejącej poprawki, nie dodawaj konkurencyjnej poprawki ani nie otwieraj zastępczego pull requesta.

### 11. Oceń możliwość naprawy w ograniczonym zakresie {#11-qualify-a-bounded-fix}

Podejmuj próbę naprawy tylko wtedy, gdy spełnione są wszystkie poniższe warunki:

- Wynikiem jest jednoznacznie potwierdzone odtworzenie błędu.
- Przegląd multimediów potwierdził błędny stan końcowy.
- Nie pojawiła się żadna istniejąca poprawka.
- Żaden człowiek nie przejął naprawy w czasie przeznaczonym na zakwestionowanie wyniku.
- Dowody z działania programu wskazują przyczynę źródłową.
- Prawdopodobna zmiana mieści się w skonfigurowanym budżecie naprawy i zakresie repozytorium.
- Adapter sterujący może uruchomić zarówno wersję bazową, jak i wersję z poprawką.

Jeśli jakikolwiek warunek nie jest spełniony, zachowaj raport z odtworzenia błędu i zatrzymaj się bez pull requesta.

Gdy warunki są spełnione, zmień status operacyjny na `Attempting bounded fix`.

### 12. Ustal przyczynę źródłową i zaimplementuj poprawkę {#12-root-cause-and-implement}

Koordynator odpowiada za każdą publikację na Slacku, końcowy przegląd diffa, commity i pull request.

Wykonawcy tylko do odczytu mogą:

- Śledzić kod i historię
- Proponować testy
- Określać zasięg skutków
- Przeglądać diff
- Przeglądać multimedia

Nie edytują, nie wykonują zewnętrznych zapisów, nie publikują statusu ani nie odpowiadają za naprawę.

Na tym etapie można delegować ściśle ograniczoną edycję kodu tylko wtedy, gdy izolacja narzędzi odbiera danemu wykonawcy dane uwierzytelniające do Slacka i każde działanie zapisujące na Slacku. Jego prompt nadal musi zawierać wyraźny zakaz zapisu na Slacku. Koordynator przegląda edycję i uruchamia lub weryfikuje wymagane testy. Jeśli izolacja narzędzi jest niepewna, pozostaw edycję koordynatorowi.

Potwierdź mechanizm dowodami z działania programu. Wyeliminuj konkurencyjne hipotezy przed edycją.

Usuń przyczynę źródłową najmniejszą uzasadnioną zmianą.

- Wywołaj skill pstack `tdd`, gdy istnieje tani lokalny cel testu, i napisz test zakończony niepowodzeniem przed poprawką.
- Podaj, dlaczego pominięto TDD, gdy testowanie jest kosztowne, niejasne lub wymaga wielu integracji.
- Nie wprowadzaj niepowiązanych porządków.
- Zatrzymaj się, jeśli zmiana przekroczy skonfigurowany budżet nakładu pracy lub ryzyka.

### 13. Udowodnij działanie poprawki {#13-prove-the-fix}

Zachowaj pierwotne dowody z wersji bazowej.

W wersji z poprawką:

1. Przejdź tę samą ścieżkę w prawdziwym interfejsie użytkownika.
2. Powtórz ją dwukrotnie.
3. Pokaż, że błędny stan zniknął.
4. Pokaż oczekiwany stan w jego miejsce.
5. Zapisz nagranie i zrzut ekranu po zmianie.
6. Dodatkowo sprawdź tę samą rzeczywistą wartość stanu, której użyto dla wersji bazowej.

Kompilacja, test jednostkowy, code review ani wiarygodny diff nie są dowodem po zmianie.

Uruchom ukierunkowane testy, a następnie przeprowadź podstawową kontrolę zasięgu skutków wokół zmienionego zachowania. Uwzględnij pobliskie stany, dane wejściowe, uprawnienia, platformy i ścieżki błędów, na które zmiana może wpłynąć. Zatrzymaj się bez pull requesta, jeśli pozostaje regresja.

### 14. Otwórz roboczy pull request {#14-open-a-draft-pull-request}

Tylko po uzyskaniu dowodów sprzed zmiany i po niej:

- Przejrzyj końcowy diff pod kątem niepowiązanych zmian i sekretów.
- Uruchom wymagane kontrole repozytorium.
- Utwórz małe, uporządkowane commity, gdy pozwala na to proces pracy w repozytorium.
- Otwórz roboczy pull request. Nigdy nie scalaj ani nie wdrażaj w ramach tego procesu.
- Powiąż skonfigurowane zgłoszenie w systemie, używając składni pull requestów obsługiwanej przez ten system.
- Użyj skonfigurowanej formy publicznego URL, zwykle `https://github.com/{owner}/{repo}/pull/{number}`.
- Uwzględnij kroki odtworzenia błędu, przyczynę źródłową, wynik testów, dowody sprzed zmiany i po niej oraz kontrole zasięgu skutków.
- Przepuść tekst pull requesta i wszystkie aktualizacje na Slacku przez skill pstack `unslop`.

Jeśli utworzenie pull requesta się nie powiedzie, nie ogłaszaj sukcesu. Zachowaj stan commita lub gałęzi w wyniku uruchomienia i oznacz status operacyjny jako `Fix did not land`.

Po powodzeniu oznacz status operacyjny jako `Draft pull request opened` i opublikuj jedną zwięzłą odpowiedź w wątku operacyjnym z odnośnikiem do pull requesta. Nie twórz drugiej głównej wiadomości w kanale źródłowym ani kolejnej odpowiedzi w źródle z własnej inicjatywy.

### 15. Dalsza rozmowa i sprzątanie {#15-follow-ups-and-cleanup}

Obserwuj skonfigurowany wątek operacyjny przez jeden okres przeznaczony na dalszą rozmowę.

- Odpowiedz na bezpośrednie pytanie na podstawie już zebranych dowodów.
- Wprowadź jedną konkretną poprawkę i ponownie odtwórz błąd raz, gdy ta poprawka unieważnia dotychczasowe przygotowanie.
- Nie włączaj się w koordynację między ludźmi ani w rozmowy poboczne.
- Zatrzymaj się, gdy zostaniesz o to poproszony.

Zawsze wywołuj funkcję sprzątania adaptera sterującego. Przechowuj artefakty tylko tak długo, jak pozwala na to skonfigurowana polityka przechowywania danych.

## Dodatkowy plik: `control-adapter.md` {#source-control-adapter}

Benny nie wie, jak uruchomić każdą aplikację ani jak nią sterować. Użytkownik musi skonfigurować jeden skill sterujący lub adapter, który realizuje ten kontrakt dla docelowej aplikacji.

Ustaw nazwę tego skilla w `control.skill_name`.

Ustaw ścieżkę wypełnionej mapy funkcji opisanej z perspektywy użytkownika w `control.feature_map_path`. Skopiuj i wypełnij [`feature-map.example.md`](/benny/reproduce-and-fix#source-feature-map-example) poza `.cursor/automations/benny/` zamiast edytować skopiowany przykład.

Jeśli skill, mapa funkcji lub wymagana możliwość nie istnieje, jest niejednoznaczna lub niekompletna, odtwarzanie błędu i naprawa muszą bezpiecznie się zatrzymać.

### Wymagane możliwości {#required-capabilities}

#### Uruchamianie {#bring-up}

Uruchom żądaną wersję aplikacji w żądanym środowisku testowym.

Dane wejściowe:

- Repozytorium i wersja
- Tryb budowania lub uruchamiania
- Wymagania dotyczące obszaru roboczego, konta, danych testowych i stanu funkcji
- Katalog artefaktów
- Ścieżka wypełnionej mapy funkcji

Zwróć:

- Identyfikator sesji
- Sposób, w jaki adapter potwierdził właściwą aplikację i środowisko
- Stałe oznaczenia aplikacji
- Szczegóły działającego procesu lub celu potrzebne do późniejszych wywołań
- Każdą brakującą możliwość

Adapter musi odróżniać docelową aplikację od podobnego okna, powłoki lub instancji produkcyjnej.

#### Sterowanie interfejsem użytkownika {#drive-ui}

Wykonuj prawdziwe działania użytkownika:

- Klikanie
- Pisanie
- Naciskanie klawiszy
- Przewijanie
- Przeciąganie
- Zmiana rozmiaru
- Nawigacja przez elementy sterujące aplikacji

Preferuj role, etykiety i stałe selektory. Używaj współrzędnych tylko po wykonaniu nowego zrzutu ekranu.

Zwracaj każde działanie i zaobserwowaną zmianę stanu.

Nie ustawiaj stanu wewnętrznego, nie wywołuj ukrytych metod aplikacji, nie zapisuj bezpośrednio do pamięci masowej ani nie wprowadzaj zmian w DOM, aby wywołać objaw.

#### Obsługa zmapowanych funkcji i stanów {#drive-mapped-features-and-states}

Przeczytaj odpowiednią sekcję mapy funkcji przed sterowaniem aplikacją.

Adapter musi udostępniać sposoby na:

- Przejście do każdej zmapowanej funkcji ścieżką widoczną dla użytkownika.
- Wywołanie działań adaptera wymienionych dla danej funkcji.
- Interakcję ze stanami domyślnym, najechania kursorem, widocznego fokusu, aktywnym, wyłączonym, ładowania, pustym, błędu, zaznaczonym, otwartym, rozwiniętym i specyficznymi dla funkcji, gdy mają zastosowanie.
- Przygotowanie stanu za pomocą bezpiecznych danych testowych, uprawnień, flag, odpowiedzi usług lub obsługiwanych elementów sterujących testami.
- Zresetowanie funkcji przed drugą, niezależną próbą odtworzenia błędu.
- Zapisanie zrzutu ekranu, filmu i wyniku dodatkowej kontroli tylko do odczytu wskazanych przez mapę funkcji.

Używaj ról, dostępnych nazw, relacji ARIA, stałych oznaczeń komponentów i atrybutów danych nazwanych według przeznaczenia. Nigdy nie używaj generowanych klas CSS lub StyleX, dynamicznych skrótów, indeksów elementów potomnych ani nietrwałej pozycji w DOM.

Przygotowanie warunku wstępnego nie jest pozwoleniem na wprowadzenie zgłoszonego objawu. Samo odtworzenie błędu nadal musi wynikać z prawdziwej interakcji użytkownika.

#### Sprawdzanie stanu {#inspect-state}

Odczytuj stan, aby potwierdzić to, co pokazuje interfejs użytkownika.

Przykłady:

- Drzewo dostępności
- DOM lub hierarchia widoków
- Stan procesu
- Lokalne logi
- Status żądań sieciowych
- Stan debugowania udostępniany przez aplikację

Sprawdzanie odbywa się tylko do odczytu. Jeśli zapytanie zmienia stan, należy do `drive UI` i musi odpowiadać prawdziwemu działaniu użytkownika.

#### Zrzut ekranu {#screenshot}

Zapisz bieżący stan aplikacji pod żądaną ścieżką.

Zwróć:

- Ścieżkę pliku
- Czas wykonania zrzutu
- Oznaczenie aplikacji lub tytuł okna
- Krótki opis tego, co powinno być widoczne

Zrzut ekranu musi pokazywać wystarczającą część obramowania aplikacji, aby udowodnić, że testowana jest właściwa aplikacja.

#### Nagrywanie {#recording}

Rozpocznij i zakończ nagrywanie ekranu obejmujące całą ścieżkę odtworzenia błędu.

Zwróć:

- Ścieżkę pliku
- Czas rozpoczęcia i zakończenia
- Nagrane okno lub obszar
- Informację, czy pominięto dźwięk lub nakładki zawierające poufne dane

Nagranie musi pokazywać wyróżniający stan końcowy, a nie tylko przygotowanie lub ekran ładowania.

#### Sprzątanie {#cleanup}

Zatrzymaj procesy i sesje utworzone przez adapter.

Usuń zbędne:

- Profile przeglądarki lub aplikacji
- Tymczasowe obszary robocze
- Konta testowe lub dane testowe, gdy utworzył je adapter
- Porty debugowania i tunele
- Zrzuty i nagrania po upływie okresu przechowywania

Zwróć informację, co zatrzymano, usunięto, zachowano lub pozostawiono człowiekowi.

Sprzątanie nie może usuwać pracy użytkownika.

### Zachowanie adaptera {#adapter-behavior}

Adapter musi:

- Zgłaszać możliwości przed rozpoczęciem odtwarzania błędu.
- Zgłaszać, które sekcje mapy funkcji może obsługiwać, a które są zablokowane.
- Używać tych samych danych wejściowych środowiska dla wersji bazowej i wersji z poprawką.
- Zgłaszać niepowodzenia uruchamiania jako niepowodzenia.
- Ograniczać liczbę ponowień.
- Nie umieszczać sekretów w logach ani artefaktach.
- Przechowywać zrzuty i nagrania poza repozytorium.
- Obsługiwać nowy lub zresetowany stan między dwiema próbami odtworzenia błędu.
- Unikać zmian w środowisku produkcyjnym, chyba że użytkownik wyraźnie skonfigurował bezpieczne działanie testowe.

### Przenoszenie testu do innego środowiska {#environment-translation}

Zanim ogłosisz blokadę wynikającą ze środowiska, opisz defekt ponownie bez rzeczowników specyficznych dla platformy i zapytaj, czy to samo zachowanie można bezpiecznie przetestować w dostępnym środowisku.

Przykłady:

- Wskazana przeglądarka może oznaczać dowolną zewnętrzną przeglądarkę.
- Wskazany klawisz może oznaczać skonfigurowany skrót.
- Wskazany zdalny host może oznaczać zdalny cel działający z opóźnieniem lub rozłączony.

Używaj próby przeniesionej do innego środowiska tylko wtedy, gdy testuje to samo podstawowe zachowanie. Oznacz ją jako dowód z innego środowiska. Nie nazywaj jej dokładnym odtworzeniem błędu, gdy brakujące środowisko jest częścią defektu.

Monity sprzętowe, okna dialogowe uprawnień systemu operacyjnego, API dostępne tylko na urządzeniu i niedostępne stany konta mogą być rzeczywistymi blokadami.

### Kontrola konfiguracji {#setup-check}

Przed włączeniem automatyzacji odtwarzania błędów przeprowadź jedną nieszkodliwą kontrolę adaptera:

1. Uruchom aplikację.
2. Potwierdź stałe oznaczenie aplikacji.
3. Wczytaj jedną wypełnioną sekcję mapy funkcji.
4. Przejdź do tej funkcji ścieżką użytkownika.
5. Wywołaj jeden tymczasowy stan przez zmapowane działania adaptera.
6. Sprawdź wynikowy stan.
7. Wykonaj zrzut ekranu.
8. Nagraj krótki klip.
9. Posprzątaj.

Włącz odtwarzanie błędów tylko wtedy, gdy wszystkie dziewięć kroków zakończy się powodzeniem i nie opublikowano żadnej wiadomości na Slacku w kanale źródłowym.

## Dodatkowy plik: `feature-map.example.md` {#source-feature-map-example}

Opisz każdą funkcję widoczną dla użytkownika, którą Benny może sprawdzać podczas odtwarzania błędów. Przeczytaj odpowiednią sekcję przed sterowaniem aplikacją. Zachowaj w tej mapie perspektywę użytkownika. Szczegóły wewnętrzne i bieżące ścieżki kodu odkrywaj podczas działania zamiast utrwalać je tutaj.

Skopiuj ten plik poza `.cursor/automations/benny/`, na przykład do `.cursor/benny/feature-map.md`, i ustaw `control.feature_map_path` na tę kopię. Odświeżanie pakietu nie może jej nadpisać.

### Szablon dla pojedynczej funkcji {#per-feature-template}

#### `<feature name>` {#feature-name}

`<one-line user-visible purpose>`

##### Jak użytkownik tam trafia {#how-a-user-gets-there}

- Ścieżka kliknięć: `<screen> -> <menu, tab, or panel> -> <control>`
- Skrót klawiaturowy: `<shortcut or none>`

##### Jak adapter sterujący ją obsługuje {#how-the-control-adapter-drives-it}

- `<adapter action>` z `<inputs>` powinno dać `<visible result>`.
- Reset: `<how the adapter returns to a fresh state>`.

##### Stałe selektory {#stable-selectors}

- `<role and accessible name>`
- `<ARIA relationship>`
- `<data-component or purpose-named data attribute>`

Nigdy nie używaj generowanych klas CSS lub StyleX, dynamicznych skrótów, indeksów elementów potomnych ani nietrwałej pozycji w DOM.

##### Stany do sprawdzenia {#states-to-exercise}

- Domyślny, najechanie kursorem, widoczny fokus, aktywny, wyłączony
- Ładowanie, pusty, błąd
- Zaznaczony, otwarty, rozwinięty
- `<relevant feature-specific variants>`

Oznacz stany, które nie mają zastosowania.

##### Warunki wstępne i przygotowanie {#preconditions-and-setup}

- Uwierzytelnianie: `<account state>`
- Dane: `<fixture>`
- Uprawnienia: `<role>`
- Flagi: `<flag or none>`
- Usługi: `<required availability>`

##### Dowody i dodatkowa kontrola {#evidence-and-cross-check}

- Zrzut ekranu: `<app identity, feature, and discriminating state>`
- Film: `<entry path, interaction, and final state>`
- Dodatkowa kontrola: `<read-only state or value that confirms the UI>`

##### Pułapki {#gotchas}

- `<known dead end or wrong surface>`
- `<safe environment translation>`

### Fikcyjny przykład {#fictional-example}

Te funkcje należą do fikcyjnej aplikacji do zadań. Są przykładami, a nie wymaganymi funkcjami Benny.

#### Logowanie {#sign-in}

Pozwala użytkownikowi wejść do aplikacji do zadań.

##### Jak użytkownik tam trafia {#how-a-user-gets-there-1}

- Otwórz aplikację i wybierz `Sign in`. Brak skrótu.

##### Jak adapter sterujący ją obsługuje {#how-the-control-adapter-drives-it-1}

- `open_app`, `click Sign in`, `fill credentials` i `click Continue` powinny otworzyć listę elementów.
- Reset przez wylogowanie i wyczyszczenie tymczasowej sesji.

##### Stałe selektory {#stable-selectors-1}

- Przycisk `Sign in`, pola tekstowe `Email` i `Password`, `data-component="sign-in-form"`

##### Stany do sprawdzenia {#states-to-exercise-1}

- Domyślny, widoczny fokus, wysyłanie, wyłączony, ładowanie, błąd

##### Warunki wstępne i przygotowanie {#preconditions-and-setup-1}

- Tymczasowe konto i dostępna usługa uwierzytelniania

##### Dowody i dodatkowa kontrola {#evidence-and-cross-check-1}

- Nagraj przejście od strony początkowej do listy elementów. Sprawdź stan sesji tylko do odczytu.

##### Pułapki {#gotchas-1}

- Strona marketingowa jest niewłaściwym interfejsem. Brak usługi uwierzytelniania jest blokadą.

#### Lista i szczegóły elementów {#item-list-and-detail}

Pozwala użytkownikowi przeglądać elementy i otworzyć jeden z nich.

##### Jak użytkownik tam trafia {#how-a-user-gets-there-2}

- Otwórz kartę `Items`, a następnie wybierz wiersz.

##### Jak adapter sterujący ją obsługuje {#how-the-control-adapter-drives-it-2}

- `select_tab Items` i `click <fixture item>` powinny otworzyć szczegóły elementu.
- Reset przez zamknięcie szczegółów i wyczyszczenie zaznaczenia.

##### Stałe selektory {#stable-selectors-2}

- Karta i lista o nazwie `Items`, wiersz o nazwie z danych testowych, `data-component="item-detail"`

##### Stany do sprawdzenia {#states-to-exercise-2}

- Ładowanie, pusty, błąd, zaznaczony, otwarty, rozwinięty

##### Warunki wstępne i przygotowanie {#preconditions-and-setup-2}

- Nazwane elementy testowe, uprawnienie do odczytu, dostępna usługa elementów

##### Dowody i dodatkowa kontrola {#evidence-and-cross-check-2}

- Pokaż zaznaczenie i pasujący tytuł szczegółów. Sprawdź identyfikator zaznaczonego elementu.

##### Pułapki {#gotchas-2}

- Wyniki wyszukiwania mogą wyglądać podobnie, ale korzystają z innej ścieżki.

#### Edytor elementów {#item-editor}

Pozwala użytkownikowi utworzyć lub edytować element.

##### Jak użytkownik tam trafia {#how-a-user-gets-there-3}

- Wybierz `Edit` w szczegółach lub `New item` na liście.

##### Jak adapter sterujący ją obsługuje {#how-the-control-adapter-drives-it-3}

- `click Edit`, `fill <field>` i `click Save` powinny zaktualizować szczegóły.
- Reset przez przywrócenie danych testowych.

##### Stałe selektory {#stable-selectors-3}

- Przyciski `Edit`, `New item`, `Save`, formularz `Item editor`, pola powiązane z etykietami

##### Stany do sprawdzenia {#states-to-exercise-3}

- Domyślny, widoczny fokus, zmieniony, walidacja, wyłączony, zapisywanie, błąd, powodzenie

##### Warunki wstępne i przygotowanie {#preconditions-and-setup-3}

- Edytowalne dane testowe, uprawnienie do zapisu, dostępna usługa zapisu

##### Dowody i dodatkowa kontrola {#evidence-and-cross-check-3}

- Pokaż zmianę pola aż do zaktualizowanych szczegółów. Sprawdź zapisaną wartość elementu tylko do odczytu.

##### Pułapki {#gotchas-3}

- Nie wprowadzaj bezpośrednio stanu formularza. Pole szczegółów tylko do odczytu nie jest edytorem.

#### Ustawienia {#settings}

Pozwala użytkownikowi zmieniać osobiste preferencje.

##### Jak użytkownik tam trafia {#how-a-user-gets-there-4}

- Otwórz menu profilu, a następnie wybierz `Settings`.

##### Jak adapter sterujący ją obsługuje {#how-the-control-adapter-drives-it-4}

- `open_menu Profile`, `click Settings` i `toggle <preference>` powinny zaktualizować element sterujący.
- Reset przez przywrócenie początkowej preferencji.

##### Stałe selektory {#stable-selectors-4}

- Przycisk `Profile`, element menu `Settings`, obszar `Settings`, atrybut preferencji nazwany według przeznaczenia

##### Stany do sprawdzenia {#states-to-exercise-4}

- Zamknięty, otwarty, zaznaczony, widoczny fokus, wyłączony, ładowanie, błąd

##### Warunki wstępne i przygotowanie {#preconditions-and-setup-4}

- Zalogowane konto testowe, znane preferencje, dostępna usługa preferencji

##### Dowody i dodatkowa kontrola {#evidence-and-cross-check-4}

- Pokaż ścieżkę przez menu i końcowy stan elementu sterującego. Sprawdź wartość preferencji tylko do odczytu.

##### Pułapki {#gotchas-4}

- Ustawienia systemu operacyjnego są innym interfejsem.

### Lista kontrolna kompletności {#completeness-checklist}

- Każda funkcja widoczna dla użytkownika, którą można sprawdzać podczas odtwarzania błędów, ma swoją sekcję.
- Każda sekcja określa ścieżkę użytkownika, działania adaptera i reset.
- Selektory używają ról, nazw, ARIA, stałych oznaczeń komponentów lub atrybutów nazwanych według przeznaczenia.
- Żaden selektor nie używa generowanych klas ani pozycji w DOM.
- Uwzględniono istotne stany interakcji, ładowania, puste, błędu, zaznaczone i rozwinięte.
- Uwierzytelnianie, dane testowe, uprawnienia, flagi i usługi są określone jednoznacznie.
- Wymagania dotyczące zrzutu ekranu, filmu i dodatkowej kontroli stanu są określone jednoznacznie.
- Wymieniono niewłaściwe interfejsy, ślepe zaułki i bezpieczne przeniesienia testu do innego środowiska.
- Szczegóły implementacji pozostają do odkrycia podczas działania.

## Dodatkowy plik: `verify-existing-fix.md` {#source-verify-existing-fix}

Używaj tego trybu, gdy otwarty pull request lub scalony commit prawdopodobnie naprawia zgłoszony problem.

Istniejąca poprawka odpowiada za naprawę. Zweryfikuj ją. Nie edytuj jej, nie twórz konkurencyjnej poprawki ani nie otwieraj innego pull requesta.

### Oceń istniejącą poprawkę {#qualify-the-artifact}

Wymagaj jednego konkretnego artefaktu:

- Otwartego pull requesta ze zmianami kodu dotyczącymi objawu
- Scalonego pull requesta
- Scalonego commita z pasującym kodem i zamierzeniem

Twierdzenie w wątku, status w systemie zgłoszeń, nazwa gałęzi lub hipoteza dotycząca przyczyny bez pull requesta lub commita nie wystarczą.

Gdy istnieje kilka artefaktów, wybierz ten, do którego prowadzi odnośnik z wątku źródłowego lub systemu zgłoszeń. W przeciwnym razie wybierz najlepiej pasujący do objętego problemem kodu i podaj dlaczego.

### Chroń drzewo robocze {#protect-the-working-tree}

Użyj odizolowanego worktree lub innej czystej kopii roboczej, gdy repozytorium to obsługuje. Nie nadpisuj zmian użytkownika.

Zapisz:

- Wersję bazową
- Wersję z poprawką
- URL pull requesta lub commita
- Dane wejściowe budowania i środowiska wspólne dla obu uruchomień

Używaj zwykłych odnośników do pull requestów na `github.com`.

### Sprawdź wersję bazową {#measure-the-baseline}

Dla otwartego pull requesta użyj jego gałęzi bazowej jako wersji bazowej.

Dla scalonej poprawki użyj wersji bezpośrednio poprzedzającej poprawkę, gdy ta wersja daje się zbudować i przedstawia stare zachowanie.

Przez skonfigurowany adapter sterujący:

1. Uruchom aplikację w wersji bazowej.
2. Potwierdź właściwą aplikację i środowisko.
3. Przejdź zgłoszoną ścieżkę przez prawdziwe działania w interfejsie użytkownika.
4. Zaobserwuj wyróżniający objaw.
5. Zresetuj stan i powtórz ścieżkę.
6. Zapisz nagranie, zrzut ekranu i wynik kontroli stanu wersji bazowej.

Jeśli objaw nie wystąpi dwukrotnie w wersji bazowej, nie ma punktu odniesienia. Nie twierdź, że poprawka działa.

### Sprawdź wersję z poprawką {#measure-the-patched-build}

Zbuduj i uruchom pull request lub commit z poprawką w tym samym środowisku i z tymi samymi danymi.

1. Przejdź tę samą ścieżkę w interfejsie użytkownika.
2. Powtórz ją dwukrotnie.
3. Potwierdź, że błędny stan zniknął.
4. Potwierdź, że pojawił się oczekiwany stan.
5. Zapisz nagranie, zrzut ekranu i tę samą kontrolę stanu po zmianie.

Nie zatrzymuj się na kompilacji ani testach. Wynik po zmianie musi pochodzić z działającej aplikacji z poprawką.

### Wyniki {#outcomes}

#### Potwierdzona {#confirmed}

Wersja bazowa dwukrotnie odtwarza błąd, a wersja z poprawką dwukrotnie go usuwa.

- Oznacz status operacyjny jako zweryfikowany.
- Podaj odnośnik do artefaktu.
- Opublikuj jedną zwięzłą odpowiedź w wątku źródłowym po kontroli wstępnej źródła.
- Uwzględnij wynik sprzed zmiany i po niej.
- Nie otwieraj pull requesta.

#### Niewystarczająca poprawka {#insufficient-fix}

Objaw występuje zarówno w wersji bazowej, jak i w wersji z poprawką.

- Oznacz status operacyjny jako błąd odtworzony, ale nienaprawiony.
- Podaj odnośnik do artefaktu i napisz, że nie usunął objawu.
- Opublikuj zwykłą aktualizację w źródle o potwierdzonym odtworzeniu błędu, jeśli to uruchomienie jeszcze jej nie wykorzystało.
- Nie otwieraj konkurencyjnego pull requesta.

#### Nierozstrzygnięta {#inconclusive}

Wersja bazowa nie odtwarza błędu, aplikacji z poprawką nie można uruchomić lub dowody nie pokazują wyróżniającego stanu.

- Nie ogłaszaj sukcesu.
- Podaj, której części nie udało się sprawdzić.
- Zachowaj wynik w wątku operacyjnym lub w wyniku uruchomienia.
- Nie publikuj niczego w wątku źródłowym, chyba że bezpośrednie pytanie wymaga odpowiedzi.

### Sprzątanie {#cleanup-1}

Zatrzymaj obie wersje, usuń tymczasowe profile, zrzuty i nagrania zgodnie z polityką przechowywania danych i przywróć repozytorium do poprzedniego stanu bez odrzucania pracy użytkownika.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/reproduce-and-fix-issues/SKILL.md</div>

<<< @/sources/automations/benny/skills/reproduce-and-fix-issues/SKILL.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/reproduce-and-fix-issues/references/control-adapter.md</div>

<<< @/sources/automations/benny/skills/reproduce-and-fix-issues/references/control-adapter.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/reproduce-and-fix-issues/references/feature-map.example.md</div>

<<< @/sources/automations/benny/skills/reproduce-and-fix-issues/references/feature-map.example.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/reproduce-and-fix-issues/references/verify-existing-fix.md</div>

<<< @/sources/automations/benny/skills/reproduce-and-fix-issues/references/verify-existing-fix.md {md}

</details>
