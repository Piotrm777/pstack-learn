---
title: "Rozpoznanie problemu"
description: "Playbook Investigation z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Rozpoznanie problemu

<span class="doc-tag">Playbook · <code>investigation</code></span>

<GuideBox>

**Po co jest ten playbook.** Daje agentowi uporządkowany sposób odpowiedzi na pytanie o kod. Wynikiem jest wyjaśnienie oparte na źródłach albo rekomendacja, bez zmian w kodzie.

**Kiedy go użyć.** Gdy chcesz zrozumieć, jak działa dana część systemu, dlaczego powstała w obecnej postaci albo które z kilku rozwiązań wybrać. Na przykład: „Gdzie aplikacja oblicza termin płatności faktury?”.

**Co daje w praktyce.** Agent śledzi odpowiedni kod i przedstawia uporządkowany opis z najważniejszymi pojęciami, miejscami w repozytorium i pułapkami. Jeśli pytanie prowadzi do zmiany w kodzie, wraca do ciebie, zanim przejdzie do naprawy lub nowej funkcji.

</GuideBox>

## Tłumaczenie

### Investigation {#investigation}

**Ty odpowiadasz za treść odpowiedzi. Planuj, kieruj pracą, pisz.**

Zadania rozpoznania problemu są tylko do odczytu. Ich wynikiem jest wyjaśnienie z odwołaniami do źródeł lub rekomendacja, a nie zmiana w kodzie.

1. Prześledź kod, którego dotyczy pytanie. W przypadku pytań o motywację skorzystaj również ze skilla **why**.
2. Punkt kontrolny przepustowości (throughput checkpoint) pozostaje jedną linią: `throughput checkpoint: n/a, read-only investigation`.
3. Przygotuj wynik (Przegląd / Kluczowe pojęcia / Jak to działa / Gdzie co się znajduje / Pułapki) albo rekomendację z tabelą kompromisów, jeśli zadanie polega na wyborze między alternatywami.
4. Zastosuj do odpowiedzi skill **unslop**.

Bez PR, bez pilnowania PR i bez `architect`, chyba że rozpoznanie poprzedza zmianę w kodzie. Jeśli tak jest, oddaj sprawę użytkownikowi i przekieruj pracę do playbooka Bug fix lub Feature.

**Odpowiedź:** wynik rozpoznania. W odpowiedziach na pytanie „czy mamy pewność?” przedstaw swoją rzeczywistą ocenę wraz z uzasadnieniem. Zaprotestuj, jeśli założenie jest błędne (zobacz sekcję Autonomy).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/investigation.md</div>

<<< @/sources/skills/poteto-mode/playbooks/investigation.md {md}

</details>

Zobacz też: [Naprawa błędu](/playbooks/bug-fix), [Nowa funkcja](/playbooks/feature).
