---
title: "Konfiguracja Benny"
description: "Konfiguracja Benny"
---

# Konfiguracja Benny

<GuideBox>

**Po co jest.** Prowadzi agenta przez osiem kroków instalacji i konfiguracji Benny: od skopiowania pakietu do testu publikowania wiadomości we właściwym wątku.

**Kiedy użyć.** Przy instalacji Benny lub zmianie jego ustawień Slacka, systemu zgłoszeń, repozytorium, kierowania zgłoszeń, sterowania aplikacją, modeli albo budżetów.

**Co daje w praktyce.** Automatyzacje zostają włączone dopiero po przejściu siedmiu kontroli. Jeśli brakuje wymaganej integracji lub możliwości sterowania aplikacją, odpowiednia automatyzacja pozostaje wyłączona.

</GuideBox>

## Tłumaczenie

**Opis:** Konfiguruje Benny i przygotowuje jego automatyzacje klasyfikacji oraz odtwarzania błędów. Używaj podczas instalowania Benny lub zmiany jego ustawień Slacka, systemu zgłoszeń, repozytorium, kierowania zgłoszeń, sterowania, modeli lub budżetów.

Benny jest dostarczany jako nieaktywny pakiet automatyzacji wewnątrz pstack. Manifest wtyczki udostępnia tylko zwykły główny katalog skilli pstack; ten plik i dwa pliki operacyjne nie są skillami wywoływanymi poleceniem z ukośnikiem.

Człowiek rozpoczyna konfigurację, wskazując Cursorowi plik `FOR_AGENTS.md` pakietu. Proces początkowy kopiuje cały pakiet do docelowego repozytorium, a następnie czyta ten plik bezpośrednio z `.cursor/automations/benny/skills/setup-benny/SKILL.md`.

Benny potrzebuje zewnętrznej konfiguracji i dwóch aktywnych automatyzacji Cursora.

Nie twórz ani nie aktualizuj automatyzacji, dopóki użytkownik wyraźnie o to nie poprosi. Nigdy nie umieszczaj wartości sekretu w plikach wtyczki, promptach ani konfiguracji zapisywanej w repozytorium.

### 1. Skopiuj pakiet i włącz wspólne skille pstack {#1-copy-the-pack-and-enable-shared-pstack-skills}

Zrób to przed pytaniem o konfigurację Benny i przed wywołaniem wbudowanego skilla `/automate`.

Zapytaj, które repozytorium będzie uruchamiać automatyzacje. Pakiet źródłowy to katalog zawierający `FOR_AGENTS.md`. Miejscem docelowym jest `<target-repository>/.cursor/automations/benny/`.

Scal cały pakiet źródłowy z miejscem docelowym:

1. Utwórz miejsce docelowe, jeśli nie istnieje.
2. Skopiuj każdy plik źródłowy pod tę samą ścieżkę względną.
3. Zachowaj pliki istniejące tylko w miejscu docelowym. Nigdy nie usuwaj niepowiązanych plików podczas instalacji lub odświeżania.
4. Przechowuj należącą do użytkownika konfigurację, mapy funkcji i mapy kierowania zgłoszeń poza miejscem docelowym. Nigdy ich nie nadpisuj.
5. Gdy istniejący plik zarządzany przez źródło różni się od źródłowego, sprawdź diff i scal zmiany bez odrzucania lokalnych edycji. Jeśli własność jest niejasna, zatrzymaj się i zapytaj przed jego zastąpieniem.
6. Sprawdź, czy miejsce docelowe zawiera `FOR_AGENTS.md`, ten plik konfiguracji, oba pliki operacyjne, ich materiały pomocnicze i szablony.

Jeśli ten plik jest już czytany z miejsca docelowego, uznaj kopiowanie za zakończone i przed kontynuowaniem przeprowadź tę samą weryfikację.

Dodaj pstack do `.cursor/settings.json` docelowego repozytorium. Jeśli plik lub katalog `.cursor` nie istnieje, utwórz go.

Scal ten wpis z istniejącym JSON lub JSONC:

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

Zachowaj każde niepowiązane ustawienie najwyższego poziomu i każdy inny wpis wtyczki. Jeśli `plugins.pstack` już istnieje, zmień tylko jego wartość `enabled`. Zachowaj komentarze i poprawną składnię JSONC, gdy plik używa JSONC. Sprawdź poprawność pliku po edycji.

