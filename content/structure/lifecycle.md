@@pl-guide
**Po co jest.** Pokazuje na jednym przykładzie, jak zadanie przechodzi od `/poteto-mode` przez playbook, skille i zasady do zweryfikowanego PR.

**Kiedy użyć.** Gdy znasz już poszczególne elementy pstack i chcesz zobaczyć, jak współpracują podczas rzeczywistej pracy.

**Co daje w praktyce.** Na każdym etapie wiesz, co robi agent, który plik określa jego działanie i jaki dowód kończy dany etap.

@@en-guide
**Purpose.** Uses one example to show how a task moves from `/poteto-mode` through a playbook, skills, and principles to a verified PR.

**When to use.** When you know the individual elements of pstack and want to see how they work together during real work.

**In practice.** At each stage, you know what the agent does, which file defines its behavior, and what evidence completes that stage.

@@pl
## Przykładowe zadanie

Użytkownik wysyła prompt:

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

Poniższe dziesięć kroków łączy instrukcje [`poteto-mode`](site:entry/poteto-mode) z playbookiem [Naprawa błędu](site:playbooks/bug-fix). Inne playbooki mają inną kolejność, ale większość kończy się weryfikacją i otwarciem PR.

<FlowDiagram name="lifecycle" />

## Przebieg

| Krok | Co robi agent | Źródło instrukcji | Wynik |
|---|---|---|---|
| 1 | Odbiera zadanie. Użytkownik wybiera `/poteto-mode` z menu `/` przed wpisaniem treści. | `poteto-mode/SKILL.md` | Skill dołączony do wiadomości. |
| 2 | Powtarza cel użytkownika i najmniejszą zmianę, która go spełnia. Czyta indeks zasad. | Sekcje Non-negotiables i Principles | Jasno określony cel, od którego zaczynają się instrukcje dla subagentów, PR i raport. |
| 3 | Wybiera playbook Bug fix i kopiuje jego kroki do listy zadań. | `playbooks/bug-fix.md` | Lista kroków widoczna dla użytkownika. |
| 4 | Sam odtwarza błąd w odpowiednim interfejsie. | Bug fix, krok 1 | Zapisany przebieg zakończony błędem. |
| 5 | Formułuje hipotezy i wyklucza je za pomocą dowodów z działania programu. Sprawdza historię przez `why`. | Bug fix, krok 2; [Fix Root Causes](site:principles/fix-root-causes) | Potwierdzona przyczyna źródłowa. |
| 6 | Planuje poprawkę. Jeśli poprawka przekracza granicę funkcji, używa `architect`. | Bug fix, krok 3 | Określony zakres poprawki. |
| 7 | Deleguje implementację nowemu `poteto-agent`. Subagent najpierw czyta `worker.md` i `poteto-mode`. | [`poteto-agent`](site:agents/poteto-agent), [`worker.md`](site:agents/worker) | Zmiana w kodzie, której diff przegląda agent prowadzący. |
| 8 | Ponownie sprawdza ten sam przypadek w tym samym interfejsie. | Bug fix, krok 4; Prove It Works | Dowód, że błąd już nie występuje. |
| 9 | Układa commity: najpierw test zakończony niepowodzeniem, potem poprawka. Przed commitem czyści kod, a przed przeglądem komentarze. | Bug fix, krok 5; `tdd`, `/deslop`, `no-comments` | Uporządkowana historia zmian. |
| 10 | Otwiera PR i odpowiada użytkownikowi, podając przyczynę, poprawkę i wyniki weryfikacji. | Opening a PR | Gotowy do przeglądu PR i raport. |

## Gdzie praca może się zatrzymać

