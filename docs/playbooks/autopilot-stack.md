---
title: "Autopilot dla stosu zmian"
description: "Playbook Autopilot-stack z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Autopilot dla stosu zmian

<span class="doc-tag">Playbook · <code>autopilot-stack</code></span>

<GuideBox>

**Po co jest ten playbook.** Uruchamia pełny autopilot bez scalania zmian. Przygotowuje zweryfikowane PR, także zależne od siebie i ułożone w stos, a decyzję o scaleniu zostawia operatorowi.

**Kiedy go użyć.** Gdy kilka zadań buduje na sobie nawzajem albo gdy chcesz, aby agenci przygotowali całą serię zmian, ale sam chcesz zdecydować o ich scaleniu.

**Co daje w praktyce.** Każdy zależny PR opiera się na gałęzi poprzedniego PR. Po przekazaniu zmian operatorowi nikt nie wypycha kolejnych zmian bez jego zgody.

</GuideBox>

## Tłumaczenie

### Autopilot-stack {#autopilot-stack}

Uruchom playbook Autopilot-full, ale nie scalaj zmian.

1. **Zamiast kroku 5 zatrzymaj się po weryfikacji.** Zatrzymaj się, gdy każdy PR jest zweryfikowany i przechodzi kontrole na swoim bieżącym ostatnim commicie, a następnie przekaż PR operatorowi. Po przekazaniu nikt nie wypycha zmian bez zgody operatora. Każdy prompt kolejnego cyklu pętli wskazuje ten plik, dzięki czemu w każdym cyklu widoczna jest reguła zakazująca scalania.
2. **Układaj PR w stos tylko wtedy, gdy opiera się on na innym PR.** To jedyny wyjątek od kroku 3. Oprzyj PR na gałęzi innego PR zamiast na głównej gałęzi, zgodnie z `playbooks/opening-a-pr.md`. Zamiast rebase na główną gałąź z kroku 2 każdy PR wykonuje rebase na gałąź nadrzędnego PR, a pierwszy PR w stosie wykonuje rebase na główną gałąź. Nowy ostatni commit w niższym PR powoduje ponowne ułożenie PR znajdujących się nad nim, a PR, którego `git patch-id` nie zmienił się podczas ponownego układania, zachowuje swój werdykt.

**Odpowiedź:** wymień każdy PR wraz z jego werdyktem, zamiast podawać, co scalono.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/autopilot-stack.md</div>

<<< @/sources/skills/poteto-mode/playbooks/autopilot-stack.md {md}

</details>

Zobacz też: [Pełny autopilot](/playbooks/autopilot-full), [Dostarczanie zmian](/playbooks/shipping).