Wczytaj ponownie docelowy projekt lub uruchom nowego agenta działającego w tym projekcie. Sprawdź, czy następujące wspólne skille pstack są dostępne w zakresie projektu:

- `why`
- `tdd`
- `unslop`
- `principle-separate-before-serializing-shared-state`
- `principle-minimize-reader-load`
- `principle-guard-the-context-window`
- `principle-sequence-verifiable-units`
- `principle-fix-root-causes`
- `principle-prove-it-works`

Nie uwzględniaj skilla wczytanego z bieżącej sesji lub z wtyczki na poziomie użytkownika. Kontrola musi wykazać, że nowy agent w docelowym repozytorium otrzymuje pstack przez ustawienia projektu.

Jeśli instalacja wtyczek na poziomie projektu jest niedostępna lub jakakolwiek wspólna zależność jest niedostępna, zatrzymaj się i wyjaśnij niepowodzenie.

Pliki Benny są czytane bezpośrednio z `.cursor/automations/benny/`. Nie dodawaj tego katalogu do manifestu wtyczki ani nie oczekuj, że jego pliki `SKILL.md` pojawią się na liście skilli wywoływanych poleceniem z ukośnikiem.

Powiedz użytkownikowi, że `.cursor/settings.json`, `.cursor/automations/benny/` i cała wskazywana konfiguracja niezawierająca sekretów muszą zostać zapisane commitem przed włączeniem którejkolwiek automatyzacji. Nie zapisuj ich commitem, chyba że użytkownik o to poprosi.

Gdy ta kontrola zakończy się powodzeniem, aktywne prompty automatyzacji mogą czytać zapisane w repozytorium pliki operacyjne pod ich stałymi ścieżkami względnymi względem repozytorium. Nie mogą zawierać ścieżki do pamięci podręcznej wtyczki ani kopiować treści plików.

### 2. Dostosuj konfigurację {#2-adapt-the-configuration}

Otwórz te skopiowane przykłady:

- `../../templates/configuration.example.yaml`
- `../reproduce-and-fix-issues/references/feature-map.example.md`

Utwórz kopie należące do użytkownika poza `.cursor/automations/benny/`. Są to pliki konfiguracji, a nie pliki pakietu. Przykładowe lokalizacje:

- Konfiguracja projektu, na przykład `.cursor/benny/configuration.yaml`
- Mapa funkcji projektu, na przykład `.cursor/benny/feature-map.md`
- Mapa kierowania zgłoszeń projektu, na przykład `.cursor/benny/routing.md`
- Konfiguracja użytkownika, na przykład `~/.config/benny/configuration.yaml`
- Mapa funkcji użytkownika, na przykład `~/.config/benny/feature-map.md`

Wypełnij jedną sekcję mapy funkcji dla każdej funkcji widocznej dla użytkownika, którą automatyzacja może sprawdzać podczas odtwarzania błędów. Zachowaj perspektywę użytkownika. Nie utrwalaj w mapie szczegółów implementacji ani bieżących ścieżek kodu.

Nie edytuj skopiowanych przykładów. Odświeżanie pakietu może aktualizować pliki zarządzane przez źródło po przeglądzie konfliktów, ale nigdy nie może zmieniać kopii należących do użytkownika.

Preferuj zapisane w docelowym repozytorium pliki niezawierające sekretów, gdy nowa kopia robocza automatyzacji musi je czytać. W przeciwnym razie sparafrazuj wymagane wartości w aktywnym prompcie. Odwołuj się do pliku repozytorium dopiero wtedy, gdy wbudowany skill `/automate` potwierdzi, że plik jest zapisany commitem w repozytorium, w którym działa automatyzacja.

Dla zapisanych w repozytorium plików pakietu i konfiguracji używaj stałych ścieżek względnych względem repozytorium. Nigdy nie odwołuj się z aktywnej automatyzacji do katalogu źródłowego wtyczki ani do ścieżki pamięci podręcznej wtyczki.

### 3. Uzupełnij wymagane wybory {#3-fill-the-required-choices}

Zapytaj o następujące informacje lub je potwierdź:

- Identyfikator źródłowego kanału Slacka
- Identyfikator opcjonalnego kanału operacyjnego lub kanału statusu
- URL repozytorium i domyślna gałąź
- Tożsamość klasyfikująca lub identyfikator użytkownika Slacka
- Typ systemu zgłoszeń, zespół, projekt, etykiety i status początkowy
- Skill adaptera systemu zgłoszeń lub działania MCP
- Opcjonalna ścieżka mapy kierowania zgłoszeń
- Wymagana nazwa skilla sterującego
- Wymagana ścieżka mapy funkcji opisanej z perspektywy użytkownika
- Ciągi emoji statusu
- Format URL pull requestów
- Budżety odpytywania i nakładu pracy
- Identyfikatory modeli do klasyfikacji, odtwarzania błędów, pracy nad kodem i przeglądu multimediów

