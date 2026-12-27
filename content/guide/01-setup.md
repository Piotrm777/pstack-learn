@@pl-guide
**Po co jest.** Opisuje instalację pstack, wybór modeli i budżetu rozumowania oraz przygotowanie weryfikacji w projekcie.

**Kiedy użyć.** Przed pierwszym zadaniem, a także wtedy, gdy chcesz zmienić modele lub ograniczyć zużycie tokenów.

**Co daje w praktyce.** Masz skonfigurowane modele, możesz utworzyć lokalny skill sprawdzający działanie aplikacji i uruchamiasz pierwsze małe zadanie.

@@en-guide
**Purpose.** Explains how to install pstack, choose models and a reasoning budget, and prepare verification in your project.

**When to use.** Before your first task, and whenever you want to change models or reduce token usage.

**In practice.** Your models are configured, you can create a local skill that checks the application, and you run your first small task.

@@pl
Na tej stronie instalujesz wtyczkę, wybierasz modele używane przez pstack i uruchamiasz pierwsze zadanie. Konfiguracja to jedno polecenie i krótka rozmowa.

### Zainstaluj wtyczkę

W czacie Cursora uruchom:

[[copy-code-1]]

Cursor potwierdza instalację wtyczki.

W Claude Code uruchom `/plugin marketplace add cursor/plugins`, a następnie `/plugin install pstack@cursor-plugins`. Claude Code dodaje przedrostek do poleceń wtyczki, więc każde polecenie z tego przewodnika otrzymuje tam przedrostek `pstack:`, na przykład `/pstack:setup-pstack`, który zapisuje regułę modeli w `~/.claude/rules/pstack-models.md`. Pozostałe różnice opisuje [adapter Claude Code](../harness/claude-code.md).

### Wybierz modele

Uruchom:

[[copy-code-2]]

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md) wykrywa modele, do których masz dostęp, pyta o budżet rozumowania, pokazuje każdą rolę (agenci wykonujący zadania dotyczące kodu, ocena, zespoły przeglądu) i pyta, czego chcesz. Odpowiedz na pytania. Zapisuje `~/.cursor/rules/pstack-models.mdc`, małą regułę, którą czyta każdy skill pstack.

Ustawienia domyślne są takie same jak przy budżecie `large`. Kod, teksty i ocena działają na Opus 5.5 z poziomem rozumowania `xhigh`, a zespoły przeglądu i wykonawcy pracy równoległej na poziomie `high`. Żadna rola nie działa powyżej `xhigh`. Poza zespołem przeglądu Fable 5.2 działa tylko wtedy, gdy wskażesz go dla danego zadania lub po tym, jak dwa uruchomienia Opus 5.5 z tymi samymi instrukcjami nie przejdą kontroli. `medium` obniża poziom każdej roli o jeden stopień, a `small` o dwa; oba zużywają mniej tokenów.

Nadpisujesz tylko to, na czym ci zależy. Rola bez linii w regule zachowuje ustawienie domyślne skilla. Aby przywrócić ustawienie domyślne, usuń linię tej roli. Ponowne uruchomienie `/setup-pstack` zachowuje każdą rolę, której model różni się od domyślnego. Gdy zmienia się ustawienie domyślne, reguła zapisana przed tą zmianą nadal przypina stare ustawienie, dopóki ponownie nie uruchomisz `/setup-pstack`. To uruchomienie zastępuje rozpoznane stare ustawienia domyślne, informuje cię, które zmieniło, i zachowuje pozostałe twoje wybory. Aby usunąć przypięcie, którego nie rozpoznaje, najpierw usuń linię tej roli lub cały plik.

Możesz się zastanawiać, co się stanie, jeśli użyjesz Auto. Ustaw rolę na `inherit-parent` lub `auto`, a pstack pominie pole `model` subagenta, więc subagent odziedziczy model nadrzędnego czatu. Obie wartości oznaczają to samo i żadna nie jest identyfikatorem modelu. Dla roli zespołu przeglądu wartością jest lista, a dla każdej pozycji uruchamia się jeden subagent, więc długość listy określa wielkość zespołu. Konfiguracja ustawia też `swarm workers`, czyli domyślny model każdego wykonawcy `/swarm`, chyba że wyścig wskazuje model dla każdego uczestnika.

