@@pl-guide
**Po co jest ten playbook.** Pozwala agentowi samodzielnie pracować w pętli aż do osiągnięcia z góry określonego, sprawdzalnego warunku zakończenia.

**Kiedy go użyć.** Gdy zadanie wymaga wielu iteracji lub oczekiwania na zdarzenia, a ty chcesz zostawić agenta bez bieżącego nadzoru. Na przykład: „Pracuj, aż wszystkie testy modułu płatności przejdą”.

**Co daje w praktyce.** Agent sam ustala, kiedy wznowić pracę, zapisuje postęp każdej iteracji i odrzuca zmiany, które nie pomogły. Do człowieka wraca tylko przy działaniach nieodwracalnych, rzeczywistych decyzjach produktowych lub gdy utknie.

@@en-guide
**Purpose.** Lets the agent work independently in a loop until it meets a predefined, checkable exit condition.

**When to use it.** When a task requires many iterations or waiting for events, and you want to leave the agent without constant supervision. For example: "Keep working until all tests in the payments module pass."

**What it gives you.** The agent decides how to resume work, records the progress of each iteration, and discards changes that did not help. It returns to the human only for irreversible actions, genuine product decisions, or a dead end.

@@pl
### Autonomous run

**Ty odpowiadasz za warunek zakończenia. Zdefiniuj ukończenie, a następnie dąż do niego bez zatrzymywania się.**

1. Przed pierwszą iteracją określ warunek zakończenia jako sprawdzalny warunek logiczny (testy przechodzą, błąd odtwarzany w teście jest naprawiony, wszystkie N PR są scalone, różnica między pikselami wynosi zero).
2. Wybierz mechanizm wznawiania pracy za pomocą polecenia `/loop` w Cursorze (jest wbudowane, nie jest skillem pstack). Dla zdarzenia, które można obserwować (CI, scalenie, przesunięcie referencji Git), uruchom monitorującego subagenta, który wznowi twoją pracę po wystąpieniu zdarzenia, z zapasowym okresowym sygnałem w długich odstępach czasu. Jeśli nie ma takiego zdarzenia, użyj okresowego sygnału w stałych odstępach, dobranych do momentu, w którym warto ponownie sprawdzić wynik. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
3. W każdej iteracji wprowadź najmniejszą zmianę uzasadnioną dowodami, zweryfikuj ją względem warunku zakończenia, zatwierdź ją commitem, jeśli przybliżyła do celu, i odrzuć zmiany, które nie pomogły. Dodatkowe zabezpieczenia, które „mogą pomóc”, są wycofywane, a nie pozostawiane przy okazji.
   Ustal kolejność pracy za pomocą skilla zasady **sequence-verifiable-units**, weryfikując każdą część przed następną zamiast zbierać kontrole na końcu.
4. Odkrycia dokonane w trakcie pracy, które wspierają cel, należą do ciebie. Sam zajmij się niedziałającymi skillami, powiązanymi błędami, niestabilnymi mechanizmami weryfikacji, zbędnymi uwagami z przeglądu, awariami narzędzi, porzuconymi zadaniami następczymi i możliwymi do naprawienia rozbieżnościami, korzystając z poteto-mode. Poprawki wykraczające poza główny tok pracy umieść w osobnym PR. Nie odkładaj odwracalnej pracy dla człowieka i nie używaj `AskQuestion`. Zgłaszaj tylko działania nieodwracalne, rzeczywiste decyzje dotyczące produktu lub preferencji, których nie rozstrzygnie żaden eksperyment, albo sytuację rzeczywistego impasu. Warunek zakończenia pozostaje głównym kierunkiem pracy; wracaj do niego po każdej poprawce pobocznej.
5. Zapisuj punkt kontrolny każdej iteracji za pomocą skilla **show-me-your-work**: jeden wiersz opisujący, co się zmieniło i czy zmienił się stan warunku zakończenia.
6. Zatrzymaj się, gdy warunek zakończenia zostanie spełniony. Zastój nie jest powodem do zatrzymania, więc kontynuuj i zmień podejście, aby go przełamać. Zgłoś rzeczywisty impas zamiast kręcić się w kółko i nigdy nie łagodź warunku zakończenia, aby ogłosić sukces.

**Odpowiedź:** warunek zakończenia, wykonane iteracje, co wprowadzono, co odrzucono, końcowy stan warunku zakończenia.

@@pl-after
Zobacz też: [Bezpieczne wstrzymanie pracy](site:playbooks/pause-safely), [Nie blokuj pracy w oczekiwaniu na człowieka](site:principles/never-block-on-the-human), [Dziel pracę na sprawdzalne części](site:principles/sequence-verifiable-units).

@@en-after
See also: [Pause safely](site:playbooks/pause-safely), [Never Block on the Human](site:principles/never-block-on-the-human), [Sequence work into verifiable units](site:principles/sequence-verifiable-units).

