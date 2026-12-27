@@pl-guide
**Po co jest ten playbook.** Przygotowuje zakończoną pracę do przeglądu i otwiera pull request. Jest ostatnim etapem pozostałych playbooków, które dostarczają zmiany.

**Kiedy go użyć.** Gdy zmiany są gotowe i zweryfikowane, a chcesz przedstawić je zespołowi jako czytelny zestaw commitów.

**Co daje w praktyce.** Recenzent dostaje krótki opis: dlaczego zmiana powstała, co obejmuje, jaki jest zasięg jej skutków i jak ją zweryfikowano. PR jest od razu gotowy do przeglądu.

@@en-guide
**Purpose.** Prepares completed work for review and opens a pull request. It is the final stage of the other playbooks that deliver changes.

**When to use it.** When changes are ready and verified and you want to present them to the team as a clear set of commits.

**What it gives you.** The reviewer gets a short description of why the change was made, what it covers, its blast radius, and how it was verified. The PR is ready for review immediately.

@@pl
### Opening a PR

Wywoływany na końcu każdego innego playbooka.

Pracuj w worktree Git (osobnym katalogu roboczym Git) utworzonym z głównej gałęzi i nie umieszczaj w nim niepowiązanych prac. Uporządkuj historię przez rebase w małe commity nadające się do scalenia. Przed commitem uruchom na diffie `/deslop` z `cursor-team-kit`.

Tytuł: `type(scope): subject`, z nazwą rzeczywistego symbolu, jeśli to on zawiera zmianę. Treść: minutowe wprowadzenie, poniżej 40 linii, z następującymi nagłówkami `##` w podanej kolejności, z pominięciem pustych sekcji: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (tylko odrzucone alternatywy, o które recenzent mógłby inaczej zapytać), `## Blast Radius`, `## Verification`.

Układaj kolejne zmiany w stos według gałęzi bazowej. Otwieraj PR jako gotowe do przeglądu, używając narzędzia do PR przypisanego do danego uruchomienia, z `draft: false`. Jeśli takiego narzędzia nie ma, użyj `gh pr create` bez `--draft` albo `origin pr create --status open`, gdy CLI Origin rozpoznaje repozytorium. Otwarcie PR nie rozpoczyna jego pilnowania.

@@pl-after
Zobacz też: [Pilnowanie PR](site:playbooks/babysit), [Dostarczanie zmian](site:playbooks/shipping).

@@en-after
See also: [Babysit](site:playbooks/babysit), [Shipping](site:playbooks/shipping).

