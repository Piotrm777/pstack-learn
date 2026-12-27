---
title: "Obsługa komentarzy Bugbota"
description: "Obsługa komentarzy Bugbota"
---

# Obsługa komentarzy Bugbota

<GuideBox>

**Po co jest.** Pomaga zdecydować, czy komentarz Bugbota lub innego automatu przeglądającego kod wymaga poprawki, można go odrzucić, czy trzeba zapytać użytkownika.

**Kiedy użyć.** Gdy playbook Babysit obsługuje komentarze z automatycznego przeglądu PR.

**Co daje w praktyce.** Agent nie zmienia kodu w odpowiedzi na każdy nieistotny komentarz, ale nie pomija automatycznie problemów dotyczących bezpieczeństwa, danych i innych obszarów wysokiego ryzyka. W razie wątpliwości pyta użytkownika.

</GuideBox>

## Tłumaczenie

Korzystaj z tego opisu, gdy playbook Babysit (`../playbooks/babysit.md`) obsługuje komentarze Bugbota lub automatyzacji przeglądu. Celem nie jest domyślne ignorowanie Bugbota. Celem jest zaprzestanie traktowania każdego komentarza jako wymaganej zmiany kodu.

### Kryteria decyzji {#decision-rubric}

Przed podjęciem działania sklasyfikuj każdy wątek Bugbota:

- `fix`: Komentarz wskazuje prawdopodobny problem z poprawnością, bezpieczeństwem, prywatnością, utratą danych, uwierzytelnianiem lub autoryzacją, rozliczeniami, migracją, idempotentnością, wyścigiem albo dostarczonym zachowaniem. Napraw go w najniższym PR, do którego należy problem, następnie odpowiedz, podając SHA commita, i zamknij wątek jako rozwiązany.
- `dismiss`: Komentarz pasuje do udokumentowanego wzorca nieistotnych uwag o niskim ryzyku, a bieżący kod lub kontekst dowodzi, że zgłoszona wątpliwość nie wymaga zmiany kodu. Odpowiedz z krótkim uzasadnieniem i zamknij wątek jako rozwiązany.
- `ask`: Komentarz jest nowy, dotyczy problemu o dużej wadze, wiąże się z bezpieczeństwem, prywatnością lub danymi albo jest niejednoznaczny. Zapytaj użytkownika zamiast zgadywać.

W razie wątpliwości pytaj. Pominięcie nieistotnego komentarza o jakości kodu niewiele kosztuje; pominięcie prawdziwego błędu dotyczącego danych lub bezpieczeństwa kosztuje dużo.

### Format poznanych wzorców {#learned-pattern-format}

Dodawaj przyszłe wzorce w następującej postaci:

```markdown
### <short pattern name>

- Confidence: candidate | recurring | strong
- Skip when: <conditions that must be true>
- Do not skip when: <risk boundaries>
- Example signal: <phrases or code context that identify the pattern>
- Source: <PR/comment URL or short historical note>
```

Używaj `candidate` przy jednym lub dwóch przykładach. Używaj `recurring` po wielu rzeczywistych odrzuceniach komentarzy. Używaj `strong` tylko wtedy, gdy wzorzec jest wąski, wielokrotnie zweryfikowany i obarczony niskim ryzykiem.

### Powtarzające się przypadki, które można rozważyć do pominięcia {#recurring-skip-candidates}

#### Zamierzone zmiany wizualne interfejsu lub systemu projektowego {#intentional-ui-or-design-system-visual-changes}

- Pewność: candidate
- Pomijaj, gdy: Opis PR, zrzuty ekranu, przegląd projektu lub pobliski kod wyraźnie wskazują zmianę wizualną, a komentarz Bugbota jedynie powtarza, że zmieniło się wspólne domyślne ustawienie wyglądu.
- Nie pomijaj, gdy: Komentarz dotyczy dostępności, widoczności fokusu, nawigacji klawiaturą, kontrastu kolorów lub kontraktu API komponentu, którego PR nie zmieniał celowo.
- Przykładowy sygnał: Komentarze o obramowaniach fokusu, rozmiarach przycisków, odstępach lub domyślnym wyglądzie wspólnych komponentów, na które właściciel odpowiada „intentional” lub „intended”.

