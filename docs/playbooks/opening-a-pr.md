---
title: "Otwieranie PR"
description: "Playbook Opening a PR z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Otwieranie PR

<span class="doc-tag">Playbook · <code>opening-a-pr</code></span>

<GuideBox>

**Po co jest ten playbook.** Przygotowuje zakończoną pracę do przeglądu i otwiera pull request. Jest ostatnim etapem pozostałych playbooków, które dostarczają zmiany.

**Kiedy go użyć.** Gdy zmiany są gotowe i zweryfikowane, a chcesz przedstawić je zespołowi jako czytelny zestaw commitów.

**Co daje w praktyce.** Recenzent dostaje krótki opis: dlaczego zmiana powstała, co obejmuje, jaki jest zasięg jej skutków i jak ją zweryfikowano. PR jest od razu gotowy do przeglądu.

</GuideBox>

## Tłumaczenie

### Opening a PR {#opening-a-pr}

Wywoływany na końcu każdego innego playbooka.

Pracuj w worktree Git (osobnym katalogu roboczym Git) utworzonym z głównej gałęzi i nie umieszczaj w nim niepowiązanych prac. Uporządkuj historię przez rebase w małe commity nadające się do scalenia. Przed commitem uruchom na diffie `/deslop` z `cursor-team-kit`.

Tytuł: `type(scope): subject`, z nazwą rzeczywistego symbolu, jeśli to on zawiera zmianę. Treść: minutowe wprowadzenie, poniżej 40 linii, z następującymi nagłówkami `##` w podanej kolejności, z pominięciem pustych sekcji: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (tylko odrzucone alternatywy, o które recenzent mógłby inaczej zapytać), `## Blast Radius`, `## Verification`.

Układaj kolejne zmiany w stos według gałęzi bazowej. Otwieraj PR jako gotowe do przeglądu, używając narzędzia do PR przypisanego do danego uruchomienia, z `draft: false`. Jeśli takiego narzędzia nie ma, użyj `gh pr create` bez `--draft` albo `origin pr create --status open`, gdy CLI Origin rozpoznaje repozytorium. Otwarcie PR nie rozpoczyna jego pilnowania.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/opening-a-pr.md</div>

<<< @/sources/skills/poteto-mode/playbooks/opening-a-pr.md {md}

</details>

Zobacz też: [Pilnowanie PR](/playbooks/babysit), [Dostarczanie zmian](/playbooks/shipping).
