---
title: "create-verification-skill"
description: "Skill narzędziowy create-verification-skill z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# create-verification-skill

<span class="doc-tag">Skill narzędziowy · <code>create-verification-skill</code></span>

<GuideBox>

**Po co jest ten skill.** Tworzy dla konkretnego projektu skill, który uruchamia rzeczywistą aplikację, obsługuje ją tak jak użytkownik i zbiera dowody jej działania.

**Kiedy go użyć.** Gdy projekt nie ma zautomatyzowanego sposobu sprawdzania UI, CLI lub usługi. Działa niezależnie od języka, frameworka i platformy. Wywołaj go poleceniem `/create-verification-skill`.

**Co daje w praktyce.** Skill w katalogu `.cursor/skills/verify-<app>/` wraz z mapą funkcji aplikacji. Zanim agent go przekaże, wykonuje całą instrukcję od uruchomienia do sprzątania.


**Dlaczego i jaki jest koszt.** Jak włączyć skill weryfikacyjny w pakiet dowodowy pull requesta pokazuje [Przegląd dowodów zamiast przeglądu kodu](/quality/evidence-review#sciezka-4-przeglad-dowodow).

</GuideBox>

## Tłumaczenie

**Opis:** Wygeneruj lokalny dla projektu skill weryfikacyjny, który steruje aplikacją tak jak użytkownik, niezależnie od języka, frameworka i platformy. Używaj dla `/create-verification-skill`, „utwórz skill sterujący dla tego repozytorium” lub gdy projekt nie ma zautomatyzowanego sposobu udowadniania zachowania UI, CLI lub usługi.

Każdy poważny projekt potrzebuje zautomatyzowanego sposobu sterowania rzeczywistą aplikacją i udowadniania jej zachowania: uruchomienia jej, użycia funkcji tak jak zrobiłby to użytkownik i zebrania dowodów. Ten skill generuje taki sposób jako lokalny dla projektu skill (`.cursor/skills/verify-<app>/`) dostosowany do repozytorium. Wynik generatora piszesz dla następnego agenta, a nie dla człowieka: przeczyta go bez przygotowania, w trakcie zadania, agent, który nigdy nie widział tej aplikacji.

### 1. Zbadaj repozytorium, nie użytkownika {#1-interview-the-repo-not-the-user}

Odpowiedz na poniższe pytania na podstawie bazy kodu i pytaj użytkownika tylko o to, czego nie możesz zaobserwować:

- **Interfejs:** z czym użytkownik faktycznie ma styczność? Z UI webowym, CLI/TUI, aplikacją desktopową, API, aplikacją mobilną czy biblioteką? Repozytorium może mieć kilka interfejsów; wybierz główny i odnotuj pozostałe.
- **Uruchamianie:** jak aplikacja uruchamia się lokalnie? Preferuj udokumentowane polecenie deweloperskie samego repozytorium (skrypty pakietów, Makefile, szybki start w README). Odnotuj porty, zmienne środowiskowe, dane początkowe i uwierzytelnianie.
- **Sterowanie:** jak agent może programowo wchodzić z nią w interakcję? Najpierw istniejące środowiska sterujące: testy Playwright/Cypress, skrypty expect, narzędzia pomocnicze PTY, punkty końcowe dostępne przez curl, port debugowania. Dopiero potem wybierz ogólny sposób: przeglądarkę/CDP dla aplikacji webowych i Electron, środowisko tmux/PTY dla CLI/TUI, zwykłe HTTP dla usług.
- **Obserwacja:** jakie dowody można zebrać? Zrzuty ekranu, zapisy terminala, treści odpowiedzi, logi, kody zakończenia, stan bazy danych.
- **Izolacja:** czy dwie instancje mogą działać równolegle (porty, katalogi danych, profile)? Jeśli nie, napisz o tym w wygenerowanym skillu: odmowa jednoczesnego sterowania współdzieloną instancją jest lepsza niż uszkodzenie sesji użytkownika.

Jeśli pobrany kod nie buduje się lub nie uruchamia w obecnym stanie, przed generowaniem najpierw to napraw (albo dokładnie zgłoś problem); skill napisany dla niedziałającej podstawy uczy błędnych kroków. Gdy nieistotny brakujący zasób blokuje uruchomienie (katalog statyczny, którego API nigdy nie udostępnia, przykładowa konfiguracja), wygenerowany skill może go utworzyć, wyraźnie oznaczając jako element pomocniczy weryfikacji, i usunąć podczas sprzątania.

### 2. Wygeneruj skill {#2-generate-the-skill}

Napisz `.cursor/skills/verify-<app>/SKILL.md` z frontmatterem YAML (`name: verify-<app>` oraz `description`, który wskazuje aplikację, interfejs i sytuacje, w których należy po niego sięgnąć; bez frontmattera skill nigdy się nie zarejestruje) oraz poniższymi sekcjami, z których każda opiera się na tym, co faktycznie wykazało badanie (bez pozostawionych miejsc do uzupełnienia):

- **Launch:** dokładne polecenie uruchamiające aplikację do weryfikacji oraz sposób rozpoznania, że jest gotowa (wiersz logu, znak zachęty). Uruchomienie musi doprowadzić do stanu używalności z pustego katalogu danych, z uwzględnieniem wszelkich migracji i danych początkowych. Gotowość oznacza używalność, a nie tylko to, że proces odpowiada. Kontrola stanu bazy danych może zakończyć się powodzeniem, gdy jej skrypty inicjalizacyjne nadal działają. Uwzględnij zamykanie. W przypadku krótkotrwałego CLI lub TUI nie ma serwera do utrzymywania przy życiu: uruchomienie oznacza jednorazowe zbudowanie pliku wykonywalnego (lub zainstalowanie zależności), a następnie rozpoczęcie każdego sterowania we własnej, odizolowanej sesji PTY lub tmux.
- **Doctor:** jedna kontrola tylko do odczytu, która odpowiada na pytanie „czy warto sterować tą instancją?”: proces działa, wersja lub kompilacja jest właściwa, port należy do nas, uwierzytelnianie jest prawidłowe. Agent uruchamia ją jako pierwszą zawsze, gdy coś wygląda nieprawidłowo.
- **Drive:** sposób korzystania ze środowiska sterującego z rzeczywistymi selektorami i poleceniami z tego repozytorium, a nie przykładami. Preferuj stabilne punkty zaczepienia (etykiety ARIA, atrybuty data, ciągi znaków zachęty, ścieżki tras) zamiast współrzędnych i kolejności przechodzenia klawiszem Tab.
- **Evidence:** co zebrać jako dowód i gdzie to zapisać. Określ standardy dowodzenia: przechodź rzeczywistą ścieżką użytkownika, a nie przez wewnętrzne metody ustawiające ani punkty końcowe przeznaczone tylko do testów; rejestruj działanie i wynikowy stan, a nie tylko końcowy ekran; weryfikuj skutki uboczne (zapisane pliki, wstawione wiersze, wysłane wiadomości) obok tego, co widoczne; używaj atrap tylko tam, gdzie granica produkcyjna już izoluje system zewnętrzny. Gdy bezpieczną ścieżką jest uruchomienie próbne lub tryb testowy, zweryfikuj przez obserwację (pliki, sieć, referencje Git), co faktycznie pomija, zamiast ufać jego nazwie: niektóre uruchomienia próbne nadal korzystają z sieci lub otwierają przeglądarkę.
- **Cleanup:** jak zamknąć instancje utworzone podczas uruchomienia. Nigdy nie kończ procesów według nazwy procesu; kończ to, co uruchomiono. Sprzątanie usuwa instancje i stan tymczasowy, nigdy dowody: artefakty dowodowe przetrwają zamknięcie w miejscu wskazanym przez skill.
- **Helpers:** każdy skrypt dostarczany ze skillem jest wykonywalny, a sposób jego wywołania jest pokazany w treści skilla. Narzędzie pomocnicze, którego działanie czytelnik musi odtworzyć metodą inżynierii wstecznej, nie jest pomocą.

### 3. Utwórz początkową mapę funkcji {#3-seed-the-feature-map}

Utwórz `.cursor/skills/verify-<app>/features/README.md` oraz po jednym pliku dla każdej funkcji dostępnej dla użytkownika, którą potrafisz zidentyfikować (na początek wybierz 3–5 najważniejszych na podstawie tras, poleceń, menu lub dokumentacji). Zachowaj postać z [`references/feature-map-example/`](/skills/create-verification-skill), z indeksem README i jednym plikiem na funkcję. Każdy plik odpowiada z punktu widzenia użytkownika: czym jest funkcja, jak do niej dotrzeć, jak sterować nią za pomocą środowiska sterującego i jaki obserwowalny stan końcowy dowodzi, że działa. Cztery nagłówki H2 to `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>` i `Gotchas`. Jeśli w danych początkowych brakuje warunku wstępnego potrzebnego do przejścia ścieżki, ścieżka zgłasza niepowodzenie, a przyczyna trafia do sekcji `Gotchas` tej funkcji. Nigdy nie osłabiaj ścieżki, aby zakończyła się powodzeniem. Mapa jest utrzymywanym źródłem weryfikacji w repozytorium; dowód, który korzysta z jednego wygodnego punktu wejścia, jest niepełny, gdy mapa wymienia inne.

### 4. Udowodnij działanie wygenerowanego skilla przed przekazaniem go {#4-prove-the-generated-skill-before-handing-it-over}

Wykonaj raz jego własne instrukcje od początku do końca: uruchom aplikację, przeprowadź kontrolę diagnostyczną, użyj JEDNEJ funkcji z mapy (jedna wystarczy; mapa istnieje po to, aby późniejsze uruchomienia mogły objąć pozostałe), zbierz dowody i posprzątaj. Po sprzątaniu potwierdź, że dowody nadal istnieją we wskazanym miejscu: sprzątanie, które usuwa dowody, oznacza niepowodzenie tego kroku. Napraw to, co nie działa, i uruchamiaj wygenerowane sprzątanie także po każdej nieudanej iteracji, aby nieudane próby nie pozostawiały procesów i zajętych portów. Wygenerowany skill, którego nigdy nie wykonano, jest projektem, a nie gotowym rezultatem. Jeśli udowodniono jego działanie w środowisku zastępującym rzeczywisty cel (kontener zamiast nowej maszyny wirtualnej, lokalny stos zamiast zdalnego), wymień każdy krok konfiguracji wykonany przez środowisko zastępcze, którego cel nie wykona. Te kroki pozostają niezweryfikowane, dopóki nie obejmie ich uruchomienie na rzeczywistym celu.

### 5. Zaproponuj pętlę utrzymania {#5-offer-the-maintenance-loop}

Wskaż użytkownikowi `/maintain-verification-skill` jako sposób utrzymywania zgodności mapy z rzeczywistością w miarę zmian aplikacji. Zaproponuj częstotliwość tylko wtedy, gdy użytkownik zapyta.

## Dodatkowy plik: `create-note.md` {#source-create-note}

Tworzenie notatki pozwala użytkownikowi zapisać notatkę z tytułem z poziomu przeglądarki lub CLI, anulować niedokończony szkic i potwierdzić zapisanie notatki w drugim widoku dostępnym dla użytkownika.

### Podfunkcje {#sub-features}

- `create-open` otwiera pusty edytor z każdego punktu wejścia w przeglądarce.
- `create-save` trwale zapisuje tytuł i treść.
- `create-cancel` odrzuca niedokończony szkic w przeglądarce.
- `create-cli` tworzy notatkę o tej samej postaci z poziomu terminala.

### Jak dotrzeć do funkcji (z punktu widzenia użytkownika) {#how-to-get-to-it-user-pov}

- Wybierz przycisk `New note` na pasku narzędzi w przeglądarce.
- Naciśnij `n` w przeglądarce, gdy fokus znajduje się poza polem edytowalnym.
- Uruchom `notes create --title <title> --body <body>` w terminalu.

### Sterowanie za pomocą control-notes {#driving-it-with-control-notes}

Warunki wstępne:

- Notes działa prawidłowo pod adresem `http://127.0.0.1:4173`.
- Żadna notatka nie ma tytułu `Release checklist`.
- `control-notes doctor` zgłasza oczekiwany URL i tymczasowy katalog danych.

- **Otwórz edytor.** Wybierz `New note`. Uruchom `control-notes browser click --role button --name "New note"`. Pojawia się formularz o nazwie `Note editor` z fokusem w polu tekstowym `Title`.
- **Wprowadź treść.** Wpisz tytuł i treść. Uruchom `control-notes browser fill --role textbox --name "Title" --value "Release checklist"` oraz `control-notes browser fill --role textbox --name "Body" --value "Tag and publish"`. Przycisk `Save note` staje się aktywny.
- **Zapisz notatkę.** Wybierz `Save note`. Uruchom `control-notes browser click --role button --name "Save note"`. Pojawia się komunikat stanu o nazwie `Note saved`, a nagłówek brzmi `Release checklist`.
- **Potwierdź trwałość zapisu.** Wróć do listy notatek i ponownie otwórz notatkę. Uruchom `control-notes browser click --role link --name "All notes"` oraz `control-notes browser click --role link --name "Release checklist"`. Edytor pokazuje obie zapisane wartości.
- **Anuluj szkic.** Otwórz nową notatkę, wprowadź `Discard me` i wybierz `Cancel`. Uruchom `control-notes browser click --role button --name "New note"`, `control-notes browser fill --role textbox --name "Title" --value "Discard me"` oraz `control-notes browser click --role button --name "Cancel"`. Wraca lista notatek, na której nie ma odnośnika `Discard me`.
- **Dostęp przez CLI.** Utwórz drugą notatkę. Uruchom `control-notes cli -- notes create --title "CLI note" --body "Created from terminal" --format json`. Kod zakończenia `0`, a standardowe wyjście zawiera identyfikator i tytuł nowej notatki.
- **Dowód.** Otwórz ponownie obie zapisane notatki z `All notes`. Uruchom `control-notes browser snapshot --aria --path artifacts/create-note/list.aria.txt` oraz `control-notes browser screenshot --path artifacts/create-note/list.png`. Artefakty pokazują `Release checklist` i `CLI note`.

### Pułapki {#gotchas}

- Naciśnięcie `n`, gdy fokus znajduje się w polu tekstowym, wpisuje ten znak zamiast otwierać nowy edytor.
- Przy zapisie z tytułów usuwane są początkowe i końcowe białe znaki. Sprawdzaj w asercji wyświetlony tytuł, a nie wartość pola szkicu.
- Sam komunikat o zapisaniu nie jest wystarczającym dowodem. Otwórz ponownie notatkę z listy.
- Podczas sprzątania danych testowych usuń `Release checklist` i `CLI note`, ale zachowaj ich artefakty dowodowe.

## Dodatkowy plik: `README.md` {#source-readme}

Ten katalog jest utrzymywanym źródłem informacji do weryfikacji zachowania aplikacji Notes widocznego dla użytkownika. Przeczytaj indeks przed rozpoczęciem sterowania aplikacją, a następnie użyj odpowiedniego pliku funkcji jako instrukcji.

### Bazowe warunki wstępne {#baseline-preconditions}

- Uruchom Notes pod adresem `http://127.0.0.1:4173` z tymczasowym katalogiem danych.
- Ustaw `NOTES_DATA_DIR=/tmp/notes-verify-$RUN_ID`, aby współbieżne uruchomienia nie współdzieliły stanu.
- Utwórz początkowe notatki o tytułach `Quarterly plan` i `Grocery list`.
- Dodaj `control-notes` i CLI `notes` do `PATH`.
- Uruchom `control-notes doctor` i wymagaj oczekiwanego URL, katalogu danych i rewizji kompilacji.
- Nigdy nie steruj instancją, której nie uruchomiło to uruchomienie weryfikacji.

### Konwencje sterowania {#driving-conventions}

- Rozpoczynaj każdą instrukcję od stanu bazowego, chyba że jej warunki wstępne mówią inaczej.
- Preferuj role ARIA i dostępne nazwy zamiast selektorów CSS lub pozycji w DOM.
- Traktuj każde polecenie dosłownie. Zachowuj nazwy w cudzysłowach i flagi bez zmian.
- Wykonuj działania w przeglądarce przez `control-notes browser`.
- Wykonuj działania w terminalu przez `control-notes cli -- <command>`.
- Po zmianie danych przywróć dane początkowe. Nie usuwaj artefaktów dowodowych podczas sprzątania.

### Dowody i raportowanie pominięć {#proof-and-skip-reporting}

- Rejestruj działanie użytkownika i wynikowy stan, a nie tylko końcowy ekran.
- Dowód z UI obejmuje migawkę ARIA i zrzut ekranu, na którym widać, jaka to aplikacja.
- Dowód z CLI obejmuje polecenie, standardowe wyjście, standardowe wyjście błędów i kod zakończenia.
- Dowód zmiany danych obejmuje drugi, tylko do odczytu, widok zapisanej wartości.
- Przy każdym artefakcie zapisz identyfikator funkcji i użyty punkt wejścia.
- Zgłaszaj niedostępną ścieżkę, podając próbowane polecenie i niespełniony warunek wstępny.
- Nie raportuj pominiętego punktu wejścia jako zweryfikowanego inną ścieżką.

### Wymagania dotyczące opisu funkcji {#feature-entry-contract}

Każdy plik funkcji zaczyna się od tytułu H1 i jednego akapitu opisującego zachowanie widoczne dla użytkownika. Następnie używa dokładnie czterech sekcji H2 w tej kolejności.

1. `Sub-features` wymienia krótkie identyfikatory z jednym wierszem dla każdego zachowania.
2. `How to get to it (user POV)` wymienia każdy punkt wejścia użytkownika.
3. `Driving it with <harness>` zaczyna się od `Preconditions:` i używa punktów z etykietami, które łączą każde działanie użytkownika z dokładnym poleceniem i obserwowalnym wynikiem.
4. `Gotchas` wymienia pułapki, które mogą zmarnować lub unieważnić uruchomienie weryfikacji.

Nie umieszczaj szczegółów implementacji na mapie. Wskazuj tylko ścieżki użytkownika, stabilne punkty zaczepienia, wymagany stan, polecenia i obserwowalne dowody.

### Funkcje {#features}

- [Tworzenie notatki](/skills/create-verification-skill#source-create-note) obejmuje tworzenie w przeglądarce i CLI, anulowanie, trwałość zapisu i sprzątanie.
- [Wyszukiwanie notatek](/skills/create-verification-skill#source-search) obejmuje wyszukiwanie z paska narzędzi, klawiatury i CLI przy wynikach pasujących, pustych i po wyczyszczeniu zapytania.

## Dodatkowy plik: `search.md` {#source-search}

Wyszukiwanie pozwala użytkownikowi znajdować notatki według tytułu lub treści, przeglądać pasującą notatkę i odróżniać brak wyników od niedostępności wyszukiwania.

### Podfunkcje {#sub-features-1}

- `search-open` otwiera wyszukiwanie z każdego obsługiwanego punktu wejścia w przeglądarce.
- `search-match` zwraca dopasowania w tytułach i treści bez zmiany danych notatek.
- `search-open-result` otwiera wynik w edytorze notatek.
- `search-empty` pokazuje kompletny stan pusty dla zapytania bez dopasowań.
- `search-clear` usuwa zapytanie i przywraca widok ostatnich notatek.
- `search-cli` zwraca te same pasujące notatki z poziomu terminala.

### Jak dotrzeć do funkcji (z punktu widzenia użytkownika) {#how-to-get-to-it-user-pov-1}

- Wybierz przycisk `Search` na pasku narzędzi w przeglądarce.
- Naciśnij `/` w przeglądarce, gdy fokus znajduje się poza polem edytowalnym.
- Uruchom `notes search <query>` w terminalu.

### Sterowanie za pomocą control-notes {#driving-it-with-control-notes-1}

Warunki wstępne:

- Notes działa prawidłowo pod adresem `http://127.0.0.1:4173`.
- Tymczasowy katalog danych zawiera `Quarterly plan` z treścią `Draft budget`.
- `control-notes doctor` zgłasza oczekiwany URL i katalog danych.

- **Dostęp z paska narzędzi.** Wybierz przycisk `Search`. Uruchom `control-notes browser click --role button --name "Search"`. Pojawia się okno dialogowe o nazwie `Search notes` z fokusem w polu wyszukiwania.
- **Dostęp z klawiatury.** Zamknij okno dialogowe, ustaw fokus na stronie i naciśnij `/`. Uruchom `control-notes browser press --key "/"`. Pojawia się to samo okno dialogowe, a strona nie wstawia ukośnika.
- **Dopasowanie tytułu.** Wpisz `quarterly`. Uruchom `control-notes browser fill --role searchbox --name "Search notes" --value "quarterly"`. Lista `Search results` zawiera `Quarterly plan` i nie zawiera `Grocery list`.
- **Dopasowanie treści.** Zastąp zapytanie przez `budget`. Uruchom `control-notes browser fill --role searchbox --name "Search notes" --value "budget"`. Wynik `Quarterly plan` pozostaje widoczny z fragmentem pasującej treści.
- **Otwórz wynik.** Wybierz `Quarterly plan`. Uruchom `control-notes browser click --role link --name "Quarterly plan"`. Okno dialogowe zamyka się, a nagłówek edytora brzmi `Quarterly plan`.
- **Stan pusty.** Otwórz ponownie wyszukiwanie i wprowadź `volcano`. Uruchom `control-notes browser fill --role searchbox --name "Search notes" --value "volcano"`. Po zakończeniu wyszukiwania pojawia się komunikat stanu o nazwie `No matching notes`.
- **Wyczyść zapytanie.** Wybierz `Clear search`. Uruchom `control-notes browser click --role button --name "Clear search"`. Pole wyszukiwania jest puste, a obszar `Recent notes` zastępuje listę wyników.
- **Dopasowanie w CLI.** Wyszukaj z terminala. Uruchom `control-notes cli -- notes search "quarterly" --format json`. Kod zakończenia `0`, a standardowe wyjście zawiera jeden obiekt, którego tytułem jest `Quarterly plan`.
- **Brak dopasowania w CLI.** Wyszukaj nieistniejącą wartość. Uruchom `control-notes cli -- notes search "volcano" --format json`. Kod zakończenia `0`, a standardowe wyjście to `[]`.
- **Dowód.** Zarejestruj stan z wynikami. Uruchom `control-notes browser snapshot --aria --path artifacts/search/results.aria.txt` oraz `control-notes browser screenshot --path artifacts/search/results.png`. Oba artefakty identyfikują Notes, zapytanie i `Quarterly plan`.

### Pułapki {#gotchas-1}

- Naciśnięcie `/`, gdy fokus znajduje się w edytorze lub polu wyszukiwania, wstawia tekst zamiast otwierać wyszukiwanie.
- Wyniki aktualizują się po krótkim opóźnieniu (debounce). Czekaj na listę wyników lub komunikat o braku wyników, a nie przez ustalony czas.
- Zarchiwizowane notatki są wykluczone, chyba że użytkownik włączy `Include archived`.
- CLI domyślnie zwraca dane czytelne dla człowieka. Używaj `--format json` do stabilnych asercji.
- Otwarcie wyniku zmienia stan przeglądarki. Otwórz ponownie wyszukiwanie przed udowodnieniem działania innego zapytania.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/create-verification-skill/SKILL.md</div>

<<< @/sources/skills/create-verification-skill/SKILL.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/create-verification-skill/references/feature-map-example/create-note.md</div>

<<< @/sources/skills/create-verification-skill/references/feature-map-example/create-note.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/create-verification-skill/references/feature-map-example/README.md</div>

<<< @/sources/skills/create-verification-skill/references/feature-map-example/README.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/create-verification-skill/references/feature-map-example/search.md</div>

<<< @/sources/skills/create-verification-skill/references/feature-map-example/search.md {md}

</details>