### Przyjmij lub odrzuć propozycje weryfikacji

Na końcu konfiguracji `/setup-pstack` szuka w twoim projekcie sposobu na udowodnienie zachowania aplikacji: skilla `verify-*` albo istniejącego harnessa. Jeśli nie znajdzie żadnego z nich, jednorazowo proponuje wygenerowanie go za pomocą [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md).

Jeśli się zgodzisz, zapisze `.cursor/skills/verify-<app>/`, lokalny skill projektu, który uczy agentów obsługiwania aplikacji tak, jak robi to użytkownik. Przed przekazaniem ci skilla jednorazowo udowadnia, że działa. Jeśli odmówisz, konfiguracja przechodzi dalej. Możesz samodzielnie uruchomić `/create-verification-skill` w dowolnym momencie. Szczegóły opisuje rozdział [Weryfikacja i dostarczanie zmian](./06-verify-and-ship.md#create-a-project-verification-skill).

Jeśli zaczynasz z pstack, zgódź się. Agent, który potrafi sprawdzić własną pracę, kontynuuje ją, dopóki kontrola nie zakończy się powodzeniem. Agent, który tego nie potrafi, oddaje ci każdy wynik do ręcznego sprawdzenia. Ze wszystkiego, co opisuje ten przewodnik, skill weryfikacyjny przynosi najwięcej korzyści.

Następnie konfiguracja jednorazowo proponuje wygenerowanie skilla weryfikacji formalnej za pomocą [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md), chyba że projekt już taki ma. Testy sprawdzają przypadki, które ktoś pomyślał, żeby napisać. Skill weryfikacji formalnej sprawdza jedną kluczową właściwość kodu, na przykład „zadanie nigdy nie wykonuje się dwa razy jednocześnie”, w każdym przypadku w określonym zakresie. Zgódź się, gdy twój kod zawiera współbieżność, ponowienia, automat stanów lub parser, gdzie błąd jest kosztowny, a testy rzadko docierają do przypadku powodującego awarię. W przeciwnym razie odmów i uruchom go później, jeśli sytuacja się zmieni. Opisuje to rozdział [Weryfikacja i dostarczanie zmian](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill).

Po konfiguracji rozpocznij nowy czat. Reguła modeli obowiązuje w nowych sesjach.

### Kontroluj koszty

pstack zużywa dodatkowe tokeny na subagentów i zespoły przeglądu. Taki jest koszt rzetelności. Aby zużywać mniej:

- Uruchom ponownie `/setup-pstack` i wybierz mniejszy budżet rozumowania lub tańsze modele. Dobrym podziałem jest mocny model w głównym czacie oraz tańsze i szybsze modele w rolach dotyczących kodu.
- Ustaw rolę na `auto` lub `inherit-parent`, aby działała na modelu samego czatu.
- Skróć listę zespołu przeglądu. Każda pozycja uruchamia jednego subagenta.
- Zachowaj `/poteto-mode` do pracy wymagającej rzetelności. Mała, oczywista edycja jej nie wymaga.

### Uruchom pierwsze zadanie

Wybierz coś prawdziwego, ale małego, i opisz to tak, jak opisałbyś współpracownikowi:

[[copy-code-3]]

Obserwuj listę zadań. Jej pierwsze pozycje to skopiowane kroki dopasowanego playbooka, w przypadku tego promptu playbooka Feature.

Od tego momentu możesz wpisywać zwykłe kolejne wiadomości. Aby `/poteto-mode` pozostał aktywny przez cały czat, wybierz go z menu `/` za pomocą Option+Enter (Mac) lub Alt+Enter (Windows) zamiast Enter. Dzięki temu stanie się [trybem niestandardowym](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode), który pozostaje w kontekście w każdej turze, dopóki z niego nie wyjdziesz. Tryby niestandardowe są dostępne w oknie agentów i w CLI. Zwykłe naciśnięcie Enter dołącza skill do jednej wiadomości, a jego wpływ słabnie w miarę dalszej rozmowy.

Dalej: [Kierowanie pracy przez `/poteto-mode`](./02-poteto-mode.md).