Używaj tylko identyfikatorów modeli pokazanych jako dostępne w selektorze modeli Cursora użytkownika lub na liście obsługiwanych modeli. Nie zgaduj identyfikatora i nie przenoś prywatnego ustawienia domyślnego.

Kanał źródłowy, tożsamość klasyfikująca, repozytorium, adapter systemu zgłoszeń, skill sterujący i mapa funkcji muszą być określone jednoznacznie. Zakończ konfigurację niepowodzeniem, jeśli jakakolwiek wymagana wartość pozostaje niejednoznaczna.

Użyj skilla pstack `unslop` do ostatecznych nazw automatyzacji, opisów i pośredniczących promptów przed ich zapisaniem.

### 4. Sprawdź możliwości integracji {#4-check-integration-capabilities}

Automatyzacja klasyfikacji potrzebuje:

- Dostępu do odczytu skonfigurowanego źródłowego kanału Slacka i jego wątków
- Dostępu do odpowiadania w wątkach tego kanału
- Dostępu do metadanych załączników i pobierania plików, gdy zgłoszenia zawierają multimedia
- Dostępu do wyszukiwania, odczytu, tworzenia i aktualizowania przez skonfigurowany adapter systemu zgłoszeń

Automatyzacja odtwarzania błędów potrzebuje:

- Dostępu do odczytu wątku źródłowego
- Dostępu do odpowiadania w wątkach kanału źródłowego
- Opcjonalnego dostępu do publikowania i edytowania w skonfigurowanym kanale operacyjnym
- Dostępu do odczytu repozytorium i jego historii
- Działania umożliwiającego otwarcie roboczego pull requesta
- Skonfigurowanego skilla adaptera sterującego

Do odczytu i publikowania preferuj skonfigurowane działania Slacka w Cursorze. Opcjonalny `BENNY_SLACK_BOT_TOKEN` może uzupełnić niewielki brak, taki jak edycja jednej wiadomości o statusie w kanale operacyjnym lub pobranie załącznika. Przechowuj jego wartość w menedżerze sekretów lub w zmiennych środowiskowych, a nie w YAML.

Nie używaj nieudokumentowanych punktów końcowych integracji.

### 5. Przygotuj mapę kierowania zgłoszeń {#5-prepare-the-routing-map}

Jeśli użytkownik chce przekierowywać zgłoszenia lub powiadamiać właścicieli:

1. Skopiuj `../triage-issue-reports/references/routing.example.md` poza `.cursor/automations/benny/`.
2. Zastąp każdy symbol zastępczy wartością publiczną lub wewnętrzną dla organizacji.
3. Pozostaw powiadamianie właścicieli domyślnie wyłączone.
4. Zezwalaj na powiadomienie tylko skonfigurowanego właściciela funkcji lub potwierdzonego prawdopodobnego autora regresji.

Jeśli nie skonfigurowano mapy kierowania zgłoszeń, klasyfikacja może sklasyfikować zgłoszenie, ale nie może zgadywać miejsca docelowego ani właściciela.

### 6. Sprawdź adapter sterujący {#6-verify-the-control-adapter}

Przeczytaj `../reproduce-and-fix-issues/references/control-adapter.md` i wypełnioną przez użytkownika mapę funkcji.

Potwierdź, że wskazany skill potrafi:

- Uruchomić docelową aplikację
- Przejść do każdej zmapowanej funkcji przez prawdziwy interfejs użytkownika
- Wywołać zmapowane stany przez zadeklarowane działania adaptera
- Sprawdzić stan bez wymuszania wyniku
- Wykonywać zrzuty ekranu
- Rozpocząć i zakończyć nagrywanie
- Usunąć swoje procesy i dane tymczasowe

Jeśli brakuje jakiejkolwiek możliwości, pozostaw automatyzację odtwarzania błędów wyłączoną. Musi bezpiecznie zatrzymać się w razie niepowodzenia, zamiast twierdzić, że odtworzyła błąd, którego nie odtworzyła.

### 7. Przygotuj aktywne automatyzacje {#7-prepare-the-live-automations}

