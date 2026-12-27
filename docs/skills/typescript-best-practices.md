---
title: "typescript-best-practices"
description: "Skill narzędziowy typescript-best-practices z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# typescript-best-practices

<span class="doc-tag">Skill narzędziowy · <code>typescript-best-practices</code></span>

<GuideBox>

**Po co jest ten skill.** Zbiera zasady pisania bezpiecznego kodu TypeScript, w którym typy uniemożliwiają zapisanie nieprawidłowych stanów.

**Kiedy go użyć.** Podczas czytania lub edytowania dowolnego pliku `.ts` lub `.tsx`, zwłaszcza przy modelowaniu danych i obsłudze danych pochodzących z zewnątrz.

**Co daje w praktyce.** Dane zewnętrzne są walidowane raz na granicy systemu, a wewnątrz kod może ufać typom. Dołączony plik z wzorcami pokazuje konkretne przykłady złego i dobrego kodu.

</GuideBox>

## Tłumaczenie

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

## Dodatkowy plik: `patterns.md` {#source-patterns}

Przykłady kodu dla każdej reguły w `SKILL.md`. Leżące u ich podstaw zasady są niezależne od języka. Zobacz skille zasad **type-system-discipline** i **boundary-discipline**.

### Typy oznaczone {#branded-types}

Oznaczaj typy prymitywne, aby nie dało się ich pomylić. Waliduj raz na granicy. Dalszy kod ufa typowi.

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* input is trusted */
}
```

Zachowaj postać `readonly __brand: 'X'`. Nie wymyślaj nowej konwencji.

### Unie rozróżnialne {#discriminated-unions}

Modeluj warianty za pomocą literalnego pola rozróżniającego. Każdy wariant ma tę samą nazwę pola, a wartość tego pola w każdym wariancie jest unikalna, więc nie da się reprezentować niemożliwych kombinacji.

```ts
// Don't. Boolean + optionals lets contradictory states exist.
type DiffState = { loading: boolean; diff?: GitDiff; error?: string };

// Do. Only valid states exist.
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

Wybierz jedną nazwę pola rozróżniającego (`kind`, `type`, `tag`) i trzymaj się jej.

### Modelowanie konstruktywne {#constructive-modeling}

Buduj typ z części, które wszystkie są dozwolone, zamiast ograniczać luźny typ kontrolami podczas działania programu.

Kolekcja niepusta za pomocą krotki o zmiennej liczbie elementów:

```ts
type NonEmpty<T> = [T, ...T[]];

// Don't: T[] plus a length check every caller must repeat
function pickWinner(entries: string[]): string {
  if (entries.length === 0) throw new Error("no entries");
  return entries[Math.floor(Math.random() * entries.length)];
}

// Do: an empty value of the type can't exist
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
```

Tam, gdzie trafia zwykłe `T[]`, zawęź typ raz za pomocą warunku zabezpieczającego. Fakt jest wtedy przenoszony w typie:

```ts
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
```

Parzysta długość jako pary:

```ts
type Pairs<T> = [T, T][];
```

Zakres czasu jako początek plus czas trwania:

```ts
// Don't: a comment holds the invariant
type TimeRange = { start: Date; end: Date }; // start <= end

// Do: a negative range can't be written; derive end when needed
type TimeRange = { start: Date; durationMs: number };
```

Zachowaj `durationMs` jako zwykłą liczbę. Oznacz go (zgodnie z sekcją o typach oznaczonych) tylko wtedy, gdy zwykła liczba mogłaby zostać przekazana tam, gdzie oczekiwany jest czas trwania, a nie odruchowo. Wybierz reprezentację, która uniemożliwia utworzenie nieprawidłowego stanu, a następnie udostępnij na niej potrzebny sposób odczytu (`pairs.flat()`, funkcja pomocnicza `rangeEnd()`).

### Najprostszy typ totalny {#simplest-total-type}

