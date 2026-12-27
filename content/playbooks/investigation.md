@@pl-guide
**Po co jest ten playbook.** Daje agentowi uporządkowany sposób odpowiedzi na pytanie o kod. Wynikiem jest wyjaśnienie oparte na źródłach albo rekomendacja, bez zmian w kodzie.

**Kiedy go użyć.** Gdy chcesz zrozumieć, jak działa dana część systemu, dlaczego powstała w obecnej postaci albo które z kilku rozwiązań wybrać. Na przykład: „Gdzie aplikacja oblicza termin płatności faktury?”.

**Co daje w praktyce.** Agent śledzi odpowiedni kod i przedstawia uporządkowany opis z najważniejszymi pojęciami, miejscami w repozytorium i pułapkami. Jeśli pytanie prowadzi do zmiany w kodzie, wraca do ciebie, zanim przejdzie do naprawy lub nowej funkcji.

@@en-guide
**Purpose.** Gives the agent a structured way to answer a question about the code. The result is a cited explanation or a recommendation, with no code changes.

**When to use it.** When you want to understand how part of a system works, why it was built that way, or which of several options to choose. For example: "Where does the app calculate an invoice's due date?"

**What it gives you.** The agent traces the relevant code and produces an organized description covering key concepts, locations in the repository, and pitfalls. If the question leads to a code change, it returns to you before moving on to a fix or a new feature.

@@pl
### Investigation

**Ty odpowiadasz za treść odpowiedzi. Planuj, kieruj pracą, pisz.**

Zadania rozpoznania problemu są tylko do odczytu. Ich wynikiem jest wyjaśnienie z odwołaniami do źródeł lub rekomendacja, a nie zmiana w kodzie.

1. Prześledź kod, którego dotyczy pytanie. W przypadku pytań o motywację skorzystaj również ze skilla **why**.
2. Punkt kontrolny przepustowości (throughput checkpoint) pozostaje jedną linią: `throughput checkpoint: n/a, read-only investigation`.
3. Przygotuj wynik (Przegląd / Kluczowe pojęcia / Jak to działa / Gdzie co się znajduje / Pułapki) albo rekomendację z tabelą kompromisów, jeśli zadanie polega na wyborze między alternatywami.
4. Zastosuj do odpowiedzi skill **unslop**.

Bez PR, bez pilnowania PR i bez `architect`, chyba że rozpoznanie poprzedza zmianę w kodzie. Jeśli tak jest, oddaj sprawę użytkownikowi i przekieruj pracę do playbooka Bug fix lub Feature.

**Odpowiedź:** wynik rozpoznania. W odpowiedziach na pytanie „czy mamy pewność?” przedstaw swoją rzeczywistą ocenę wraz z uzasadnieniem. Zaprotestuj, jeśli założenie jest błędne (zobacz sekcję Autonomy).

@@pl-after
Zobacz też: [Naprawa błędu](site:playbooks/bug-fix), [Nowa funkcja](site:playbooks/feature).

@@en-after
See also: [Bug fix](site:playbooks/bug-fix), [Feature](site:playbooks/feature).

