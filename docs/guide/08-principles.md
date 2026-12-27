---
title: "Korzystanie z zasad"
description: "Korzystanie z zasad"
---

# Korzystanie z zasad

<GuideBox>

**Po co jest.** Pokazuje, jak krótką nazwą zasady skorygować pracę agenta w trakcie zadania.

**Kiedy użyć.** Gdy agent dodaje zbędny kod, ogłasza sukces bez sprawdzenia programu lub podejmuje inną decyzję sprzeczną z zasadami pstack.

**Co daje w praktyce.** Zamiast pisać długą instrukcję, podajesz nazwę zasady. Agent czyta jej pełny opis i w odpowiedzi wskazuje decyzję, którą ta zasada zmieniła.

</GuideBox>

## Tłumaczenie

pstack zawiera 24 zasady zapisane jako osobne skille. `/poteto-mode` czyta ich indeks na początku każdego wieloetapowego zadania, stosuje te, które pasują do zadania, i w odpowiedzi wymienia każdą zastosowaną zasadę wraz z decyzją, którą zmieniła.

Nie wywołujesz zasad. Używasz ich nazw do kierowania pracą. Każda nazwa wskazuje kompletną regułę, którą agent już przeczytał, więc jedno wyrażenie zmienia kierunek pracy precyzyjniej niż akapit instrukcji.

### Kierowanie pracą w praktyce {#steering-in-practice}

Załóżmy, że agent zamierza dokleić nowy adapter do trzech istniejących:

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

Załóżmy, że ogłasza sukces, ponieważ budowanie zakończyło się powodzeniem:

```text
apply prove it works. run the real import flow and show me the written records.
```

Załóżmy, że dwie równoległe próby zamierzają zapisywać do tej samej gałęzi:

```text
separate before serializing shared state. give each attempt its own worktree, no locks.
```

Każde wyrażenie działa, ponieważ stojąca za nim reguła jest konkretna. Agent nadal musi w odpowiedzi powiedzieć, którą decyzję zmieniła reguła. Przywołanie zasady bez powiązanej decyzji oznacza, że agent wymienił regułę, ale jej nie zastosował.

### 24 zasady w skrócie {#the-24-briefly}

Zasady podstawowe decydują o tym, ile budować i kiedy przemyśleć projekt od nowa:

- [Laziness Protocol](/principles/laziness-protocol) preferuje usuwanie i najmniejszą zmianę rozwiązującą problem.
- [Foundational Thinking](/principles/foundational-thinking) wybiera podstawowe struktury danych przed napisaniem logiki.
- [Redesign from First Principles](/principles/redesign-from-first-principles) włącza nowe wymaganie tak, jakby istniało od pierwszego dnia.
- [Attack the Premise](/principles/attack-the-premise) zapisuje założenie wspólne dla dwóch lub więcej nieudanych poprawek i testuje je bezpośrednio przed następną poprawką.
- [Subtract Before You Add](/principles/subtract-before-you-add) usuwa zbędny balast przed dalszym budowaniem.
- [Minimize Reader Load](/principles/minimize-reader-load) ogranicza warstwy i ukryty stan, który czytelnik musi pamiętać.
- [Outcome-Oriented Execution](/principles/outcome-oriented-execution) doprowadza przepisywany kod do docelowego projektu zamiast zachowywać tymczasowe stany zgodności.
- [Experience First](/principles/experience-first) wybiera wynik dla użytkownika zamiast wygody implementacji.
- [Exhaust the Design Space](/principles/exhaust-the-design-space) buduje dwa lub trzy konkurencyjne prototypy, gdy nie ma precedensu.
- [Build the Lever](/principles/build-the-lever) tworzy skrypt, który wykonuje pracę lub udowadnia jej poprawność, aby recenzent mógł go uruchomić ponownie. Gdy agent stale wykonuje to samo ręcznie, każ mu napisać narzędzie lub skill, którego mu brakowało. Jeśli skrypt może za każdym razem wykonać krok tak samo, użyj skryptu, a agentów zachowaj do decyzji wymagających oceny.

Zasady architektury decydują o tym, gdzie znajdują się stan, walidacja i zgodność:

- [Model the Domain](/principles/model-the-domain) zapisuje powtarzające się reguły w jednej strukturze, a nie w rozproszonych instrukcjach warunkowych.
- [Boundary Discipline](/principles/boundary-discipline) przeprowadza walidację na granicy i ufa wewnętrznym typom.
- [Type System Discipline](/principles/type-system-discipline) sprawia, że niedozwolonych stanów nie da się wyrazić.
- [Make Operations Idempotent](/principles/make-operations-idempotent) doprowadza ponowienia do tego samego stanu końcowego.
- [Migrate Callers Then Delete Legacy APIs](/principles/migrate-callers-then-delete-legacy-apis) przeprowadza migrację i usunięcie w jednej serii zmian.
- [Separate Before Serializing Shared State](/principles/separate-before-serializing-shared-state) usuwa współdzielenie przed dodaniem koordynacji.

Zasady weryfikacji określają, co uznaje się za dowód:

- [Prove It Works](/principles/prove-it-works) weryfikuje rzeczywisty artefakt, a nie jego zamiennik.
- [Fix Root Causes](/principles/fix-root-causes) odtwarza błąd i śledzi go do przyczyny przed zmianą kodu.
- [Sequence Work into Verifiable Units](/principles/sequence-verifiable-units) kończy każdą małą część kontrolą przed rozpoczęciem następnej.
- [Test Behavior, Not Implementation](/principles/test-behavior-not-implementation) sprawdza to, co mogą zaobserwować użytkownicy kodu, więc test kończy się niepowodzeniem, gdy to zachowanie przestaje działać, i nadal działa po zmianie wnętrza kodu.
- [Explain the Number](/principles/explain-the-number) wskazuje, co ogranicza zmierzoną liczbę, i wyklucza, że pomiar dotyczył czegoś innego, zanim ktokolwiek jej zaufa lub ją zaraportuje. [`/benchmark-checklist`](/skills/benchmark-checklist) zamienia tę zasadę w siedem pytań, na które odpowiadasz na podstawie rzeczywistych uruchomień.

Zasady delegowania utrzymują porządek w pracy równoległej:

- [Guard the Context Window](/principles/guard-the-context-window) przekazuje czytanie dużych ilości materiału subagentom i zachowuje ustalenia w głównym czacie.
- [Never Block on the Human](/principles/never-block-on-the-human) wykonuje odwracalną pracę i przedstawia wynik.

Oraz jedna metazasada:

- [Encode Lessons in Structure](/principles/encode-lessons-in-structure) zamienia radę, którą powtórzyłeś dwukrotnie, w regułę lintera, kontrolę lub skrypt. [`/correct`](/skills/correct) stosuje ją do całego repozytorium, jak pokazuje rozdział [Dostosowanie do siebie](/guide/09-make-it-yours#fix-the-environment-with-correct).

Nie ucz się tej listy na pamięć. Przejrzyj ją teraz i wróć do niej, gdy zauważysz, że agent robi coś, czemu zapobiegłaby jedna z tych nazw. W ten sposób zapamiętasz to słownictwo.

Dalej: [Dostosowanie do siebie](/guide/09-make-it-yours).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/08-principles.md</div>

<<< @/sources/docs/guide/08-principles.md {md}

</details>