- **Nie da się odtworzyć błędu.** Agent próbuje odtworzyć czynnik wyzwalający, zawęzić warunki lub dodać instrumentację. Zwraca się do użytkownika dopiero po wykorzystaniu dostępnych możliwości.
- **Dowody obalają hipotezę.** Agent wycofuje zmiany wynikające z tej hipotezy.
- **Wynik weryfikacji jest nierozstrzygający.** Nie oznacza to zaliczenia. Agent zgłasza taki wynik.
- **Działanie jest nieodwracalne.** Agent zatrzymuje się przed wdrożeniem, usunięciem danych, wymuszonym wypchnięciem zmian do współdzielonej gałęzi lub wysłaniem wiadomości do klienta.
- **Użytkownik rozpoczyna inne zadanie.** Zwrot „new task” powoduje ponowne wybranie playbooka.

## Co dzieje się po otwarciu PR

Otwarcie PR nie oznacza scalenia. Playbook Babysit doprowadza PR do gotowości do scalenia, rozwiązując konflikty i obsługując komentarze, w tym [komentarze Bugbota](site:entry/bugbot-triage). Playbook Shipping zleca niezależną weryfikację i dopiero wtedy scala zmiany. Więcej informacji zawiera rozdział [Weryfikacja i dostarczanie zmian](site:guide/06-verify-and-ship).

@@en
## Example task

The user sends this prompt:

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

The ten steps below combine the instructions in [`poteto-mode`](site:entry/poteto-mode) with the [Bug fix](site:playbooks/bug-fix) playbook. Other playbooks follow a different sequence, but most end with verification and opening a PR.

<FlowDiagram name="lifecycle" />

## Steps

| Step | What the agent does | Source of instructions | Result |
|---|---|---|---|
| 1 | Receives the task. The user selects `/poteto-mode` from the `/` menu before typing the content. | `poteto-mode/SKILL.md` | The skill is attached to the message. |
| 2 | Restates the user's goal and the smallest change that meets it. Reads the principles index. | Non-negotiables and Principles sections | A clear goal that opens subagent briefs, the PR, and the report. |
| 3 | Chooses the Bug fix playbook and copies its steps into the todo list. | `playbooks/bug-fix.md` | A list of steps visible to the user. |
| 4 | Reproduces the bug itself in the appropriate interface. | Bug fix, step 1 | A recorded run that ends in the failure. |
| 5 | Forms hypotheses and eliminates them using runtime evidence. Checks history with `why`. | Bug fix, step 2; [Fix Root Causes](site:principles/fix-root-causes) | A confirmed root cause. |
| 6 | Plans the fix. If the fix crosses a function boundary, uses `architect`. | Bug fix, step 3 | A defined scope for the fix. |
| 7 | Delegates implementation to a fresh `poteto-agent`. The subagent first reads `worker.md` and `poteto-mode`. | [`poteto-agent`](site:agents/poteto-agent), [`worker.md`](site:agents/worker) | A code change whose diff is reviewed by the leading agent. |
| 8 | Checks the same case again in the same interface. | Bug fix, step 4; Prove It Works | Evidence that the bug is gone. |
| 9 | Orders commits: first the failing test, then the fix. Cleans the code before committing and the comments before review. | Bug fix, step 5; `tdd`, `/deslop`, `no-comments` | An ordered history of changes. |
| 10 | Opens a PR and tells the user the cause, the fix, and the verification results. | Opening a PR | A PR ready for review and a report. |

## Where work can stop

- **The bug cannot be reproduced.** The agent tries to reproduce the trigger, narrow the conditions, or add instrumentation. It turns to the user only after exhausting the available options.
- **Evidence disproves a hypothesis.** The agent reverts changes based on that hypothesis.
- **Verification is inconclusive.** This does not count as a pass. The agent reports that result.
- **An action is irreversible.** The agent pauses before a deployment, data deletion, a force-push to a shared branch, or a message to a customer.
- **The user starts another task.** The phrase "new task" causes the agent to choose a playbook again.

## What happens after the PR is opened

Opening a PR does not mean merging it. The Babysit playbook brings the PR to merge readiness by resolving conflicts and handling comments, including [Bugbot comments](site:entry/bugbot-triage). The Shipping playbook commissions independent verification and only then merges the changes. See [Verify and ship](site:guide/06-verify-and-ship) for more information.
