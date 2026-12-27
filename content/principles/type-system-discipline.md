@@pl-guide
**Po co jest ta zasada.** Wykorzystuje kompilator do wykrywania błędów jeszcze przed uruchomieniem programu. Typy opisują znaczenie danych, a nie tylko ich podstawowy format.

**Kiedy jej użyć.** Podczas projektowania typów, przeglądu argumentów funkcji i pisania kodu w języku ze statycznym typowaniem.

**Co daje w praktyce.** Identyfikator klienta i identyfikator faktury mogą być zwykłymi ciągami znaków. Nadanie im osobnych typów sprawia, że kompilator nie pozwoli przekazać jednego w miejsce drugiego.

@@en-guide
**Purpose.** Uses the compiler to detect errors before the program runs. Types describe the meaning of data, not just its basic format.

**When to use it.** When designing types, reviewing function arguments, and writing code in a statically typed language.

**What it gives you.** A customer ID and an invoice ID can both be ordinary strings. Giving them separate types prevents the compiler from allowing one to be passed in place of the other.

@@pl
### Opis

Stosuj podczas projektowania typów, przeglądania sygnatury funkcji lub pisania kodu w dowolnym języku ze statycznym typowaniem. Spraw, by niedozwolonych stanów nie dało się wyrazić, wyróżniaj typy proste za pomocą znaczników, parsuj dane zewnętrzne na granicach, obsługuj wszystkie warianty i wyprowadzaj typy z miarodajnych schematów.

### Type System Discipline — dyscyplina systemu typów

Spraw, aby kompilator odrzucał niemożliwe stany, niedopasowane typy proste i nieobsłużone warianty.

- **Wyróżniaj znacznikami typy proste o określonym znaczeniu.** Jeśli dwa argumenty mają ten sam typ prosty, ale oznaczają co innego, nadaj każdemu własny typ. Przeprowadź walidację raz, przy tworzeniu.
- **Dane zewnętrzne nie mają typu, dopóki nie zostaną sparsowane.** JSON, dane przesyłane przez RPC, argumenty CLI, konfiguracja, zmienne środowiskowe i wiersze bazy danych przechodzą na granicy przez funkcję parsującą, która zwraca model z typami.
- **Wyprowadzaj typy z miarodajnych schematów.** Gdy plik schematu definiuje strukturę danych, wyprowadź z niego typ zamiast ręcznie tworzyć równoległy.

Składnię TypeScript znajdziesz w skillu **typescript-best-practices**.

@@pl-after
Zobacz też: [Dyscyplina na granicach](site:principles/boundary-discipline), [Modeluj domenę](site:principles/model-the-domain).

@@en-after
See also: [Boundary Discipline](site:principles/boundary-discipline), [Model the Domain](site:principles/model-the-domain).

