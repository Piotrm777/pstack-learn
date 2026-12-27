@@pl-guide
**Po co jest ten skill.** Konfiguruje modele i poziom rozumowania, których pstack używa dla poszczególnych ról, na podstawie modeli dostępnych w bieżącej sesji.

**Kiedy go użyć.** Po zainstalowaniu pstack oraz za każdym razem, gdy chcesz zmienić modele lub budżet rozumowania. Wywołaj go poleceniem `/setup-pstack`.

**Co daje w praktyce.** Zatwierdzona przez ciebie reguła zostaje zapisana w `~/.cursor/rules/pstack-models.mdc` i obowiązuje w nowych sesjach. Następnie agent proponuje utworzenie skilli do weryfikacji projektu.

@@en-guide
**Purpose.** Configures the models and reasoning levels that pstack uses for each role, based on the models available in the current session.

**When to use it.** After installing pstack and whenever you want to change models or the reasoning budget. Invoke it with `/setup-pstack`.

**What it gives you.** The rule you confirm is written to `~/.cursor/rules/pstack-models.mdc` and applies to new sessions. The agent then offers to create verification skills for the project.

@@pl
**Opis:** Skonfiguruj, jakich modeli pstack używa dla poszczególnych ról i przy jakim budżecie rozumowania. Wykrywa dostępne modele i zapisuje stale stosowaną regułę, która zastępuje ustawienia domyślne skilli. Używaj dla `/setup-pstack`, „skonfiguruj modele pstack”, „budżet pstack” lub przy zmianie modeli wybranych przez pstack.

Zapisz `~/.cursor/rules/pstack-models.mdc`, czyli stale stosowaną regułę, która ustawia model pstack dla każdej roli.

### Kroki

#### 1. Wykryj dostępne modele

Wymień identyfikatory modeli, które w tej sesji możesz przekazać subagentowi `Task`. Jest to wiarygodne źródło. Jeśli Cursor udostępnia również API lub CLI modeli, które wymienia modele dostępne dla użytkownika, preferuj je ze względu na kompletność. Jeśli nie możesz wykryć żadnych modeli, poproś użytkownika o wklejenie identyfikatorów, do których ma dostęp. Nigdy nie zapisuj rzeczywistego identyfikatora, którego dostępności nie potwierdzono. Aliasy `inherit-parent` i `auto` są zawsze prawidłowe, mimo że nie są wykrytymi identyfikatorami.

#### 2. Wczytaj obecny stan

Domyślne przypisanie modeli do ról ma postać reguły pokazanej poniżej w kroku 5. Jeśli `~/.cursor/rules/pstack-models.mdc` już istnieje, przeczytaj go i traktuj jego wiersz `# budget` oraz wartości ról jako obecne wybory. W przeciwnym razie zacznij od tych ustawień domyślnych. Wiersz, którego roli nie ma w kroku 5, na przykład `hardest tasks`, `architect runners`, `reflect tooling` lub `why investigators`, pochodzi z wycofanej roli. Usuń go.

Starsze ustawienia domyślne umieszczały w panelu inny model Gemini, a następnie `gemini-4-neon-high`. Dlatego w każdej regule wpis `gemini-4-neon-high` lub wpis `gemini-4-*` inny niż `gemini-4-neon-*`, występujący w roli panelowej (`arena runners`, `arena cross-judge pool`, `interrogate reviewers`), jest starym ustawieniem domyślnym. Każdy z nich staje się `gemini-4-neon-xhigh`. Wpis Gemini 4 Neon na każdym innym poziomie jest wyborem użytkownika i pozostaje. Powiedz użytkownikowi, które wpisy zastąpiono.

Reguła bez wiersza `# defaults: 3` pochodzi ze starszej konfiguracji. Tamta konfiguracja zapisywała wiersz dla każdej roli, więc niektóre jej wartości są starymi ustawieniami domyślnymi, a nie wyborami użytkownika. Przed krokiem 3 zastąp następujące wartości:

- Lista `arena cross-judge pool` zawierająca dokładnie jeden wpis `claude-fable-*`, jeden wpis `claude-opus-*` i jeden wpis `gemini-*`, w dowolnej kolejności, otrzymuje listę tej roli z kroku 5. Fable i Opus pochodzą od jednego dostawcy, więc wpis Fable mógł oceniać tylko tam, gdzie mógł to robić również wpis Opus.
- Wiersz `# budget: unlimited` zmienia się na `large`, ponieważ żadna rola nie działa powyżej `xhigh`.
- Jeśli reguła nie ma również wiersza `# defaults: 2`, starym identyfikatorem jest identyfikator pasujący do `grok-*`. Stary identyfikator w `feature, refactoring`, `bug-fix`, `perf-issue`, `hillclimb` lub `swarm workers` otrzymuje wartość domyślną tej roli z kroku 5. W roli panelowej (`arena runners`, `arena cross-judge pool`, `interrogate reviewers`) lista zawierająca dokładnie jeden wpis `claude-opus-*` i jeden stary identyfikator, w dowolnej kolejności, otrzymuje listę tej roli z kroku 5. W każdej innej liście każdy stary identyfikator zmienia się na `claude-opus-5-5-high-fast`.

Każda inna wartość jest wyborem użytkownika i pozostaje, w tym stary identyfikator w każdej innej roli oraz każda wartość `inherit-parent` lub `auto`. Powiedz użytkownikowi, które wartości zastąpiono.

#### 3. Ustal budżet, przypisz modele i potwierdź

**(a) Zapytaj o budżet.** Preferuj AskQuestion zamiast swobodnego tekstu. Zaproponuj te trzy opcje z dokładnie takimi etykietami i podaj obecny budżet, jeśli reguła go zapisuje. Jeśli nie ma reguły, powiedz, że `large` odpowiada ustawieniom domyślnym skilli.

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) Zastosuj budżet.** Zbuduj tabelę roboczą na podstawie ustawień domyślnych skilli, a przy ponownym uruchomieniu zachowaj każdą rolę, w której zmieniono rodzinę modeli, listę lub alias (`inherit-parent`, `auto`). Rodziny są takie, jak definiuje je faza A skilla **arena**, więc Fable jest osobną rodziną. Każda rola ma docelowy poziom rozumowania, którym jest poziom jej ustawienia domyślnego przesunięty przez budżet. `large` go zachowuje, `medium` obniża go o jeden stopień, a `small` obniża go o dwa stopnie na skali `xhigh` > `high` > `medium` > `low`. Żadna rola nie działa powyżej `xhigh`, a poziom docelowy znajdujący się na dole skali tam pozostaje. Większość ustawień domyślnych ma poziom `xhigh`, a każda etykieta budżetu wskazuje, na jakim poziomie te ustawienia się znajdą. Ustaw człon określający poziom rozumowania każdego rzeczywistego identyfikatora w danej roli, w tym wpisów panelowych, na poziom docelowy tej roli. Człon określający poziom rozumowania jest ostatnim członem albo członem przed końcowym `fast`. Jeśli wynik nie jest wykrytym identyfikatorem, użyj wykrytego identyfikatora z tej samej rodziny o najwyższym poziomie rozumowania równym docelowemu lub niższym, a w przeciwnym razie oznacz rolę jako wymagającą wyboru. `inherit-parent` i `auto` się nie zmieniają. Zatem `medium` zmienia `claude-opus-5-5-xhigh-fast` na `claude-opus-5-5-high-fast`, a `claude-opus-5-5-high-fast` na `claude-opus-5-5-medium-fast`, natomiast `small` zmienia je na `claude-opus-5-5-medium-fast` i `claude-opus-5-5-low-fast`. Opus 5.5 zawsze działa pod swoim identyfikatorem `-fast`, więc każda wartość Opus 5.5 kończy się na `-fast`. Fable 5.2 i Gemini nie mają identyfikatora fast, więc nigdy go nie zapisuj. Identyfikatory Gemini 4 Neon obejmują poziomy od `low` do `xhigh`, bez identyfikatora `max` ani `fast`, więc jego miejsce działa na `gemini-4-neon-xhigh`, jego najwyższym identyfikatorze. Wpis Gemini 4 Neon w roli panelowej otrzymuje własny poziom docelowy, czyli `xhigh` przesunięty przez budżet, więc `large` zachowuje `gemini-4-neon-xhigh`, `medium` zapisuje `gemini-4-neon-high`, a `small` zapisuje `gemini-4-neon-medium`.

