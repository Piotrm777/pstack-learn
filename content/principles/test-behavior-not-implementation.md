@@pl-guide
**Po co jest ta zasada.** Pomaga pisać testy, które wykrywają rzeczywiste błędy i nie psują się przy zwykłym porządkowaniu kodu.

**Kiedy jej użyć.** Za każdym razem, gdy powstaje nowy test albo trzeba zdecydować, czy zmienić lub zachować istniejący.

**Co daje w praktyce.** Test obliczania rabatu sprawdza końcową kwotę dla konkretnego koszyka. Nie sprawdza, ile razy funkcja wywołała prywatną metodę pomocniczą.

@@en-guide
**Purpose.** Helps write tests that detect real bugs and do not break during ordinary code cleanup.

**When to use it.** Whenever a new test is written or a decision is needed about changing or keeping an existing one.

**What it gives you.** A discount calculation test checks the final amount for a specific cart. It does not check how many times the function called a private helper method.

@@pl
### Opis

Stosuj podczas pisania, zmieniania lub zachowywania testu. Sprawdzaj to, co mogą zaobserwować użytkownicy kodu, aby test kończył się niepowodzeniem, gdy to zachowanie przestaje działać, i nadal przechodził, gdy zmienia się tylko wnętrze kodu.

### Test Behavior, Not Implementation — testuj zachowanie, nie implementację

Test jest twierdzeniem o tym, co użytkownicy kodu mogą zaobserwować przez jego interfejs: zwracane wartości, błędy, stan, który mogą odczytać, oraz skutki w systemach zewnętrznych. Prywatne funkcje pomocnicze, wewnętrzna kolejność wywołań i dane pośrednie są implementacją.

Oceń każdy test względem dwóch wyobrażonych zmian:

- **Zepsuj zachowanie** (błędna wartość, pominięty lub podwojony skutek). Jeśli test nadal przechodzi, niczego nie dowodzi. Typowe przyczyny to zbyt mało precyzyjna asercja, wartość oczekiwana obliczana przez testowany kod oraz asercja dotycząca danych, które sam test utworzył.
- **Zmień wnętrze kodu**, zachowując każdy obserwowalny wynik. Jeśli test zakończy się niepowodzeniem, jest przywiązany do implementacji.

Zachowaj test, który wykrywa pierwszą zmianę i przechodzi po drugiej. Pozostałe przepisz lub usuń. Uruchamiaj kod przez jego publiczny interfejs z konkretnymi danymi wejściowymi, a wartość oczekiwaną wyprowadź z wymagania. To, co otrzymuje usługa zewnętrzna, jest zachowaniem. Wywołanie wewnętrznej funkcji pomocniczej nim nie jest. Do testu „to nigdy się nie zdarza” dodaj przypadek, w którym to się zdarza. Sprawdzaj typ błędu, na podstawie którego kod wywołujący wybiera dalsze działanie, a nie komunikat.

@@pl-after
Zobacz też: [Udowodnij, że działa](site:principles/prove-it-works), [Refaktoryzacja](site:playbooks/refactoring).

@@en-after
See also: [Prove It Works](site:principles/prove-it-works), [Refactoring](site:playbooks/refactoring).

