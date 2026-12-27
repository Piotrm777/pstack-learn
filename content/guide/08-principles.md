@@pl-guide
**Po co jest.** Pokazuje, jak krótką nazwą zasady skorygować pracę agenta w trakcie zadania.

**Kiedy użyć.** Gdy agent dodaje zbędny kod, ogłasza sukces bez sprawdzenia programu lub podejmuje inną decyzję sprzeczną z zasadami pstack.

**Co daje w praktyce.** Zamiast pisać długą instrukcję, podajesz nazwę zasady. Agent czyta jej pełny opis i w odpowiedzi wskazuje decyzję, którą ta zasada zmieniła.

@@en-guide
**Purpose.** Shows how to correct an agent's work mid-task by using the short name of a principle.

**When to use.** When an agent adds unnecessary code, declares success without checking the program, or makes another decision that conflicts with pstack principles.

**In practice.** Instead of writing a long instruction, you name a principle. The agent reads its full description and states in its reply which decision the principle changed.

@@pl
pstack zawiera 24 zasady zapisane jako osobne skille. `/poteto-mode` czyta ich indeks na początku każdego wieloetapowego zadania, stosuje te, które pasują do zadania, i w odpowiedzi wymienia każdą zastosowaną zasadę wraz z decyzją, którą zmieniła.

Nie wywołujesz zasad. Używasz ich nazw do kierowania pracą. Każda nazwa wskazuje kompletną regułę, którą agent już przeczytał, więc jedno wyrażenie zmienia kierunek pracy precyzyjniej niż akapit instrukcji.

### Kierowanie pracą w praktyce

Załóżmy, że agent zamierza dokleić nowy adapter do trzech istniejących:

[[copy-code-1]]

Załóżmy, że ogłasza sukces, ponieważ budowanie zakończyło się powodzeniem:

[[copy-code-2]]

Załóżmy, że dwie równoległe próby zamierzają zapisywać do tej samej gałęzi:

[[copy-code-3]]

Każde wyrażenie działa, ponieważ stojąca za nim reguła jest konkretna. Agent nadal musi w odpowiedzi powiedzieć, którą decyzję zmieniła reguła. Przywołanie zasady bez powiązanej decyzji oznacza, że agent wymienił regułę, ale jej nie zastosował.

### 24 zasady w skrócie

Zasady podstawowe decydują o tym, ile budować i kiedy przemyśleć projekt od nowa:

- [Laziness Protocol](../../skills/principle-laziness-protocol/SKILL.md) preferuje usuwanie i najmniejszą zmianę rozwiązującą problem.
- [Foundational Thinking](../../skills/principle-foundational-thinking/SKILL.md) wybiera podstawowe struktury danych przed napisaniem logiki.
- [Redesign from First Principles](../../skills/principle-redesign-from-first-principles/SKILL.md) włącza nowe wymaganie tak, jakby istniało od pierwszego dnia.
- [Attack the Premise](../../skills/principle-attack-the-premise/SKILL.md) zapisuje założenie wspólne dla dwóch lub więcej nieudanych poprawek i testuje je bezpośrednio przed następną poprawką.
- [Subtract Before You Add](../../skills/principle-subtract-before-you-add/SKILL.md) usuwa zbędny balast przed dalszym budowaniem.
- [Minimize Reader Load](../../skills/principle-minimize-reader-load/SKILL.md) ogranicza warstwy i ukryty stan, który czytelnik musi pamiętać.
- [Outcome-Oriented Execution](../../skills/principle-outcome-oriented-execution/SKILL.md) doprowadza przepisywany kod do docelowego projektu zamiast zachowywać tymczasowe stany zgodności.
- [Experience First](../../skills/principle-experience-first/SKILL.md) wybiera wynik dla użytkownika zamiast wygody implementacji.
- [Exhaust the Design Space](../../skills/principle-exhaust-the-design-space/SKILL.md) buduje dwa lub trzy konkurencyjne prototypy, gdy nie ma precedensu.
- [Build the Lever](../../skills/principle-build-the-lever/SKILL.md) tworzy skrypt, który wykonuje pracę lub udowadnia jej poprawność, aby recenzent mógł go uruchomić ponownie. Gdy agent stale wykonuje to samo ręcznie, każ mu napisać narzędzie lub skill, którego mu brakowało. Jeśli skrypt może za każdym razem wykonać krok tak samo, użyj skryptu, a agentów zachowaj do decyzji wymagających oceny.

