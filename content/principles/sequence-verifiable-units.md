@@pl-guide
**Po co jest ta zasada.** Dzieli większą pracę na małe kroki, po których można jednoznacznie stwierdzić, czy wszystko działa. Kolejność commitów pomaga też recenzentowi zrozumieć zmianę.

**Kiedy jej użyć.** Przy migracjach, seriach podobnych zmian oraz planowaniu podziału na commity i PR.

**Co daje w praktyce.** Przy naprawie błędu pierwszy commit zawiera test, który kończy się niepowodzeniem, a drugi poprawkę, po której test przechodzi. Jeśli któryś krok się nie powiedzie, wiadomo dokładnie, która zmiana spowodowała problem.

@@en-guide
**Purpose.** Divides larger work into small steps after which it is clear whether everything works. The order of commits also helps a reviewer understand the change.

**When to use it.** During migrations, series of similar changes, and when planning how to split work into commits and PRs.

**What it gives you.** In a bug fix, the first commit contains a failing test, and the second contains the fix that makes the test pass. If a step fails, it is clear exactly which change caused the problem.

@@pl
### Opis

Stosuj do pracy wieloetapowej (masowe zmiany, migracje, serie podobnych edycji) oraz do sposobu układania commitów i PR w stosy. Podziel pracę na małe części, z których każda kończy się stanem możliwym do zweryfikowania, sprawdzaj każdą przed następną i ustal kolejność dostarczania tak, aby sama sekwencja potwierdzała poprawność przed recenzentem.

### Sequence work into verifiable units — dziel pracę na sprawdzalne części

Uporządkuj pracę w małe części, z których każda kończy się stanem, który możesz sprawdzić, i nie przechodź dalej, dopóki bieżąca część nie przejdzie kontroli.

Przy masowej zmianie, migracji lub serii podobnych edycji każda część ma określone ramy: znany dobry stan, jedna zmiana, uruchomienie kontroli, przejście dalej. Uruchamiaj kontrolę dla każdej części nawet wtedy, gdy edycje wykonuje narzędzie.

Dostarczaj w kolejności, która udowadnia poprawność pracy: najpierw test zakończony niepowodzeniem, potem poprawka. Usunięcie zbędnych elementów przed zmianą struktury. Pomiar bazowy przed wprowadzeniem zmiany. Każdy commit jest scalany samodzielnie.

@@pl-after
Zobacz też: [Naprawa błędu](site:playbooks/bug-fix), [Plan wieloetapowy](site:playbooks/multi-phase-plan).

@@en-after
See also: [Bug fix](site:playbooks/bug-fix), [Multi-phase plan](site:playbooks/multi-phase-plan).

