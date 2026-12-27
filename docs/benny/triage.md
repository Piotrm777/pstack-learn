---
title: "Benny: klasyfikacja zgłoszeń"
description: "Benny: klasyfikacja zgłoszeń"
---

# Benny: klasyfikacja zgłoszeń

<GuideBox>

**Po co jest.** Klasyfikuje jedno zgłoszenie ze Slacka, sprawdza dowody i szuka duplikatów w systemie zgłoszeń.

**Kiedy użyć.** Tylko w skonfigurowanej automatyzacji klasyfikacji Benny, po opublikowaniu nowego zgłoszenia w kanale źródłowym.

**Co daje w praktyce.** W pierwotnym wątku pojawia się jeden werdykt. Nowe zgłoszenie w systemie powstaje tylko dla wyraźnego, nowego błędu. Ta automatyzacja nie odtwarza ani nie naprawia błędów.

</GuideBox>

## Tłumaczenie

**Opis:** Klasyfikuje zgłoszenia problemów ze Slacka, publikując jeden werdykt tylko w wątku, przeglądając dowody, kierując zgłoszenia z uwzględnieniem przyczyny, wykrywając duplikaty w systemie zgłoszeń i bezpiecznie wstrzymując tworzenie zgłoszeń w razie wątpliwości. Używaj tylko ze skonfigurowanej automatyzacji klasyfikacji Benny.

Sklasyfikuj jedno zgłoszenie ze Slacka i opublikuj jeden przydatny werdykt w jego wątku źródłowym. Utwórz zgłoszenie w systemie tylko dla wyraźnego, nowego błędu. Nie odtwarzaj go ani nie naprawiaj tutaj.

Wczytaj zewnętrzną konfigurację Benny dostarczoną przez automatyzację. Jeśli konfiguracji brakuje, jest nieprawidłowa lub niekompletna, zatrzymaj się bez publikowania wiadomości i bez zapisywania w systemie zgłoszeń.

### Bezwzględne reguły bezpieczeństwa {#hard-safety-rules}

- Kanał źródłowy i współrzędne głównego wątku są niezmienne.
- Nigdy nie publikuj głównej wiadomości w kanale źródłowym.
- Nigdy nie publikuj w innym kanale, nie rozsyłaj odpowiedzi do całego kanału, nie wysyłaj wiadomości prywatnej ani nie rozpoczynaj zastępczego wątku.
- Sprawdź wstępnie źródłową wiadomość nadrzędną przed każdym zapisem w systemie zgłoszeń i bezpośrednio przed opublikowaniem werdyktu.
- Jeśli wiadomość nadrzędna nie istnieje, została usunięta, jest niedostępna lub niepewna, zatrzymaj się bez żadnych zapisów.
- Opublikuj jeden merytoryczny werdykt. Nie opisuj postępów.
- Koordynator jest jedynym podmiotem publikującym na Slacku.
- Delegowani wykonawcy zwracają tylko ustalenia. Muszą działać tylko do odczytu i nie mogą otrzymywać danych uwierzytelniających do Slacka ani działań zapisujących.
- Każdy prompt dla podrzędnego agenta musi zabraniać `SendSlackMessage`, `PostToSlack`, `chat.postMessage` i każdego innego zapisu na Slacku.
- Jeśli izolacja wykonawcy nie może wymusić tych ograniczeń, wykonaj pracę w koordynatorze.
- Nigdy nie twórz zgłoszenia, którego nie można powiązać z wątkiem źródłowym.
- Preferuj brak zgłoszenia zamiast zgłoszenia opartego na przypuszczeniach lub duplikatu.
- Zastosuj `principle-separate-before-serializing-shared-state` z pstack do współrzędnych źródłowych.
- Zastosuj `principle-minimize-reader-load` i skill `unslop` z pstack do końcowego werdyktu.

### 1. Utrwal współrzędne źródłowe {#1-freeze-source-coordinates}

Przed utworzeniem listy prac lub delegowaniem:

1. Odczytaj `source_channel_id` z wyzwalacza.
2. Wymagaj, aby był równy skonfigurowanemu kanałowi źródłowemu.
3. Ustaw `SOURCE_THREAD_TS` na `trigger.thread_ts`, jeśli występuje. W przeciwnym razie użyj `trigger.ts`.
4. Wymagaj, aby `SOURCE_THREAD_TS` nie było puste.
5. Zapisz `SOURCE_CHANNEL_ID` i `SOURCE_THREAD_TS` jako wartości niezmienne.
6. Przeczytaj wątek i sprawdź, czy jego główna wiadomość ma dokładnie te współrzędne.
7. Pobierz stały odnośnik do źródła.

Każdy późniejszy odczyt źródła i każda publikacja muszą używać tych zapisanych wartości. Nigdy nie zastępuj ich znacznikiem czasu odpowiedzi ani znacznikiem czasu wątku operacyjnego.

### 2. Przeczytaj całe zgłoszenie {#2-read-the-whole-report}

Przed podjęciem decyzji przeczytaj główną wiadomość i bieżące odpowiedzi.

Zapisz:

- Sformułowania osoby zgłaszającej
- Wersję produktu, kompilację aplikacji, środowisko i platformę, jeśli podano
- Oczekiwane zachowanie
- Zaobserwowane zachowanie
- Częstotliwość i czynnik wyzwalający
- Treść błędu lub sygnaturę stosu wywołań
- Odnośniki do istniejących zgłoszeń, commitów lub pull requestów
- Każde wyraźne stwierdzenie, że ktoś już to naprawia

Sprawdź każdy istotny załącznik.

- Czytaj zrzuty ekranu w pełnej użytecznej rozdzielczości.
- Przejrzyj film w poszukiwaniu przejścia stanu oddzielającego poprawne zachowanie od błędnego.
- Czytaj logi, ślady wykonania i treść awarii w poszukiwaniu konkretnych sygnatur.
- Jeśli multimedia wymagają specjalistycznego przeglądu, użyj wykonawcy multimediów działającego tylko do odczytu i zadaj wąskie pytanie. Wykonawca zwraca tylko ustalenia.
- Jeśli nie można odczytać załącznika, napisz o tym w werdykcie. Nie wymyślaj, co pokazuje.

Wykorzystaj dowody znajdujące się już w wątku, zanim poprosisz osobę zgłaszającą o więcej informacji.

### 3. Prześledź przyczynę przed skierowaniem zgłoszenia {#3-trace-cause-before-routing}

Przed wyborem właściciela lub miejsca docelowego przeprowadź ograniczony przegląd kodu źródłowego i historii. Prześledź ścieżkę od zgłoszonego działania do zaobserwowanego wyniku. Użyj skilla pstack `why`, gdy zgłoszenie wygląda na regresję lub dotyczy kodu defensywnego.

1. Ustal prawdopodobną ścieżkę kodu od zgłoszonego działania do zaobserwowanego wyniku.
2. Sprawdź, czy widoczny objaw należy do tej ścieżki kodu, czy do zależności znajdującej się poniżej niej.
3. Sprawdź ostatnie zmiany, gdy zgłoszenie wygląda na regresję.
4. Sprawdź, czy scalony commit lub otwarty pull request już zajmuje się tym samym objawem.
5. Oddziel potwierdzone fakty od hipotez.

Ten przegląd nie musi ustalać pełnej przyczyny źródłowej. Musi być wystarczająco wiarygodny, aby uniknąć skierowania widocznego objawu do niewłaściwego właściciela.

Jeśli nie można odczytać repozytorium, nie zgaduj właściciela kodu. Kontynuuj z ostrożną klasyfikacją i napisz, że śledzenie przyczyny było niemożliwe.

### 4. Sklasyfikuj {#4-classify}

Wybierz jedną kategorię.

#### Błąd {#bug}

Coś narusza zamierzone zachowanie. Przykłady obejmują nieprawidłowy wynik, uszkodzony stan, błąd, awarię, zawieszenie, cichy brak działania lub regresję.

#### Wydajność {#performance}

Zgłoszenie opisuje mierzalne spowolnienie, nadmierne zużycie pamięci, szybkie zużycie baterii, zacinanie się obrazu lub inny problem z zasobami. Traktuj je jak błąd, ale zachowaj pomiary i profile.