Zasady architektury decydują o tym, gdzie znajdują się stan, walidacja i zgodność:

- [Model the Domain](../../skills/principle-model-the-domain/SKILL.md) zapisuje powtarzające się reguły w jednej strukturze, a nie w rozproszonych instrukcjach warunkowych.
- [Boundary Discipline](../../skills/principle-boundary-discipline/SKILL.md) przeprowadza walidację na granicy i ufa wewnętrznym typom.
- [Type System Discipline](../../skills/principle-type-system-discipline/SKILL.md) sprawia, że niedozwolonych stanów nie da się wyrazić.
- [Make Operations Idempotent](../../skills/principle-make-operations-idempotent/SKILL.md) doprowadza ponowienia do tego samego stanu końcowego.
- [Migrate Callers Then Delete Legacy APIs](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) przeprowadza migrację i usunięcie w jednej serii zmian.
- [Separate Before Serializing Shared State](../../skills/principle-separate-before-serializing-shared-state/SKILL.md) usuwa współdzielenie przed dodaniem koordynacji.

Zasady weryfikacji określają, co uznaje się za dowód:

- [Prove It Works](../../skills/principle-prove-it-works/SKILL.md) weryfikuje rzeczywisty artefakt, a nie jego zamiennik.
- [Fix Root Causes](../../skills/principle-fix-root-causes/SKILL.md) odtwarza błąd i śledzi go do przyczyny przed zmianą kodu.
- [Sequence Work into Verifiable Units](../../skills/principle-sequence-verifiable-units/SKILL.md) kończy każdą małą część kontrolą przed rozpoczęciem następnej.
- [Test Behavior, Not Implementation](../../skills/principle-test-behavior-not-implementation/SKILL.md) sprawdza to, co mogą zaobserwować użytkownicy kodu, więc test kończy się niepowodzeniem, gdy to zachowanie przestaje działać, i nadal działa po zmianie wnętrza kodu.
- [Explain the Number](../../skills/principle-explain-the-number/SKILL.md) wskazuje, co ogranicza zmierzoną liczbę, i wyklucza, że pomiar dotyczył czegoś innego, zanim ktokolwiek jej zaufa lub ją zaraportuje. [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) zamienia tę zasadę w siedem pytań, na które odpowiadasz na podstawie rzeczywistych uruchomień.

Zasady delegowania utrzymują porządek w pracy równoległej:

- [Guard the Context Window](../../skills/principle-guard-the-context-window/SKILL.md) przekazuje czytanie dużych ilości materiału subagentom i zachowuje ustalenia w głównym czacie.
- [Never Block on the Human](../../skills/principle-never-block-on-the-human/SKILL.md) wykonuje odwracalną pracę i przedstawia wynik.

Oraz jedna metazasada:

- [Encode Lessons in Structure](../../skills/principle-encode-lessons-in-structure/SKILL.md) zamienia radę, którą powtórzyłeś dwukrotnie, w regułę lintera, kontrolę lub skrypt. [`/correct`](../../skills/correct/SKILL.md) stosuje ją do całego repozytorium, jak pokazuje rozdział [Dostosowanie do siebie](./09-make-it-yours.md#fix-the-environment-with-correct).

Nie ucz się tej listy na pamięć. Przejrzyj ją teraz i wróć do niej, gdy zauważysz, że agent robi coś, czemu zapobiegłaby jedna z tych nazw. W ten sposób zapamiętasz to słownictwo.

Dalej: [Dostosowanie do siebie](./09-make-it-yours.md).
