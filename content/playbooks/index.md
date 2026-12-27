@@pl-desc
Jak działają playbooki w pstack 0.15.51, jak /poteto-mode wybiera playbook i katalog wszystkich 22 playbooków.

@@en-desc
How playbooks work in pstack 0.15.51, how /poteto-mode chooses one, and a catalog of all 22 playbooks.

@@pl-guide
**Po co są playbooki.** Playbook to zapisany proces pracy dla określonego rodzaju zadania. Określa kolejność kroków, sposób sprawdzenia wyniku i to, co agent ma zawrzeć w odpowiedzi.

**Kiedy ich użyć.** Opisz cel w trybie `/poteto-mode`. Nie musisz znać nazw playbooków: agent sam dopasuje jeden z nich do zadania.

**Co daje w praktyce.** To samo zadanie przebiega w przewidywalny sposób. Rozpoznanie problemu kończy się wyjaśnieniem, naprawa błędu zweryfikowaną poprawką, a dostarczanie zmian scaleniem tylko niezależnie sprawdzonych PR.

@@en-guide
**Purpose.** A playbook is a written workflow for a specific kind of task. It defines the order of steps, how to check the result, and what the agent must include in its reply.

**When to use them.** Describe your goal in `/poteto-mode`. You do not need to know the playbook names: the agent matches one to the task itself.

**What they give you.** The same kind of task proceeds predictably. An investigation ends with an explanation, a bug fix with a verified change, and delivery with only independently verified PRs being merged.

@@pl
<SectionHero section="playbooks" />

## Jak działają playbooki {#how-playbooks-work}

W pstack 0.15.51 są 22 playbooki. Każdy znajduje się w osobnym pliku w katalogu `skills/poteto-mode/playbooks/`. Czat, w którym wywołujesz [`/poteto-mode`](site:entry/poteto-mode), sam wykonuje wybrany playbook. Gdy krok wymaga pomocy, agent uruchamia subagenta typu `poteto-agent`, chyba że dany skill prowadzący własny proces pracy, taki jak `interrogate` lub `swarm`, określa inny typ.

Większość playbooków zaczyna się od wskazania, za co odpowiada agent, a kończy opisem oczekiwanej odpowiedzi. W trakcie pracy agent korzysta ze skilli narzędziowych, na przykład `architect` do zaprojektowania zmiany obejmującej więcej niż jedną funkcję. Decyzje podejmuje zgodnie z [zasadami](site:principles/index).

Playbooki mogą przekazywać sobie pracę. Rozpoznanie, które prowadzi do zmiany w kodzie, wraca do użytkownika i przechodzi do naprawy błędu lub nowej funkcji. Playbooki zmieniające kod kończą się zwykle playbookiem [Otwieranie PR](site:playbooks/opening-a-pr).

## Jak `/poteto-mode` wybiera playbook {#choosing-a-playbook}

1. **Określa cel.** W odpowiedzi na pierwszą wiadomość agent powtarza własnymi słowami cel użytkownika i najmniejszą zmianę, która go spełnia.
2. **Uwzględnia zasady.** Sekcja zasad w `poteto-mode` stanowi podstawę decyzji o tym, kiedy zastosować poszczególne instrukcje.
3. **Dopasowuje zadanie.** Agent porównuje zadanie z dostępnymi playbookami i otwiera plik `playbooks/<title>.md`, gdzie tytuł jest zapisany małymi literami z łącznikami.
4. **Tworzy listę zadań.** Zanim zacznie, kopiuje kroki playbooka do narzędzia obsługującego listę zadań. Następnie wywołuje kolejne skille wtedy, gdy wymagają tego kroki.
5. **Obsługuje pozostałe przypadki.** Duża praca, praca przekrojowa, praca bez nadzoru lub zadanie, do którego nie pasuje żaden playbook, trafiają do skilla `figure-it-out`, który projektuje proces pracy dla tego zadania.

<FlowDiagram name="routing" />

| Co opisujesz | Wybierany playbook |
|---|---|
| Pytanie, które nie wymaga zmiany kodu | [Rozpoznanie problemu](site:playbooks/investigation) |
| Nieprawidłowe działanie programu | [Naprawa błędu](site:playbooks/bug-fix) |
| Nowe zachowanie systemu | [Nowa funkcja](site:playbooks/feature) |
| Zmiana wyłącznie struktury kodu | [Refaktoryzacja](site:playbooks/refactoring) |
| Zmierzony spadek wydajności | [Problem z wydajnością](site:playbooks/perf-issue) |

### Jak opisać zadanie {#writing-a-prompt}

Napisz, co chcesz osiągnąć i po czym poznać, że praca jest skończona. Dodaj znane objawy oraz ograniczenia, na przykład „na razie nie zmieniaj kodu”.

```text
/poteto-mode po zapisaniu formularza znika wybrana data. Najpierw odtwórz błąd, potem go napraw i pokaż wynik przed poprawką i po niej.
```

W tym przykładzie agent wybierze [Naprawę błędu](site:playbooks/bug-fix). Więcej przykładów znajdziesz w rozdziale [Codzienna praca z poteto-mode](site:guide/02-poteto-mode).