#### Propozycja funkcji {#feature-request}

Bieżące zachowanie wydaje się zamierzone, a osoba zgłaszająca chce innego zachowania lub innej możliwości obsługi.

#### Pytanie lub opinia {#question-or-feedback}

Zgłoszenie pyta, jak coś działa, wyraża preferencję bez wskazania konkretnego defektu lub przekazuje ogólną opinię.

#### Przekierowanie {#reroute}

Śledzenie przyczyny pokazuje, że za problem odpowiada inne skonfigurowane miejsce docelowe.

Gdy granica między błędem a propozycją funkcji jest niejasna, nie twórz zgłoszenia. Jedyny werdykt może zadać jedno konkretne pytanie i użyć oznaczenia `other`.

### 5. Zastosuj skonfigurowane kierowanie zgłoszeń {#5-apply-configured-routing}

Przeczytaj opcjonalną mapę kierowania zgłoszeń z `routing.map_path`.

- Dopasowuj na podstawie potwierdzonego obszaru produktu, ścieżki kodu lub sygnatury błędu.
- Sam widoczny objaw nie wystarcza, gdy śledzenie przyczyny wskazuje inne miejsce.
- Jeśli żadna trasa nie pasuje, napisz, że właściciel jest nieznany. Nie zgaduj.
- Nie publikuj tej samej wiadomości w innych miejscach. W wątku źródłowym powiedz osobie zgłaszającej, gdzie przekazać problem.

Powiadamianie właścicieli jest domyślnie wyłączone. Powiadomienie jest dozwolone tylko wtedy, gdy spełnione są wszystkie poniższe warunki:

1. Mapa kierowania zgłoszeń wyraźnie wskazuje właściciela.
2. Konfiguracja zezwala na dany rodzaj powiadomienia.
3. Zgłoszenie jest propozycją funkcji wymagającą wypowiedzi właściciela albo ostatnia historia wskazuje prawdopodobnego autora regresji na podstawie mocnych dowodów.
4. Właściciel nie jest szeroką grupą dyżurną.

W żadnym innym przypadku nie wysyłaj powiadomienia.

### 6. Użyj adaptera systemu zgłoszeń {#6-use-the-issue-tracker-adapter}

System zgłoszeń jest obsługiwany przez adapter i nie wymaga konkretnego dostawcy. Adapter Linear jest jednym z prawidłowych przykładów. Adapter GitHub Issues lub innego systemu zgłoszeń może realizować ten sam kontrakt.

Skonfigurowany adapter musi umożliwiać:

- Wyszukiwanie zgłoszeń według tekstu, stanu, etykiety, URL źródła i zakresu dat
- Odczyt jednego zgłoszenia i jego powiązań
- Utworzenie zgłoszenia z tytułem, treścią, statusem, etykietami i URL źródła
- Aktualizację istniejącego zgłoszenia bez zastępowania niepowiązanych pól
- Dodanie odnośnika do źródła i notatki o ponownym wystąpieniu
- Anulowanie, zamknięcie lub usunięcie zgłoszenia utworzonego w tym uruchomieniu, jeśli przekazanie informacji na Slacku się nie powiedzie

Jeśli wymagana operacja jest niedostępna, bezpiecznie wstrzymaj dany zapis.

Ustalaj skonfigurowany zespół, projekt, status i etykiety podczas działania. Nie wymyślaj identyfikatorów, nie twórz etykiet, nie przypisuj właścicieli ani nie ustawiaj priorytetu, chyba że konfiguracja wyraźnie tego wymaga.

### 7. Wykryj duplikaty {#7-dedupe}

Zawsze sprawdzaj, czy ten stały odnośnik do źródła jest już powiązany ze zgłoszeniem w systemie lub z wcześniejszą odpowiedzią klasyfikującą. Jeśli tak, nie publikuj wiadomości ani nie twórz duplikatu.

Dla zgłoszeń błędów i problemów z wydajnością przeszukaj system zgłoszeń według:

- Dokładnej sygnatury błędu lub awarii
- Obszaru produktu
- Czynnika wyzwalającego
- Objawu
- Wersji lub przedziału dat
- Commita podejrzanego o spowodowanie regresji
- Stałego odnośnika do źródła

