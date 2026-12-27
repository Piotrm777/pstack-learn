@@pl-guide
**Po co jest ta zasada.** Rozstrzyga kompromisy na korzyść osoby korzystającej z produktu. Użytkownikiem może być także programista używający biblioteki lub utrzymujący kod.

**Kiedy jej użyć.** Gdy trzeba wybrać zakres funkcji, sposób obsługi interfejsu albo zdecydować, ile szczegółów dopracować przed dostarczeniem zmian.

**Co daje w praktyce.** Zamiast dodawać dziesięć opcji filtrowania, agent może dopracować trzy najczęściej używane, wraz z czytelnym komunikatem, gdy filtr nie zwraca wyników.

@@en-guide
**Purpose.** Resolves tradeoffs in favor of the person using the product. That user may also be a developer who uses a library or maintains the code.

**When to use it.** When choosing the scope of a feature or how an interface should work, or deciding how many details to polish before shipping.

**What it gives you.** Instead of adding ten filtering options, the agent can polish the three most frequently used ones, including a clear message when a filter returns no results.

@@pl
### Opis

Stosuj, gdy pojawiają się kompromisy dotyczące produktu, UX lub zakresu funkcji. Wybieraj to, co zachwyci użytkownika, zamiast wygody implementacji; dostarczaj mniej dopracowanych funkcji zamiast większej liczby niedopracowanych.

### Experience First — najpierw doświadczenie użytkownika

Gdy wygoda implementacji jest sprzeczna z zachwytem użytkownika, wybierz zachwyt.

- Każda funkcja, każdy element sterujący i każda opcja muszą być uzasadnione
- Dostarczaj mniej, dostarczaj lepiej (dopracowane rozwiązanie z trzema funkcjami jest lepsze niż niedopracowane z dziesięcioma)
- Prototypuj przed podjęciem decyzji (decyzje projektowe są tańsze w jednorazowym HTML niż w kodzie produkcyjnym)
- Dopracuj szczegóły (przejścia, wyrównanie, odstępy, informacje zwrotne, stany błędów)
- Usprawniaj główny cykl korzystania z produktu (każda funkcja powinna służyć głównemu procesowi pracy albo nie przeszkadzać)

Użytkownikiem jest każdy, kto korzysta z efektów pracy. W przypadku UI jest to użytkownik końcowy. W przypadku biblioteki lub wewnętrznego API jest to współpracownik, który je importuje. Programista, który będzie później utrzymywał kod, również jest użytkownikiem. Tak samo uwzględniaj ich doświadczenia i wyjaśniaj skutki z ich perspektywy.

Podstawy powinny służyć doświadczeniu użytkownika. Myślenie o podstawach określa *kolejność* pracy. Ta zasada określa *cel*.

@@pl-after
Zobacz też: [Prototyp](site:playbooks/prototype), [Myślenie o podstawach](site:principles/foundational-thinking).

@@en-after
See also: [Prototype](site:playbooks/prototype), [Foundational Thinking](site:principles/foundational-thinking).

