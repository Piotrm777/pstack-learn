@@pl-guide
**Po co jest ta zasada.** Ocenia kod z perspektywy osoby, która czyta go po raz pierwszy. Im mniej pośrednich warstw i ukrytego stanu, tym łatwiej zrozumieć działanie programu.

**Kiedy jej użyć.** Podczas przeglądu kodu oraz podczas pisania lub porządkowania kodu, w którym trudno prześledzić przepływ danych.

**Co daje w praktyce.** Jeśli liczba produktów w koszyku jest przechowywana osobno i aktualizowana w kilku miejscach, agent może zamiast tego wyliczać ją z listy produktów. Czytelnik nie musi wtedy sprawdzać, czy obie wartości są zgodne.

@@en-guide
**Purpose.** Evaluates code from the perspective of someone reading it for the first time. Fewer intermediate layers and less hidden state make a program easier to understand.

**When to use it.** When reviewing code, and when writing or cleaning up code in which data flow is hard to trace.

**What it gives you.** If the number of items in a cart is stored separately and updated in several places, the agent can instead calculate it from the list of items. The reader then does not need to check whether the two values agree.

@@pl
### Opis

Stosuj podczas przeglądania lub kształtowania kodu, którego działanie trudno prześledzić. Policz warstwy między pytaniem a odpowiedzią oraz ukryty stan, który czytelnik musi pamiętać; usuń opakowania mające tylko jedno wywołanie i ogranicz zakres danych modyfikowalnych.

### Minimize Reader Load — zmniejsz wysiłek czytelnika

Wysiłek czytelnika to praca, którą czytelnik musi wykonać, aby zrozumieć kod. Ma dwa niezależne wymiary: warstwy, które trzeba prześledzić między pytaniem a odpowiedzią, oraz ukryty lub modyfikowalny stan, który trzeba utrzymać w pamięci. Pilnuj obu wymiarów.

- Usuwaj warstwy, które tylko przekazują wywołania dalej: opakowania mające jedno wywołanie, adaptery bez drugiej implementacji, metody przekazujące wywołanie. Wstaw ich treść bezpośrednio w miejsce wywołania.
- Ograniczaj zakres stanu: preferuj zwracanie wartości zamiast modyfikowania danych, zmienne lokalne zamiast pól, pola zamiast stanu modułu, a stan modułu zamiast zmiennych globalnych. Wyliczaj wartości zamiast je synchronizować.
- Nazwij niezmiennik raz, na granicy, a nie u każdego odbiorcy.

Test: czy nowy czytelnik potrafi w mniej niż 30 sekund odpowiedzieć na pytania „skąd pochodzi X?” i „co może zmienić X?”. Jeśli nie, ogranicz liczbę warstw lub zakres stanu.

@@pl-after
Zobacz też: [Protokół lenistwa](site:principles/laziness-protocol), [Modeluj domenę](site:principles/model-the-domain).

@@en-after
See also: [Laziness Protocol](site:principles/laziness-protocol), [Model the Domain](site:principles/model-the-domain).

