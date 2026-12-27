@@pl-guide
**Po co jest ten skill.** Zbiera zasady pisania bezpiecznego kodu TypeScript, w którym typy uniemożliwiają zapisanie nieprawidłowych stanów.

**Kiedy go użyć.** Podczas czytania lub edytowania dowolnego pliku `.ts` lub `.tsx`, zwłaszcza przy modelowaniu danych i obsłudze danych pochodzących z zewnątrz.

**Co daje w praktyce.** Dane zewnętrzne są walidowane raz na granicy systemu, a wewnątrz kod może ufać typom. Dołączony plik z wzorcami pokazuje konkretne przykłady złego i dobrego kodu.

@@en-guide
**Purpose.** Collects rules for writing safe TypeScript in which types make it impossible to represent invalid states.

**When to use it.** When reading or editing any `.ts` or `.tsx` file, especially when modeling data and handling external data.

**What it gives you.** External data is validated once at the system boundary, and internal code can trust the types. The accompanying patterns file shows concrete examples of bad and good code.

@@pl
**Opis:** Najlepsze praktyki TypeScript. Używaj podczas czytania lub edytowania dowolnego pliku `.ts` lub `.tsx`.

Najpierw zastosuj skill zasady **type-system-discipline**.

| Reguła | Podsumowanie |
|------|---------|
| Unie rozróżnialne | Modeluj warianty za pomocą literalnego pola rozróżniającego `kind`, aby nie dało się reprezentować niemożliwych stanów. Nie używaj zbiorów pól opcjonalnych. |
| Typy oznaczone (branded types) | Oznaczaj typy prymitywne za pomocą `& { readonly __brand: "X" }`, aby nie dało się ich pomylić. Waliduj raz na granicy. Oznaczenie pochodzi z warunku zabezpieczającego typ, który weryfikuje wartość (`input is AgentId`), nigdy z `as`. |
| Modelowanie konstruktywne | Buduj strukturę tak, aby nie dało się utworzyć niedozwolonej wartości. `[T, ...T[]]` dla kolekcji niepustej, `[T, T][]` dla parzystej długości, `start` plus `duration` dla zakresu. Nie warunek zabezpieczający podczas działania programu ani oczekiwanie na typy z ograniczeniami. |
| Najprostszy typ totalny | Zachowaj `T[]`, dopóki każda operacja na nim pozostaje totalna. Wzmacniaj do `NonEmpty<T>` tylko tam, gdzie luźniejszy typ wymusza `!`, rzutowanie lub zgłoszenie wyjątku „to nigdy nie powinno się zdarzyć”. |
| `unknown` zamiast `any` | Dane zewnętrzne mają typ `unknown`. |
| Schematy przed warunkami zabezpieczającymi | Zanim ręcznie napiszesz warunek zabezpieczający typ sprawdzający właściwość po właściwości, użyj biblioteki schematów działającej podczas wykonywania programu dostępnej w repozytorium i wyprowadź typ ze schematu, na przykład przez `z.infer`. |
| Bez rzutowań `as` | Każde `as` to potencjalna awaria podczas działania programu. Rzutuj tylko po walidacji. |
| Hierarchia zawężania typów | `switch` po polu rozróżniającym > operator `in` > `typeof`/`instanceof` > zdefiniowany przez użytkownika warunek zabezpieczający typ > `as`. |
| Warunki zabezpieczające typ | Muszą weryfikować deklarowane twierdzenie. Kłamliwy warunek zabezpieczający jest gorszy niż `as`, ponieważ błąd ukrywa się za nazwą, która mówi, że jest bezpiecznie. Nazywaj je `isX` lub `hasX`. |
| Wyczerpujące sprawdzanie | Wstawiaj `const _exhaustive: never = x;` w gałęziach domyślnych, aby kompilator zgłaszał błąd po dodaniu nowego wariantu. |
| `satisfies` zamiast `as` | Waliduje wartość bez poszerzania typów literalnych. |
| Walidacja na granicach | Parsuj dane w miejscu, w którym wchodzą do systemu, do nazwanego typu domenowego. `Record<string, unknown>` (niezależnie od zapisu) kończy się na tym parsowaniu. Wewnątrz ufaj typom. Zobacz skill zasady **boundary-discipline**. |
| Typy wyprowadzone ze schematu | Sięgaj po `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof`, zanim zadeklarujesz nowy interfejs. |
| Argumenty obiektowe | Przekazuj obiekty, a nie argumenty pozycyjne, aby kolejność argumentów była samodokumentująca. Pomiń to w często wykonywanych ścieżkach (renderowanie każdej klatki, tokenizery, parsery). |
| Rzeczywiste testy | Nie zastępuj atrapami tego, co możesz uruchomić. Preferuj rzeczywiste mechanizmy testowe frameworka z kontrolami wycieków i zwalniania zasobów oraz weryfikuj UI w działającej kompilacji. Zastępuj atrapami tylko to, czego nie możesz uruchomić lokalnie. |
| Ustrukturyzowana telemetria | Preferuj ustrukturyzowane komunikaty diagnostyczne loggera z kontekstem wystarczającym do debugowania na podstawie identyfikatora. Nie umieszczaj `console.log` w dostarczanym kodzie. |

