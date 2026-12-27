@@pl-guide
**Po co jest ta zasada.** Porządkuje wiedzę o dziedzinie w jednej strukturze danych. Dzięki temu kod ma mniej warunków i trudniej w nim zapisać sprzeczny stan.

**Kiedy jej użyć.** Gdy kod obsługuje zmieniający się stan, zawiera wiele rozgałęzień lub w różnych plikach zakłada tę samą strukturę danych.

**Co daje w praktyce.** Zamówienie opisane osobnymi flagami „wysłane”, „anulowane” i „opłacone” może trafić w sprzeczny stan. Jeden typ określający dozwolone stany zamówienia eliminuje takie połączenia.

@@en-guide
**Purpose.** Organizes knowledge about the domain into one data structure. This gives the code fewer conditions and makes it harder to store a contradictory state.

**When to use it.** When code handles changing state, contains many branches, or assumes the same data structure across different files.

**What it gives you.** An order described by separate flags for "shipped", "cancelled", and "paid" can end up in a contradictory state. A single type defining the allowed order states eliminates such combinations.

@@pl
### Opis

Stosuj podczas pisania logiki ze stanem lub gdy kod ma wiele rozgałęzień albo powtarza w różnych plikach założenia dotyczące struktury danych.

### Model the Domain — modeluj domenę

Zapisz domenę w strukturze danych zamiast rozpraszać ją po instrukcjach warunkowych. Właściwa struktura sprawia, że niedozwolonych stanów nie da się wyrazić, i usuwa rozgałęzienia.

Sięgaj po automat stanów zamiast rozproszonych wartości logicznych lub sprawdzania etapów, po model z typami zamiast luźnych parametrów, po mapę, rejestr lub unię rozróżnialną zamiast rozgałęzień rozproszonych po plikach, po reduktor zamiast doraźnych modyfikacji oraz po indeks, kolejkę lub znormalizowaną kolekcję, gdy wymaga tego sposób dostępu do danych.

Nie rób tego na siłę. Zachowaj prosty kod, gdy jego struktura jest jasna, lokalna i prawdopodobnie nie będzie się rozrastać, i nie ufaj abstrakcji, która dodaje pośrednie warstwy, nie usuwając rozgałęzień ani niedozwolonych stanów.

Oznaką pominięcia tej zasady jest funkcja, która dodaje kolejną gałąź do łańcucha if/else, albo druga wartość logiczna, która musi pozostawać zgodna z pierwszą.

@@pl-after
Zobacz też: [Dyscyplina systemu typów](site:principles/type-system-discipline), [Myślenie o podstawach](site:principles/foundational-thinking).

@@en-after
See also: [Type System Discipline](site:principles/type-system-discipline), [Foundational Thinking](site:principles/foundational-thinking).