#### Użycie w wyższych PR lub w obrębie stosu, którego Bugbot nie widzi {#upstack-or-stack-local-usage-bugbot-cannot-see}

- Pewność: candidate
- Pomijaj, gdy: Bugbot oznacza eksport, komponent, funkcję pomocniczą lub plik jako nieużywane, a lista PR i diffy aktywnej platformy hostingowej, diffy wyższych PR w stosie lub kontekst PR pokazują, że używa ich późniejszy PR w stosie.
- Nie pomijaj, gdy: Bieżący PR nie należy do stosu, symbol jest częścią publicznego API lub nie można zweryfikować domniemanego użycia w wyższym PR.
- Przykładowy sygnał: „Exported component is never used” z odpowiedzią człowieka w rodzaju „used upstack”.

#### Tymczasowe powielenie kodu podczas równoległej implementacji {#temporary-duplication-during-parallel-implementation}

- Pewność: candidate
- Pomijaj, gdy: PR celowo powiela niewielką ilość kodu, aby utrzymać nową ścieżkę równolegle ze starą, która jest usuwana, zastępowana lub sprawdzana.
- Nie pomijaj, gdy: Powielony kod zmienia bezpieczeństwo, rozliczenia, dostęp do danych lub zachowanie API albo gdy trwała wspólna abstrakcja wyraźnie zmniejszyłaby ryzyko.
- Przykładowy sygnał: „Significant duplication” lub „duplicated validation logic”, gdy właściciel wyjaśnia, że stara ścieżka zostanie usunięta lub że powielona logika celowo pozostaje lokalna.

#### Istniejący niezmiennik frameworka lub komponentu uwzględnia ostrzeżenie {#existing-framework-or-component-invariant-covers-the-warning}

- Pewność: candidate
- Pomijaj, gdy: Zgłoszony warunek jest już zagwarantowany przez wspólny komponent, kontrakt frameworka, niezmiennik typu lub jedno źródło prawdy widoczne w bieżącym diffie albo pobliskim kodzie.
- Nie pomijaj, gdy: Niezmiennik jest zakładany, ale nieegzekwowany, zależy od czasu wykonania lub przekracza granice asynchroniczne albo granice stanu, na których wartości mogą się różnić.
- Przykładowy sygnał: Komentarze o braku maksymalnej wysokości wewnętrznego okna podręcznego, gdy wspólne okno podręczne wymusza ograniczenia obszaru widoku, lub o wartościach dopuszczających null, gdy lokalnie sprawdzona wartość i przekazana wartość pochodzą z tego samego źródła.

#### Dalsze prace lub odłożone porządki zadeklarowane przez właściciela {#owner-declared-follow-up-or-deferred-cleanup}

- Pewność: candidate
- Pomijaj, gdy: Właściciel PR wyraźnie mówi, że problem jest znanym zadaniem do późniejszego wykonania, bieżący PR nie pogarsza zachowania, a komentarz nie dotyczy obszaru wysokiego ryzyka.
- Nie pomijaj, gdy: Agent działa bez informacji od właściciela, problem dotyczy zachowania produktu o średniej lub dużej wadze albo odłożenie naprawy spowodowałoby scalenie nowej regresji.
- Przykładowy sygnał: „I'll worry about that later” lub „we'll delete this eventually”.

#### Komentarze wycofane przez samego Bugbota lub wyraźnie oznaczone jako fałszywe alarmy {#self-withdrawn-or-explicit-false-positive-rule-comments}

- Pewność: recurring
- Pomijaj, gdy: Treść komentarza lub późniejsza odpowiedź Bugbota wyraźnie mówi, że ustalenie wycofano, kod jest zgodny z regułą lub jest to fałszywy alarm, a agent może lokalnie zweryfikować odpowiednią regułę.
- Nie pomijaj, gdy: Jedynym dowodem jest stwierdzenie człowieka „false positive” dotyczące problemu wysokiego ryzyka, bez wyjaśnienia.
- Przykładowy sygnał: Komentarz dotyczący reguły nazewnictwa plików, którego treść mówi, że plik już spełnia tę regułę.