Przykłady: `references/patterns.md`.

@@pl-2
Przykłady kodu dla każdej reguły w `SKILL.md`. Leżące u ich podstaw zasady są niezależne od języka. Zobacz skille zasad **type-system-discipline** i **boundary-discipline**.

### Typy oznaczone

Oznaczaj typy prymitywne, aby nie dało się ich pomylić. Waliduj raz na granicy. Dalszy kod ufa typowi.

[[copy-code-1]]

Zachowaj postać `readonly __brand: 'X'`. Nie wymyślaj nowej konwencji.

### Unie rozróżnialne

Modeluj warianty za pomocą literalnego pola rozróżniającego. Każdy wariant ma tę samą nazwę pola, a wartość tego pola w każdym wariancie jest unikalna, więc nie da się reprezentować niemożliwych kombinacji.

[[copy-code-2]]

Wybierz jedną nazwę pola rozróżniającego (`kind`, `type`, `tag`) i trzymaj się jej.

### Modelowanie konstruktywne

Buduj typ z części, które wszystkie są dozwolone, zamiast ograniczać luźny typ kontrolami podczas działania programu.

Kolekcja niepusta za pomocą krotki o zmiennej liczbie elementów:

[[copy-code-3]]

Tam, gdzie trafia zwykłe `T[]`, zawęź typ raz za pomocą warunku zabezpieczającego. Fakt jest wtedy przenoszony w typie:

[[copy-code-4]]

Parzysta długość jako pary:

[[copy-code-5]]

Zakres czasu jako początek plus czas trwania:

[[copy-code-6]]

Zachowaj `durationMs` jako zwykłą liczbę. Oznacz go (zgodnie z sekcją o typach oznaczonych) tylko wtedy, gdy zwykła liczba mogłaby zostać przekazana tam, gdzie oczekiwany jest czas trwania, a nie odruchowo. Wybierz reprezentację, która uniemożliwia utworzenie nieprawidłowego stanu, a następnie udostępnij na niej potrzebny sposób odczytu (`pairs.flat()`, funkcja pomocnicza `rangeEnd()`).

### Najprostszy typ totalny

Nie wzmacniaj wszystkiego. Zachowaj `T[]`, gdy każda operacja na nim jest totalna:

[[copy-code-7]]

Wzmacniaj typ, gdy luźniejszy typ wymusza kłamstwo w miejscu użycia. Oznakami są `!`, `arr[0] as T` i zgłoszenie wyjątku „to nigdy nie powinno się zdarzyć”:

[[copy-code-8]]

Osłabienie wyniku do `Session | undefined` jest drugą totalną sygnaturą.

### `unknown` zamiast `any`

Dane zewnętrzne zawsze mają typ `unknown`. Zawęź typ przed użyciem.

[[copy-code-9]]

Źródła zewnętrzne obejmują dane RPC, `JSON.parse`, `postMessage`, IPC, zawartość plików, zmienne środowiskowe i wyniki z bazy danych.

### Schematy przed ręcznie pisanymi warunkami zabezpieczającymi

Zanim napiszesz warunek zabezpieczający typ sprawdzający dane zewnętrzne właściwość po właściwości, poszukaj w repozytorium biblioteki schematów działającej podczas wykonywania programu i istniejących schematów. Pozwól jednemu schematowi odpowiadać za walidację i wyprowadź z niego typ TypeScript. Nie utrzymuj schematu, zduplikowanego interfejsu i warunku zabezpieczającego, które mogą się rozjechać.