## Katalog playbooków {#catalog}

Podział na kategorie ułatwia przeglądanie listy. Każda strona zawiera omówienie, pełne polskie tłumaczenie i zwijany angielski oryginał.

### Rozpoznanie i diagnostyka {#playbooks-diagnosis}

<CatalogGrid section="playbooks" category="diagnosis" />

### Tworzenie i zmienianie kodu {#playbooks-changes}

<CatalogGrid section="playbooks" category="changes" />

### Wydajność {#playbooks-performance}

<CatalogGrid section="playbooks" category="performance" />

### Skille i ewaluacja {#playbooks-skills}

<CatalogGrid section="playbooks" category="skills" />

### Pull requesty i dostarczanie zmian {#playbooks-delivery}

<CatalogGrid section="playbooks" category="delivery" />

### Planowanie i praca autonomiczna {#playbooks-autonomy}

<CatalogGrid section="playbooks" category="autonomy" />

### Sesje i porządkowanie środowiska {#playbooks-sessions}

<CatalogGrid section="playbooks" category="sessions" />

## Powiązane strony {#related}

- [Zasady](site:principles/index): 24 reguły, które kierują decyzjami agenta we wszystkich playbookach.
- [Cykl zadania](site:structure/lifecycle): przebieg pracy od polecenia użytkownika do końcowej odpowiedzi.
@@en
<SectionHero section="playbooks" />

## How playbooks work {#how-playbooks-work}

pstack 0.15.51 includes 22 playbooks. Each lives in a separate file in `skills/poteto-mode/playbooks/`. The chat in which you invoke [`/poteto-mode`](site:entry/poteto-mode) runs the selected playbook itself. When a step needs help, the agent starts a subagent of type `poteto-agent`, unless a skill with its own workflow, such as `interrogate` or `swarm`, specifies a different type.

Most playbooks begin by stating what the agent owns and end by describing the expected reply. Along the way, the agent uses tool skills, such as `architect` to design a change that spans more than one function. It makes decisions according to the [principles](site:principles/index).

Playbooks can hand work to one another. An investigation that leads to a code change returns to the user and moves to Bug fix or Feature. Playbooks that change code usually end with [Opening a PR](site:playbooks/opening-a-pr).

## How `/poteto-mode` chooses a playbook {#choosing-a-playbook}

1. **It establishes the goal.** In response to the first message, the agent restates the user's goal and the smallest change that meets it.
2. **It takes the principles into account.** The Principles section of `poteto-mode` is the basis for deciding when to apply individual instructions.
3. **It matches the task.** The agent compares the task with the available playbooks and opens `playbooks/<title>.md`, where the title is written in lowercase with hyphens.
4. **It creates a todo list.** Before starting, it copies the playbook's steps into the todo list tool. It then calls other skills as the steps require them.
5. **It handles other cases.** Large, cross-cutting, or unattended work, or a task that matches no playbook, goes to the `figure-it-out` skill, which designs a workflow for that task.

<FlowDiagram name="routing" />

| What you describe | Selected playbook |
|---|---|
| A question that requires no code change | [Investigation](site:playbooks/investigation) |
| Incorrect program behavior | [Bug fix](site:playbooks/bug-fix) |
| New system behavior | [Feature](site:playbooks/feature) |
| A change to code structure only | [Refactoring](site:playbooks/refactoring) |
| A measured slowdown | [Perf issue](site:playbooks/perf-issue) |

### How to describe a task {#writing-a-prompt}

Say what you want to achieve and how to tell that the work is done. Add any known symptoms and constraints, for example "don't change any code yet."

```text
/poteto-mode the selected date disappears after saving the form. Repro first, then fix it and show me the result before and after the fix.
```

In this example, the agent chooses [Bug fix](site:playbooks/bug-fix). You will find more examples in the chapter [Route work through /poteto-mode](site:guide/02-poteto-mode).

## Playbook catalog {#catalog}

The categories make the list easier to browse. Each page contains an overview, the original English documentation, and the raw source file.

### Investigation and diagnosis {#playbooks-diagnosis}

<CatalogGrid section="playbooks" category="diagnosis" />

### Building and changing code {#playbooks-changes}

<CatalogGrid section="playbooks" category="changes" />

### Performance {#playbooks-performance}

<CatalogGrid section="playbooks" category="performance" />

### Skills and evaluation {#playbooks-skills}

<CatalogGrid section="playbooks" category="skills" />

### Pull requests and delivery {#playbooks-delivery}

<CatalogGrid section="playbooks" category="delivery" />

### Planning and autonomous work {#playbooks-autonomy}

<CatalogGrid section="playbooks" category="autonomy" />

### Sessions and cleanup {#playbooks-sessions}

<CatalogGrid section="playbooks" category="sessions" />

## Related pages {#related}

- [Principles](site:principles/index): 24 rules that guide the agent's decisions across all playbooks.
- [Task lifecycle](site:structure/lifecycle): the course of work from the user's request to the final reply.