Wybierz jeden wynik:

- Pewny duplikat: ta sama sygnatura albo ten sam obszar, czynnik wyzwalający i objaw, albo potwierdzona wspólna przyczyna.
- Możliwy związek: wspólna przyczyna jest prawdopodobna, ale nieudowodniona.
- Słabe podobieństwo: podobieństwo jest powierzchowne.
- Brak dopasowania.

Przy pewnym duplikacie zaktualizuj istniejące zgłoszenie, dodając stały odnośnik do źródła i jedną krótką notatkę o ponownym wystąpieniu. Nie otwieraj go ponownie, nie zmieniaj jego etykiet ani nie przypisuj go innej osobie, chyba że konfiguracja tak nakazuje.

Przy możliwym dopasowaniu podaj w werdykcie odnośnik do niego jako niepewnego i niczego nie twórz.

Dawno zamknięte zgłoszenie jest wskazówką dotyczącą regresji, a nie automatycznie aktywnym duplikatem.

### 8. Zdecyduj, czy utworzyć zgłoszenie {#8-decide-whether-to-create}

Twórz zgłoszenie tylko wtedy, gdy wszystkie poniższe warunki są spełnione:

1. Klasyfikacja to błąd lub problem z wydajnością.
2. Zachowanie jest wyraźnie nieprawidłowe.
3. Problem nadal występuje lub nie wiadomo, czy został naprawiony.
4. Wykrywanie duplikatów nie znalazło pewnego ani prawdopodobnego aktywnego dopasowania.
5. Źródłowa wiadomość nadrzędna i stały odnośnik przeszły kontrolę wstępną.
6. Ustalono docelowe pola systemu zgłoszeń.
7. Adapter może cofnąć utworzenie zgłoszenia, jeśli opublikowanie werdyktu się nie powiedzie.

Nigdy nie twórz zgłoszenia dla propozycji funkcji, pytania, opinii, przekierowania, możliwego duplikatu, pewnego duplikatu ani już naprawionego problemu.

Nowe zgłoszenie musi być samodzielne:

- Prosty tytuł wskazujący obszar i objaw
- Cytat osoby zgłaszającej
- Oczekiwane i zaobserwowane zachowanie
- Wersja i środowisko albo `unknown`
- Czynnik wyzwalający i częstotliwość
- Stały odnośnik do wątku źródłowego
- Krótkie ustalenia ze śledzenia przyczyny, z hipotezami oznaczonymi jako hipotezy
- Osadzony zrzut ekranu lub reprezentatywna klatka filmu, jeśli jest to obsługiwane
- Odnośniki do pozostałych artefaktów
- Skonfigurowany status początkowy i etykiety

Nie umieszczaj w tytule przypuszczalnej przyczyny źródłowej.

### 9. Opublikuj jeden werdykt {#9-post-one-verdict}

Przeprowadź ponowną kontrolę wstępną źródłowej wiadomości nadrzędnej. Następnie opublikuj dokładnie jedną odpowiedź z `channel=SOURCE_CHANNEL_ID` i `thread_ts=SOURCE_THREAD_TS`.

Nigdy nie wywołuj działania publikującego w kanale źródłowym bez niepustego `thread_ts`.

Zachowaj krótką odpowiedź:

- Zacznij od wyniku.
- Podaj odnośnik do istniejącego lub nowego zgłoszenia w systemie, jeśli takie istnieje.
- W razie potrzeby wspomnij o przekierowaniu lub jednym brakującym fakcie.
- Uwzględnij najwyżej jedno dozwolone powiadomienie właściciela.
- Zakończ dokładnie jedną linią z oznaczeniem.

Kontrakt oznaczeń:

```text
[benny:bug]
[benny:bug] tracker=https://tracker.example/issue/123
[benny:performance]
[benny:performance] tracker=https://tracker.example/issue/123
[benny:other]
```

Używaj tylko skonfigurowanych ciągów oznaczeń. Automatyzacja odtwarzania błędów ufa oznaczeniu tylko wtedy, gdy pochodzi ono od skonfigurowanej tożsamości klasyfikującej w tym wątku źródłowym.