[[copy-code-10]]

Używaj `safeParse`, gdy niepowodzenie jest oczekiwaną gałęzią. Używaj równoważnej funkcji pomocniczej do wnioskowania o typach, gdy repozytorium korzysta z innej biblioteki schematów. Nie dodawaj nowej zależności do obsługi schematów dla jednego warunku zabezpieczającego. Ta reguła preferuje system schematów, któremu baza kodu już ufa.

### Bez rzutowań `as`

Każde `as` to potencjalna awaria podczas działania programu. Rzutuj tylko wtedy, gdy system typów zweryfikował twierdzenie.

[[copy-code-11]]

Gdy najpierw powstaje typ, opatrz walidator adnotacją typu, który dowodzi. Kompilator odrzuci wtedy walidator, który dowodzi mniej niż dany typ. Usuń `name` z poniższego obiektu, a przypisanie nie skompiluje się.

[[copy-code-12]]

Podczas refaktoryzacji usuwającej `as` z istniejącego kodu ustal, dlaczego TypeScript nie może wywnioskować typu:

- Brak pola rozróżniającego: dodaj je i przejdź na unię rozróżnialną.
- Zbyt szeroki typ źródłowy (np. `Record<string, unknown>`): zawęź go.
- Nietypowana granica: parsuj za pomocą schematu, który odpowiada za daną strukturę. Dodawaj schemat tylko tam, gdzie żadnego nie ma.
- Przypadek rzeczywiście niemożliwy do wyrażenia: użyj typu oznaczonego lub `satisfies`.

### Hierarchia zawężania typów

Od najlepszego do ostatecznego rozwiązania:

1. **`switch` / `if` na unii rozróżnialnej.** Kompilator zawęża typ automatycznie.
2. **Operator `in`.** `"key" in obj` zawęża typ do wariantów zawierających ten klucz.
3. **`typeof` / `instanceof`.** Dla typów prymitywnych i instancji klas.
4. **Zdefiniowany przez użytkownika warunek zabezpieczający typ.** Gdy powyższe nie wystarczają.
5. **Rzutowanie `as`.** Tylko po walidacji.

[[copy-code-13]]

### Warunki zabezpieczające typ

Warunek zabezpieczający musi rzeczywiście weryfikować twierdzenie. Kłamliwy warunek zabezpieczający jest gorszy niż `as`.

[[copy-code-14]]

Preferuj zawężanie według pola rozróżniającego, gdy jest to możliwe.

### Wyczerpujące sprawdzanie

W gałęziach domyślnych przypisz wartość rozróżnianą do zmiennej lokalnej typu `never`.

[[copy-code-15]]

W instrukcjach `switch` zwracających wartość używaj formy z `return`, a w instrukcjach `switch` wykonujących polecenia używaj formy bez zwracania wartości.

### `satisfies` zamiast `as`

`satisfies` waliduje wartość bez poszerzania typów literalnych.

[[copy-code-16]]

### Walidacja na granicach

Waliduj raz w miejscu, w którym dane wchodzą do systemu. Wewnątrz ufaj typom. Zobacz skill zasady **boundary-discipline**.

- **Formaty przesyłania danych** (proto, JSON-RPC): parsuj z `ignoreUnknownFields`, aby zmiany zapewniające zgodność w przód nie psuły starych klientów.
- **Trwale zapisany JSON:** dane z numerem wersji, a parsowanie otoczone blokiem try/catch.
- **Nie waliduj ponownie** głęboko w łańcuchach wywołań.

### Typy wyprowadzone ze schematu

Gdy plik `.proto`, specyfikacja OpenAPI, schemat GraphQL lub migracja bazy danych już definiuje strukturę, wyprowadzaj typy z typów wygenerowanych zamiast je duplikować.

[[copy-code-17]]

Sięgaj po `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, `typeof`, zanim napiszesz nowy interfejs.

### Argumenty obiektowe

[[copy-code-18]]

Pomiń to w często wykonywanych ścieżkach: renderowanie każdej klatki, tokenizery, parsery i wszystko, co działa w intensywnej pętli, w której koszt alokacji ma znaczenie.