Zapytaj, czy chodzi o pierwsze tworzenie, czy o konfigurację istniejących automatyzacji.

W obu przypadkach przeczytaj `../../FOR_AGENTS.md` ze skopiowanego pakietu jako główne źródło zamierzeń użytkownika. Wykorzystaj go, aby zrozumieć dwa wyzwalacze, narzędzia, instrukcje, wyniki i wspólne reguły.

#### Pierwsze tworzenie {#first-time-creation}

Twórz po jednej automatyzacji naraz.

Dla każdej automatyzacji:

1. Przeczytaj odpowiedni skopiowany szablon promptu jako pomocniczy wewnętrzny materiał źródłowy.
2. Zamień `FOR_AGENTS.md`, gotową konfigurację Benny i zamierzenie szablonu w kompletne polecenie w języku naturalnym.
3. Nakaż aktywnemu promptowi czytanie dokładnego pliku operacyjnego zapisanego w repozytorium w `.cursor/automations/benny/` i postępowanie zgodnie z nim.
4. Użyj stałej ścieżki względnej względem repozytorium, a nie ścieżki źródłowej wtyczki ani jej pamięci podręcznej. Nie kopiuj treści pliku operacyjnego do aktywnego promptu.
5. Przeczytaj wbudowany skill `automate` i postępuj zgodnie z nim.
6. Pozwól `automate` wykryć kanały Slacka, repozytorium i połączone integracje.
7. Pozwól `automate` potwierdzić, że skopiowany pakiet i wszystkie wskazywane pliki konfiguracji są zapisane commitem w tym samym repozytorium, w którym będzie działać automatyzacja.
8. Pozwól `automate` pokazać tabelę szkicu, uzyskać zatwierdzenie, zapytać o gotowość i otworzyć edytor automatyzacji.
9. Zakończ przekazanie tej automatyzacji do edytora przed rozpoczęciem następnej.

Przekaż `automate` poniższe kompletne zamierzenie klasyfikacji, uzupełnione na podstawie konfiguracji:

- Nazwa `benny-triage`.
- Przy każdym uruchomieniu czytaj `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md` i postępuj zgodnie z nim.
- Uruchamiaj się przy każdym nowym zgłoszeniu na głównym poziomie skonfigurowanego źródłowego kanału Slacka.
- Czytaj wątek wyzwalający i odpowiadaj tylko w nim.
- Używaj skonfigurowanej integracji z systemem zgłoszeń.
- Klasyfikuj, sprawdzaj dowody, śledź przyczynę, wykrywaj duplikaty i twórz zgłoszenia tylko dla wyraźnie nowych błędów.
- Zakończ jednym werdyktem opublikowanym tylko w wątku, ze skonfigurowanym oznaczeniem `[benny:bug]`, `[benny:performance]` lub `[benny:other]` i opcjonalnym URL zgłoszenia.
- Nigdy nie publikuj głównej wiadomości w kanale źródłowym.

Po zakończeniu przekazania automatyzacji klasyfikacji do edytora przekaż `automate` poniższe kompletne zamierzenie odtwarzania i naprawy błędów:

- Nazwa `benny-reproduce`.
- Przy każdym uruchomieniu czytaj `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md` i postępuj zgodnie z nim.
- Uruchamiaj się przy tych samych nowych zgłoszeniach na głównym poziomie skonfigurowanego źródłowego kanału Slacka.
- Używaj skonfigurowanego repozytorium i domyślnej gałęzi.
- Czytaj wątek źródłowy i odpowiadaj tylko w nim.
- Uwzględnij tworzenie pull requestów oraz wymagania dotyczące skonfigurowanego systemu zgłoszeń, adaptera sterującego i mapy funkcji. Sparafrazuj zmapowane ścieżki użytkownika i stany, chyba że `automate` potwierdzi istnienie odpowiedniego pliku zapisanego commitem w tym samym repozytorium.
- Przed działaniem czekaj na zaufane oznaczenie klasyfikacji.
- Odtwórz dokładny objaw dwukrotnie przez zmapowany prawdziwy interfejs użytkownika i zapisz dowody.
- Weryfikuj istniejącą poprawkę bez wprowadzania do niej własnych zmian.
- Podejmij opcjonalną próbę naprawy w ograniczonym zakresie tylko po potwierdzonym odtworzeniu błędu, a następnie otwórz roboczy pull request, gdy dowody i kontrole zakończą się powodzeniem.
- Nigdy nie publikuj głównej wiadomości w kanale źródłowym.