### Domyślnie pytaj {#ask-by-default}

Nie pomijaj automatycznie tych kategorii, nawet jeśli w poprzednim PR odrzucono coś podobnego:

- Ustalenia dotyczące bezpieczeństwa, prywatności, uwierzytelniania i autoryzacji, rozliczeń, przechowywania danych, danych treningowych i granic uprawnień.
- Ustalenia o dużej wadze.
- Ustalenia dotyczące migracji, schematów, idempotentności, współbieżności i zachowania obejmującego wiele systemów.
- Komentarze, w których proponowana poprawka jest mała i wyraźnie zmniejsza ryzyko bez zmiany zamierzonego działania produktu.

Dane historyczne pokazały, że ludzie czasami odrzucają komentarze dotyczące bezpieczeństwa i przepływu danych. Traktuj to jako indywidualne decyzje właściciela, a nie reguły pomijania obowiązujące cały zespół.

### Wstępne wnioski z ostatnich prac nad PR {#candidate-learnings-from-recent-babysits}

Dopisuj tutaj nowe wstępne wnioski podczas pilnowania PR lub po nim, gdy wydają się przydatne dla zespołu, ale nie są jeszcze dojrzałe. Preferuj przenoszenie powtarzających się przypadków do powyższej sekcji, gdy kilka PR potwierdzi wzorzec.

#### Ręczne odtwarzanie natywnego zachowania przeglądarki {#manual-reimplementations-of-native-browser-behavior}

- Pewność: candidate
- Pomijaj, gdy: Praktycznie nigdy. Gdy diff zastępuje natywne zachowanie przeglądarki ręcznym odpowiednikiem (natywne elementy sticky → klony pozycjonowane przez JS, natywne kierowanie przewijania → przekazywane zdarzenia kółka myszy lub dotyku, zasłanianie wynikające z kolejności rysowania → maski lub clip-path), ustalenia Bugbota dotyczące błędów logicznych w takim kodzie były konsekwentnie uzasadnione.
- Nie pomijaj, gdy: Ustalenie dotyczy luk w przekazywaniu zdarzeń (wheel deltaMode, przesuwanie dotykiem, przekazywanie przewijania na krawędziach, tolerancja dotknięcia), różnic w wykrywaniu trafień przy maskach lub przycinaniu albo wyścigów czasowych między obserwatorami a stanem React w takim kodzie. Domyślnie naprawiaj.
- Przykładowy sygnał: „masks do not affect hit-testing”, „overlay blocks wheel scroll”, „ignores deltaMode”, „runs in the IntersectionObserver callback before React applies state”.
- Źródło: jeden PR dotyczący zasłaniania elementów sticky: sześć przebiegów Bugbota, około osiemnastu ustaleń, każde naprawione zamiast odrzucone.

#### Twierdzenia o rozbieżności testów kontraktowych można tanio zweryfikować — najpierw uruchom test {#contract-test-drift-claims-are-cheaply-verifiable-run-the-test-first}

- Pewność: candidate
- Pomijaj, gdy: Nigdy nie pomijaj samej weryfikacji; kosztuje jedno polecenie. Gdy PR wprowadza test kontraktowy utrwalający protokół lub treść dokumentacji (wyrażenia regularne sprawdzające SKILL.md, migawka sformułowań dokumentacji), a Bugbot twierdzi, że „the test no longer matches the doc” (lub odwrotnie), uruchom ten test na ostatnim commicie PR przed klasyfikacją. Niepowodzenie testu potwierdza twierdzenie empirycznie; powodzenie jest konkretnym dowodem przeciwnym do wykorzystania w odpowiedzi odrzucającej komentarz.
- Nie pomijaj, gdy: nie dotyczy — to skrót służący weryfikacji, a nie wzorzec odrzucania. Zwróć uwagę, że heurystyki skłaniające do odrzucania powtarzających się uwag zawiodłyby tutaj: testy utrwalające treść tekstu rozjeżdżają się z nim właśnie DLATEGO, że wcześniejsze rundy poprawek edytują ten tekst.
- Przykładowy sygnał: „Contract test omits the pre-fix wait” w PR, którego wcześniejsze commity z poprawkami zmieniły brzmienie utrwalonego fragmentu; test uruchomiony na ostatnim commicie zakończył się niepowodzeniem dokładnie na wskazanej asercji.
- Źródło: jeden PR utrwalający treść tekstu, z ośmioma przebiegami Bugbota; twierdzenie było prawdziwe w przebiegu 7, mimo że wszystkie uwagi z wcześniejszych przebiegów naprawiono i zamknięto.

