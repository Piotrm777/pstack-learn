@@pl-guide
**Po co jest ten playbook.** Tworzy plan dużej zmiany podzielony na osobne PR. Każdy PR ma własne zależności, pliki, oczekiwany wynik i sposób weryfikacji.

**Kiedy go użyć.** Gdy zmiana wymaga kilku etapów lub kilku PR i chcesz najpierw ocenić plan. Dla jednego lub dwóch plików z oczywistym sposobem rozwiązania plan jest pomijany.

**Co daje w praktyce.** Otrzymujesz listę kontrolną, którą wykonawca realizuje punkt po punkcie. Plan wymaga sprawdzenia testów, działania w rzeczywistym interfejsie i wydajności. Implementacja zaczyna się dopiero po wyraźnej zgodzie operatora.

@@en-guide
**Purpose.** Creates a plan for a large change divided into separate PRs. Each PR has its own dependencies, files, expected result, and verification method.

**When to use it.** When a change requires several phases or several PRs and you want to assess the plan first. For one or two files with an obvious approach, the plan is skipped.

**What it gives you.** You receive a checklist that the executor works through item by item. The plan requires unit tests, checks in the real interface, and performance checks. Implementation starts only after the operator explicitly approves it.

@@pl
### Multi-phase or multi-PR plan

**Ty odpowiadasz za plan, a nie za kod. Plan jest listą kontrolną, którą właściciel wykonuje punkt po punkcie, a operator kontroluje na podstawie dowodów.** Wynikiem pracy jest plan. Nie implementuj.

1. Gdy zmiana obejmuje jeden lub dwa pliki, a sposób jej wykonania jest oczywisty, pomiń plan. Napisz o tym i zatrzymaj się.
2. Zanim zaczniesz pisać, rozstrzygnij otwarte pytania za pomocą prototypu, zgodnie z `playbooks/prototype.md`. Pytaj operatora tylko o decyzje dotyczące produktu lub preferencji, których nie rozstrzygnie żadne uruchomienie.
3. Napisz plik planu. Zacznij od tego, co się zmienia, identyfikatorów PR w kolejności scalania oraz grafu zależności, który określa, które PR są niezależne i odchodzą od głównej gałęzi, które czekają na inne oraz których plików każdy z nich może dotyczyć. Następnie dodaj jedną sekcję na każdy PR. Jeden PR to jedna zmiana z własnymi dowodami (skill zasady **sequence-verifiable-units**). Każda sekcja zawiera pola do zaznaczenia dotyczące zależności, edytowanych plików, jednej zmiany, którą wprowadza, widocznego wyniku i jego weryfikacji.
4. Same testy nie są wystarczającą weryfikacją. PR jest zweryfikowany tylko wtedy, gdy zaznaczono wszystkie jego pola dotyczące testów jednostkowych, działania na żywo i wydajności. Każde pole dotyczące działania na żywo uruchamia rzeczywisty interfejs z konkretnym scenariuszem i warunkiem zaliczenia. Pole dotyczące wydajności podaje wskaźnik, sposób pomiaru, najpierw zmierzoną wartość bazową z głównej gałęzi oraz liczbę oznaczającą niepowodzenie. PR zmieniający interakcję czeka przed scaleniem na przegląd operatora.
5. Przekaż ścieżkę do planu i zatrzymaj się. Wykonanie rozpoczyna się po wyraźnej zgodzie operatora.

**Odpowiedź:** ścieżka do planu, identyfikatory PR wraz z zależnościami i zestawem PR wymagających przeglądu oraz to, co pozostaje nieudowodnione.

@@pl-after
Zobacz też: [Prototyp](site:playbooks/prototype), [Dziel pracę na sprawdzalne części](site:principles/sequence-verifiable-units), [Autopilot dla stosu zmian](site:playbooks/autopilot-stack).

@@en-after
See also: [Prototype](site:playbooks/prototype), [Sequence work into verifiable units](site:principles/sequence-verifiable-units), [Autopilot-stack](site:playbooks/autopilot-stack).

