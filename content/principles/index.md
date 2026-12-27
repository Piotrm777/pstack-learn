@@pl-desc
Jak 24 zasady inżynieryjne pstack 0.15.51 kierują decyzjami agenta we wszystkich playbookach i skillach.

@@en-desc
How the 24 engineering principles of pstack 0.15.51 guide agent decisions across all playbooks and skills.

@@pl-guide
**Po co są zasady.** Zasady określają, jak agent ma rozstrzygać powtarzające się problemy inżynieryjne: ile kodu napisać, jak zaprojektować dane, czym udowodnić poprawność i kiedy przekazać pracę subagentom.

**Kiedy ich użyć.** Agent stosuje je samodzielnie w trybie `/poteto-mode`. Możesz też użyć nazwy zasady, aby krótko skorygować kierunek jego pracy.

**Co daje w praktyce.** Różne playbooki i skille prowadzą do spójnych decyzji, a w odpowiedzi agenta widzisz, która zasada wpłynęła na konkretny wybór.

@@en-guide
**Purpose.** Principles define how the agent resolves recurring engineering problems: how much code to write, how to design data, what counts as proof, and when to hand work to subagents.

**When to use them.** The agent applies them on its own in `/poteto-mode`. You can also use a principle's name to briefly redirect its work.

**What they give you.** Different playbooks and skills lead to consistent decisions, and the agent's reply shows which principle influenced a specific choice.

@@pl
<SectionHero section="principles" />

## Jak zasady kierują pracą agenta {#how-principles-work}

Playbook opisuje **kolejność kroków** dla danego zadania. Skill narzędziowy opisuje **sposób wykonania** konkretnej czynności. Zasady określają natomiast **kryteria decyzji**, które obowiązują niezależnie od wybranego procesu pracy.

Każda z 24 zasad jest osobnym skillem o nazwie zaczynającej się od `principle-`. [`/poteto-mode`](site:entry/poteto-mode) zawiera ich indeks, w którym przy każdej zasadzie podano sytuację, w której ma zastosowanie. Na początku zadania wieloetapowego agent czyta ten indeks, a przed zastosowaniem zasady czyta w całości jej szczegółowy plik `SKILL.md`.

| Etap pracy | Przykładowa decyzja | Zasada |
|---|---|---|
| Planowanie nowej funkcji | Agent ustala strukturę danych przed napisaniem logiki. | [Modeluj domenę](site:principles/model-the-domain) |
| Refaktoryzacja | Agent usuwa martwy kod przed wprowadzeniem nowej struktury. | [Usuń, zanim dodasz](site:principles/subtract-before-you-add) |
| Delegowanie | Agent przekazuje analizę dużych plików subagentowi. | [Chroń okno kontekstu](site:principles/guard-the-context-window) |
| Zakończenie pracy | Agent uruchamia rzeczywistą funkcję, zanim uzna zadanie za ukończone. | [Udowodnij, że działa](site:principles/prove-it-works) |

Wiele playbooków i skilli wprost odsyła do zasad. Na przykład [Naprawa błędu](site:playbooks/bug-fix) odwołuje się do dzielenia pracy na sprawdzalne części, a [Refaktoryzacja](site:playbooks/refactoring) wymienia kilka zasad dotyczących porządkowania kodu. Zasady działają także wtedy, gdy dany krok ich nie wymienia: agent stosuje tę, której sytuacja pasuje do bieżącej decyzji.

## Odpowiedzialność za decyzje {#accountability}

W odpowiedzi agent wymienia każdą zasadę, która wpłynęła na decyzję, oraz konkretny wybór, który zmieniła. Może przywołać tylko te zasady, których szczegółowe pliki `SKILL.md` przeczytał w bieżącej sesji. Jeśli agent wymienia zasadę, ale nie wskazuje żadnej decyzji, oznacza to, że jej nie zastosował.

## Kierowanie pracą za pomocą nazw zasad {#steering}