#### Nieaktualne ustalenie przeglądu bezpieczeństwa naprawione później w tym samym PR {#stale-security-review-finding-already-fixed-later-in-the-same-pr}

- Pewność: candidate
- Pomijaj, gdy: Przegląd bezpieczeństwa wykonany przez agenta (lub podobny) zgłasza brak wywołania autoryzacji lub walidacji, a ostatni commit bieżącego PR wyraźnie zawiera dokładnie to zabezpieczenie (wraz z testami), zwykle dodane w późniejszym commicie wzmacniającym zabezpieczenia po przeprowadzeniu przeglądu.
- Nie pomijaj, gdy: Wskazana funkcja pomocnicza niczego nie robi dla omawianego podmiotu, kontrola wykonuje się po efekcie ubocznym, który ma chronić, lub brakuje pokrycia testami dla wskazanego podmiotu.
- Przykładowy sygnał: Ustalenie HIGH „missing authorization check”, podczas gdy w ostatnim commicie dokładny warunek zabezpieczający jest już wywoływany przed efektem ubocznym.
- Źródło: jeden PR dotyczący punktu końcowego webhooka, w którym commit wzmacniający zabezpieczenia powstał po przeprowadzeniu przeglądu.

#### Rozszerzenie celowo wąskiego warunku błędu zamaskowałoby prawdziwy błąd {#widening-a-deliberately-narrow-error-condition-would-mask-the-real-error}

- Pewność: candidate
- Pomijaj, gdy: Ustalenie wymaga rozszerzenia wąskiego warunku błędu (konkretnego `errno`, kodu błędu lub klasy statusu) do warunku przechwytującego wszystkie błędy, a ta wąskość zapisuje rzeczywiste rozróżnienie. Typowy przykład to rozwiązanie awaryjne dla zależności uruchamiane przy `ENOENT`: „plik wykonywalny nie jest zainstalowany” to inna sytuacja niż „polecenie uruchomiło się i zakończyło niepowodzeniem”. Ponawianie po każdym niezerowym kodzie zakończenia ponownie wykonałoby prawidłowo zakończoną niepowodzeniem operację (nie znaleziono, wygasłe uwierzytelnienie, sieć) za pomocą rozwiązania awaryjnego, a następnie zgłosiłoby błąd tego rozwiązania, ukrywając prawdziwy błąd.
- Nie pomijaj, gdy: Wąski warunek pomija przypadek z TEJ SAMEJ kategorii (inny `errno` oznaczający „plik wykonywalny jest bezużyteczny”, na przykład `EACCES`, inny błąd na poziomie transportu), nieobsłużona ścieżka powoduje utratę danych lub pozostawia częściowy stan albo ponowienie jest idempotentne ORAZ pierwotny błąd nadal jest ujawniany.
- Przykładowy sygnał: „only retries when X fails with ENOENT … never tries the fallback even when a working Y exists”, wskazujący kod, w którym rozwiązanie awaryjne istnieje na wypadek braku zależności, a nie niepowodzenia operacji.
- Źródło: jeden PR zmieniający nazwę CLI, w którym rozwiązanie awaryjne istniało na wypadek braku pliku wykonywalnego, a nie niepowodzenia polecenia.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/references/bugbot-triage.md</div>

<<< @/sources/skills/poteto-mode/references/bugbot-triage.md {md}

</details>
