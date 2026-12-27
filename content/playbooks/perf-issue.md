@@pl-guide
**Po co jest ten playbook.** Wiąże każdą optymalizację z pomiarem. Agent nie ocenia wydajności wyłącznie na podstawie czytania kodu źródłowego.

**Kiedy go użyć.** Gdy konkretna operacja działa zbyt wolno lub zużywa zbyt wiele zasobów i chcesz jednorazowo to poprawić. Na przykład: „Lista zamówień otwiera się kilka sekund. Przyspiesz ją”.

**Co daje w praktyce.** Agent zapisuje pomiar początkowy, szuka najtańszego sposobu usunięcia zbędnej pracy i po poprawce mierzy ponownie. W PR podaje liczby sprzed zmiany i po niej. Jeśli chcesz poprawiać jeden wskaźnik przez wiele iteracji, właściwszy jest playbook stopniowej poprawy wyników.

@@en-guide
**Purpose.** Ties every optimization to a measurement. The agent does not judge performance solely by reading source code.

**When to use it.** When a specific operation is too slow or uses too many resources and you want a one-off fix. For example: "The order list takes several seconds to open. Speed it up."

**What it gives you.** The agent records a baseline, looks for the cheapest way to remove unnecessary work, and measures again after the fix. The PR reports the numbers before and after the change. To improve one metric over many iterations, use the Hillclimb playbook instead.

@@pl
### Perf issue

**Ty odpowiadasz za cały przebieg pomiarów. Planuj, przeglądaj i weryfikuj liczby.** Powiąż każdą poprawkę z pomiarem, nie czytaj kodu źródłowego zamiast mierzyć.

1. Zarejestruj bazowy ślad wykonania (trace) za pomocą odpowiedniego skilla sterującego. Sprawdź wartość bazową i każdą kolejną liczbę za pomocą skilla **benchmark-checklist**.
2. Prześledź kod, aby oprzeć hipotezy na faktach. Nie twierdź, że osiągnięto granicę wydajności, bez wcześniejszego uruchomienia programu.
   Wypróbuj kolejno poniższe sposoby poprawy wydajności, zaczynając od najtańszego:
   1. Nie rób tego. Zatrzymaj pracę, której wyniku nic nie używa, zamiast obniżać jej koszt.
   2. Zrób to, ale nie rób tego ponownie.
   3. Rób to rzadziej lub w mniejszym zakresie.
   4. Zrób to później.
   5. Zrób to, gdy nikt nie patrzy.
   6. Zrób to współbieżnie.
   7. Zrób to taniej.

   Gdy wcześniejszy sposób pozwala osiągnąć cel, zatrzymaj się.
3. Zaplanuj poprawkę na podstawie śladu wykonania. Jeśli przekracza ona granicę funkcji, najpierw użyj `architect`. Deleguj implementację subagentowi, używając skonfigurowanego modelu do problemów z wydajnością (domyślnie `claude-opus-5-5-xhigh-fast`). Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents. Przejrzyj diff. Zarejestruj ślad wykonania po poprawce.
   Zastosuj skill zasady **sequence-verifiable-units**, weryfikując każdą próbę przed podjęciem następnej.
4. Przetwórz i porównaj artefakty (JSON do sqlite, diff). Wynik „nierozstrzygający” lub sprawdzenie w niewłaściwym interfejsie nie oznacza zaliczenia. Zgłoś taki wynik.
5. Przytocz pomiar w PR.
6. Uruchom **Opening a PR**.

Jeśli chodzi o długotrwałą poprawę określonego wskaźnika, a nie jednorazową poprawkę, użyj playbooka Hillclimb (`playbooks/hillclimb.md`).

**Odpowiedź:** wartość bazowa, wartość po poprawce, różnica, ścieżka do artefaktu.

@@pl-after
Zobacz też: [Stopniowa poprawa wyników](site:playbooks/hillclimb), [Wyjaśnij liczbę](site:principles/explain-the-number), [Dziel pracę na sprawdzalne części](site:principles/sequence-verifiable-units).

@@en-after
See also: [Hillclimb](site:playbooks/hillclimb), [Explain the Number](site:principles/explain-the-number), [Sequence work into verifiable units](site:principles/sequence-verifiable-units).