Nie musisz osobno uruchamiać zasad. Wystarczy krótka uwaga w rozmowie:

```text
Zastosuj subtract before you add. Najpierw usuń nieaktualne adaptery, potem zaprojektuj resztę.
```

```text
Zastosuj prove it works. Uruchom prawdziwy import i pokaż zapisane rekordy.
```

Więcej przykładów znajdziesz w rozdziale oficjalnego przewodnika: [Korzystanie z zasad](site:guide/08-principles).

## Katalog zasad {#catalog}

Kategorie odpowiadają podziałowi w `poteto-mode`.

### Podstawowe {#principles-core}

<CatalogGrid section="principles" category="core" />

### Architektura {#principles-architecture}

<CatalogGrid section="principles" category="architecture" />

### Weryfikacja {#principles-verification}

<CatalogGrid section="principles" category="verification" />

### Delegowanie {#principles-delegation}

<CatalogGrid section="principles" category="delegation" />

### Meta {#principles-meta}

<CatalogGrid section="principles" category="meta" />

## Powiązane strony {#related}

- [Playbooki](site:playbooks/index): 22 procesy pracy, w których agent stosuje te zasady.
- [Architektura](site:structure/architecture): miejsce zasad w strukturze pstack.
@@en
<SectionHero section="principles" />

## How principles guide the agent {#how-principles-work}

A playbook describes **the order of steps** for a given task. A tool skill describes **how to perform** a specific activity. Principles define **decision criteria** that apply regardless of the chosen workflow.

Each of the 24 principles is a separate skill whose name starts with `principle-`. [`/poteto-mode`](site:entry/poteto-mode) contains an index that states when each principle applies. At the start of a multi-step task, the agent reads this index, and before applying a principle, it reads that principle's detailed `SKILL.md` file in full.

| Stage of work | Example decision | Principle |
|---|---|---|
| Planning a new feature | The agent settles the data structure before writing logic. | [Model the Domain](site:principles/model-the-domain) |
| Refactoring | The agent removes dead code before introducing the new structure. | [Subtract Before You Add](site:principles/subtract-before-you-add) |
| Delegation | The agent hands analysis of large files to a subagent. | [Guard the Context Window](site:principles/guard-the-context-window) |
| Finishing work | The agent runs the actual feature before declaring the task done. | [Prove It Works](site:principles/prove-it-works) |

Many playbooks and skills refer to principles directly. For example, [Bug fix](site:playbooks/bug-fix) refers to sequencing work into verifiable units, and [Refactoring](site:playbooks/refactoring) names several principles for cleaning up code. Principles also apply when a step does not mention them: the agent applies whichever principle matches the current decision.

## Accountability for decisions {#accountability}

In its reply, the agent names each principle that shaped a decision and the specific choice it changed. It may cite only principles whose detailed `SKILL.md` files it has read in the current session. If the agent names a principle without identifying a decision, it has not applied that principle.

## Steering with principle names {#steering}

You do not need to invoke principles separately. A short comment in the conversation is enough:

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

```text
apply prove it works. run the real import flow and show me the written records.
```

You will find more examples in the official guide chapter: [Steer with principle names](site:guide/08-principles).

## Principles catalog {#catalog}

The categories follow the grouping in `poteto-mode`.

### Core {#principles-core}

<CatalogGrid section="principles" category="core" />

### Architecture {#principles-architecture}

<CatalogGrid section="principles" category="architecture" />

### Verification {#principles-verification}

<CatalogGrid section="principles" category="verification" />

### Delegation {#principles-delegation}

<CatalogGrid section="principles" category="delegation" />

### Meta {#principles-meta}

<CatalogGrid section="principles" category="meta" />

## Related pages {#related}

- [Playbooks](site:playbooks/index): 22 workflows in which the agent applies these principles.
- [Architecture](site:structure/architecture): where principles fit into the structure of pstack.