Nie wzmacniaj wszystkiego. Zachowaj `T[]`, gdy każda operacja na nim jest totalna:

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // [] is 0, fine
```

Wzmacniaj typ, gdy luźniejszy typ wymusza kłamstwo w miejscu użycia. Oznakami są `!`, `arr[0] as T` i zgłoszenie wyjątku „to nigdy nie powinno się zdarzyć”:

```ts
// Don't: partiality smuggled past the compiler
function newestSession(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// Do: strengthen the input; the assertion disappears
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

Osłabienie wyniku do `Session | undefined` jest drugą totalną sygnaturą.

### `unknown` zamiast `any` {#unknown-over-any}

Dane zewnętrzne zawsze mają typ `unknown`. Zawęź typ przed użyciem.

```ts
// Don't
function handle(input: any) {
  return input.foo.bar;
}

// Do
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // narrowed; compiler verifies access
  }
}
```

Źródła zewnętrzne obejmują dane RPC, `JSON.parse`, `postMessage`, IPC, zawartość plików, zmienne środowiskowe i wyniki z bazy danych.

### Schematy przed ręcznie pisanymi warunkami zabezpieczającymi {#schemas-before-hand-rolled-guards}

Zanim napiszesz warunek zabezpieczający typ sprawdzający dane zewnętrzne właściwość po właściwości, poszukaj w repozytorium biblioteki schematów działającej podczas wykonywania programu i istniejących schematów. Pozwól jednemu schematowi odpowiadać za walidację i wyprowadź z niego typ TypeScript. Nie utrzymuj schematu, zduplikowanego interfejsu i warunku zabezpieczającego, które mogą się rozjechać.

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

Używaj `safeParse`, gdy niepowodzenie jest oczekiwaną gałęzią. Używaj równoważnej funkcji pomocniczej do wnioskowania o typach, gdy repozytorium korzysta z innej biblioteki schematów. Nie dodawaj nowej zależności do obsługi schematów dla jednego warunku zabezpieczającego. Ta reguła preferuje system schematów, któremu baza kodu już ufa.

### Bez rzutowań `as` {#no-as-casts}

Każde `as` to potencjalna awaria podczas działania programu. Rzutuj tylko wtedy, gdy system typów zweryfikował twierdzenie.

```ts
import { z } from "zod";

// Don't
const user = data as User;

// Don't
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// Do
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;

function parseUser(data: unknown): User {
  return userSchema.parse(data);
}
```

Gdy najpierw powstaje typ, opatrz walidator adnotacją typu, który dowodzi. Kompilator odrzuci wtedy walidator, który dowodzi mniej niż dany typ. Usuń `name` z poniższego obiektu, a przypisanie nie skompiluje się.

```ts
type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

Podczas refaktoryzacji usuwającej `as` z istniejącego kodu ustal, dlaczego TypeScript nie może wywnioskować typu:

- Brak pola rozróżniającego: dodaj je i przejdź na unię rozróżnialną.
- Zbyt szeroki typ źródłowy (np. `Record<string, unknown>`): zawęź go.
- Nietypowana granica: parsuj za pomocą schematu, który odpowiada za daną strukturę. Dodawaj schemat tylko tam, gdzie żadnego nie ma.
- Przypadek rzeczywiście niemożliwy do wyrażenia: użyj typu oznaczonego lub `satisfies`.

### Hierarchia zawężania typów {#narrowing-hierarchy}

Od najlepszego do ostatecznego rozwiązania:

1. **`switch` / `if` na unii rozróżnialnej.** Kompilator zawęża typ automatycznie.
2. **Operator `in`.** `"key" in obj` zawęża typ do wariantów zawierających ten klucz.
3. **`typeof` / `instanceof`.** Dla typów prymitywnych i instancji klas.
4. **Zdefiniowany przez użytkownika warunek zabezpieczający typ.** Gdy powyższe nie wystarczają.
5. **Rzutowanie `as`.** Tylko po walidacji.

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // narrowed to circle
  return s.width * s.height; // narrowed to rect
}
```

### Warunki zabezpieczające typ {#type-guards}

Warunek zabezpieczający musi rzeczywiście weryfikować twierdzenie. Kłamliwy warunek zabezpieczający jest gorszy niż `as`.

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

Preferuj zawężanie według pola rozróżniającego, gdy jest to możliwe.

### Wyczerpujące sprawdzanie {#exhaustiveness}

W gałęziach domyślnych przypisz wartość rozróżnianą do zmiennej lokalnej typu `never`.

```ts
// Value-returning switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// Void switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

W instrukcjach `switch` zwracających wartość używaj formy z `return`, a w instrukcjach `switch` wykonujących polecenia używaj formy bez zwracania wartości.

### `satisfies` zamiast `as` {#satisfies-over-as}

`satisfies` waliduje wartość bez poszerzania typów literalnych.

```ts
// Don't. Widens, loses literal types.
const config = { theme: "dark", cols: 3 } as Config;

// Do. Validates AND preserves literal types.
const config = { theme: "dark", cols: 3 } satisfies Config;
// config.theme is "dark" (literal), not string
```

### Walidacja na granicach {#boundary-validation}

Waliduj raz w miejscu, w którym dane wchodzą do systemu. Wewnątrz ufaj typom. Zobacz skill zasady **boundary-discipline**.

- **Formaty przesyłania danych** (proto, JSON-RPC): parsuj z `ignoreUnknownFields`, aby zmiany zapewniające zgodność w przód nie psuły starych klientów.
- **Trwale zapisany JSON:** dane z numerem wersji, a parsowanie otoczone blokiem try/catch.
- **Nie waliduj ponownie** głęboko w łańcuchach wywołań.

### Typy wyprowadzone ze schematu {#schema-derived-types}

Gdy plik `.proto`, specyfikacja OpenAPI, schemat GraphQL lub migracja bazy danych już definiuje strukturę, wyprowadzaj typy z typów wygenerowanych zamiast je duplikować.

```ts
// Don't. Duplicate shape, drifts when the schema changes.
type CheckSummary = {
  totalCount: number;
  checks: { name: string; status: string }[];
};
function renderChecks(s: CheckSummary) {
  /* ... */
}

// Do. Derive from the generated schema type.
import type { ChecksMessage } from "<generated module>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

Sięgaj po `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, `typeof`, zanim napiszesz nowy interfejs.

### Argumenty obiektowe {#object-args}

```ts
// Don't. Swap two args, still compiles.
openFile(uri, {
  startLineNumber: 10,
  startColumn: 1,
  endLineNumber: 10,
  endColumn: 1,
});

// Do. Order-independent, self-documenting.
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

Pomiń to w często wykonywanych ścieżkach: renderowanie każdej klatki, tokenizery, parsery i wszystko, co działa w intensywnej pętli, w której koszt alokacji ma znaczenie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/typescript-best-practices/SKILL.md</div>

<<< @/sources/skills/typescript-best-practices/SKILL.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/typescript-best-practices/references/patterns.md</div>

<<< @/sources/skills/typescript-best-practices/references/patterns.md {md}

</details>