**(c) Pokaż role i potwierdź.** Pokaż każdą rolę z jej modelem, oznaczając każdy rzeczywisty identyfikator spoza wykrytego zbioru jako wymagający wyboru. Wymień też każdy wiersz usunięty w kroku 2. Zapytaj, czy zaakceptować ustawienia bez zmian, czy zmienić konkretne role, oferując jako opcje wykryte modele na poziomie `xhigh` lub niższym oraz `inherit-parent` i `auto` (oba oznaczają: ta rola działa na modelu nadrzędnego czatu, dzięki czemu użytkownicy Auto pozostają przy Auto). Preferuj AskQuestion zamiast swobodnego tekstu. Dla ról panelowych (arena runners, interrogate reviewers) wartością jest lista, a dla każdego wpisu uruchamiany jest jeden subagent, wliczając wpisy aliasów, więc długość listy określa ich liczbę. `arena cross-judge pool` również jest listą, ale Arena uruchamia jednego sędziego. Próbuje tylko wartości od dostawcy innego niż dostawca agenta nadrzędnego, w kolejności listy, więc uporządkuj ją według preferencji. Fable i pozostałe modele Claude pochodzą od jednego dostawcy. Wartość `inherit-parent` lub `auto` nigdy nie pełni funkcji sędziego. `swarm workers` jest domyślnym modelem każdego wykonawcy, chyba że wyścig lub porównanie przypisuje inny model poszczególnym uczestnikom.

#### 4. Przeprowadź walidację

Każdy zapisany rzeczywisty identyfikator musi należeć do wykrytego zbioru i mieć poziom `xhigh` lub niższy. `inherit-parent` i `auto` zawsze przechodzą walidację. Jeśli wybrany rzeczywisty identyfikator nie jest dostępny, zatrzymaj się i zapytaj ponownie.

#### 5. Zapisz regułę

Zapisz `~/.cursor/rules/pstack-models.mdc` z ustawieniem `alwaysApply: true`, wierszem `# defaults: 3`, wierszem `# budget` z wybraną etykietą i poziomem rozumowania wskazanym przez tę etykietę oraz jednym wierszem dla każdej roli, używając tych samych etykiet co poteto-mode. Nadpisz cały plik, aby ponowne uruchomienia były idempotentne. Postać pliku:

[[copy-code-1]]

#### 6. Potwierdź

Powiedz użytkownikowi, że reguła została zapisana i że obowiązuje w nowych sesjach. Ponowne uruchomienie tego skilla ją aktualizuje.

#### 7. Zaproponuj skill weryfikacyjny (opcjonalnie)

Sprawdź, czy projekt ma sposób sterowania rzeczywistą aplikacją w celu uzyskania dowodów (skill `verify-*` lub istniejące środowisko sterujące). Jeśli nie, zaproponuj raz: „czy chcesz lokalny dla projektu skill weryfikacyjny, aby agenci mogli sterować aplikacją tak jak użytkownik i udowadniać, że zmiany działają? Mogę go wygenerować za pomocą /create-verification-skill.” Przy odpowiedzi twierdzącej wywołaj `/create-verification-skill` (jest odnajdywany wszędzie tam, gdzie zainstalowano pstack: w obszarze roboczym, u użytkownika lub we wtyczce). Przy odpowiedzi przeczącej przejdź dalej bez nalegania.

#### 8. Zaproponuj skill weryfikacji formalnej (opcjonalnie)

Sprawdź, czy projekt ma już skill weryfikacji formalnej (skill projektu, który uruchamia na kodzie narzędzie do weryfikacji modeli, dowód lub inny weryfikator). Jeśli nie, zaproponuj raz: „czy chcesz skill weryfikacji formalnej, aby agenci mogli udowodnić, że kluczowa właściwość twojego kodu zachodzi w każdym przypadku objętym zakresem, a nie tylko w przypadkach osiąganych przez testy? Mogę go wygenerować za pomocą /create-formal-verification-skill.” Przy odpowiedzi twierdzącej wywołaj `/create-formal-verification-skill` (jest odnajdywany wszędzie tam, gdzie zainstalowano pstack: w obszarze roboczym, u użytkownika lub we wtyczce). Przy odpowiedzi przeczącej przejdź dalej bez nalegania.