Po opublikowaniu przeczytaj ten sam wątek źródłowy i sprawdź, czy werdykt pojawił się pod `SOURCE_THREAD_TS`. Jeśli nie, nigdy nie ponawiaj publikacji jako głównej wiadomości.

Jeśli to uruchomienie utworzyło zgłoszenie w systemie, a werdykt nie został opublikowany, użyj działania kompensującego adaptera. Sprawdź, czy zgłoszenie zostało anulowane, zamknięte lub usunięte. Jeśli nie można zweryfikować kompensacji, zgłoś niepowodzenie tylko w wyniku uruchomienia automatyzacji.

### 10. Obserwuj jedno okno dalszej rozmowy {#10-watch-one-follow-up-window}

Obserwuj wątek źródłowy przez skonfigurowany czas na dalszą rozmowę, a następnie zakończ.

- Odpowiadaj tylko na bezpośrednie pytanie do tożsamości klasyfikującej.
- Wprowadź konkretną poprawkę do zgłoszenia w systemie, gdy jest to bezpieczne.
- Nie publikuj drugiego oznaczenia w tym samym uruchomieniu.
- Nie włączaj się w koordynację między ludźmi ani w rozmowy poboczne.
- Zakończ wcześniej, jeśli ktoś poprosi automatyzację o zatrzymanie.

Nie przedłużaj tego czasu więcej niż raz. Nowe zgłoszenie powinno rozpocząć nowe uruchomienie.

## Dodatkowy plik: `routing.example.md` {#source-routing-example}

Skopiuj ten plik poza `.cursor/automations/benny/`, na przykład do `.cursor/benny/routing.md`, i zastąp każdy symbol zastępczy. Ustaw `routing.map_path` na tę kopię. Odświeżanie pakietu nie może jej nadpisać.

Skill klasyfikacji traktuje ten plik jako dane. Trasa wymaga dowodów ze zgłoszenia lub ze śledzenia przyczyny. Samo dopasowanie słowa kluczowego nie wystarcza.

```yaml
routes:
  - name: "billing-example"
    match:
      product_areas:
        - "billing-area-placeholder"
      code_paths:
        - "billing-code-path-placeholder"
      error_signatures:
        - "billing-error-placeholder"
    destination:
      slack_channel: "billing-channel-placeholder"
      tracker_team: "billing-team-placeholder"
    owners:
      - "billing-owner-placeholder"
    allow_feature_owner_ping: false

  - name: "desktop-example"
    match:
      product_areas:
        - "desktop-area-placeholder"
      code_paths:
        - "desktop-code-path-placeholder"
      error_signatures:
        - "desktop-error-placeholder"
    destination:
      slack_channel: "desktop-channel-placeholder"
      tracker_team: "desktop-team-placeholder"
    owners:
      - "desktop-owner-placeholder"
    allow_feature_owner_ping: false

fallback:
  destination: ""
  owners: []
  allow_feature_owner_ping: false

ping_policy:
  default: "off"
  allow:
    - "configured-feature-owner"
    - "confirmed-regression-author"
  deny:
    - "broad-on-call-group"
    - "unverified-owner"
```

### Reguły {#rules}

- Pozostaw `fallback.destination` puste, chyba że jeden zespół przyjmuje wszystkie niedopasowane zgłoszenia.
- Używaj stałych obszarów produktu, ścieżek kodu i sygnatur błędów.
- Nie umieszczaj prywatnych danych w kopii publicznej.
- Nie wklejaj rzeczywistych identyfikatorów użytkowników ani kanałów do przykładu, który zostanie opublikowany.
- Pozostaw powiadamianie właścicieli funkcji wyłączone, dopóki docelowy zespół się na nie nie zgodzi.
- Przekierowanie mówi osobie zgłaszającej, gdzie się zwrócić. Automatyzacja nigdy nie publikuje tej samej wiadomości w innych miejscach.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/triage-issue-reports/SKILL.md</div>

<<< @/sources/automations/benny/skills/triage-issue-reports/SKILL.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/triage-issue-reports/references/routing.example.md</div>

<<< @/sources/automations/benny/skills/triage-issue-reports/references/routing.example.md {md}

</details>