Nie powielaj pracy `automate` dotyczącej Slacka, repozytorium, integracji, kompletności, uwierzytelniania, przeglądu szkicu, zatwierdzenia, gotowości ani przekazania do edytora.

#### Istniejące automatyzacje {#existing-automations}

Wbudowany skill `automate` służy tylko do tworzenia. Nie używaj go do wyszukiwania, sprawdzania ani aktualizowania istniejących automatyzacji.

Zakończ sprawdzanie konfiguracji, kierowania zgłoszeń, adaptera sterującego i mapy funkcji. Następnie przekaż użytkownikowi poniższą zwięzłą listę kontrolną do edytora.

W istniejącej automatyzacji klasyfikacji zaktualizuj:

- Nazwę i opis
- Bezpośrednią instrukcję czytania `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`
- Wyzwalacz nowego zgłoszenia na głównym poziomie Slacka i kanał źródłowy
- Możliwości czytania wątków Slacka i odpowiadania w nich
- Integrację z systemem zgłoszeń
- Sparafrasowane instrukcje klasyfikacji, regułę publikowania tylko w wątku i oznaczenia werdyktów Benny

W istniejącej automatyzacji odtwarzania błędów zaktualizuj:

- Nazwę i opis
- Bezpośrednią instrukcję czytania `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md`
- Odpowiadający wyzwalacz Slacka i kanał źródłowy
- Repozytorium i domyślną gałąź
- Możliwości czytania wątków Slacka i odpowiadania w nich
- Działanie tworzenia pull requesta
- Wymagania dotyczące systemu zgłoszeń, adaptera sterującego i mapy funkcji
- Sparafrasowane instrukcje oczekiwania na oznaczenie, zbierania dowodów, weryfikacji i naprawy w ograniczonym zakresie

Poproś użytkownika o zaktualizowanie każdej istniejącej automatyzacji bezpośrednio w jej edytorze automatyzacji. Nie twórz zamienników ani duplikatów.

#### Granice tworzenia {#creation-boundary}

Nigdy nie wywołuj bezpośrednio usługi zaplecza automatyzacji ani narzędzia zaplecza do automatyzacji. Nigdy nie używaj URL przeglądarki zawierającego pola szkicu. Nigdy nie twórz ani nie otwieraj głębokiego odnośnika protokołu Cursora. Dla nowych automatyzacji jedyną drogą zakończenia jest przekazanie sprawdzonego szkicu do edytora automatyzacji przez wbudowany skill `automate`.

Nie włączaj żadnej z automatyzacji, dopóki po zapisaniu w edytorze test publikowania we właściwym wątku nie zakończy się powodzeniem.

### 8. Przetestuj publikowanie we właściwym wątku {#8-test-thread-safety}

Użyj kanału testowego lub nieszkodliwego zgłoszenia testowego.

Przed testem potwierdź, że `.cursor/settings.json` docelowego repozytorium, `.cursor/automations/benny/` i każdy wskazywany plik konfiguracji niezawierający sekretów są zapisane commitem w gałęzi używanej przez kopię roboczą automatyzacji. Potwierdź, że oba aktywne prompty wskazują swoje dokładne pliki operacyjne zapisane w repozytorium. Jeśli jakakolwiek kontrola zakończy się niepowodzeniem, zatrzymaj się. Powiedz użytkownikowi, że automatyzacji nie można jeszcze włączyć.

Sprawdź, czy:

1. Klasyfikacja zapisuje główny `thread_ts` i publikuje dokładnie jeden werdykt jako odpowiedź.
2. Werdykt zawiera jedno skonfigurowane oznaczenie.
3. Odtwarzanie błędów przyjmuje oznaczenie tylko od skonfigurowanej tożsamości klasyfikującej.
4. Odtwarzanie błędów zachowuje te same niezmienne współrzędne źródłowe.
5. W kanale źródłowym nie pojawia się żadna główna wiadomość.
6. Delegowany wykonawca nie może użyć żadnego działania zapisującego na Slacku.
7. Brak współrzędnych, usunięta wiadomość nadrzędna lub nieudana kontrola wstępna nie powodują opublikowania wiadomości ani utworzenia zgłoszenia w systemie zgłoszeń.

Włącz normalny ruch dopiero po przejściu wszystkich siedmiu kontroli.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/skills/setup-benny/SKILL.md</div>

<<< @/sources/automations/benny/skills/setup-benny/SKILL.md {md}

</details>
