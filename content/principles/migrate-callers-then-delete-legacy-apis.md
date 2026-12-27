@@pl-guide
**Po co jest ta zasada.** Zapobiega długotrwałemu utrzymywaniu dwóch wersji tego samego wewnętrznego API. Po przejściu na nowe API stare zostaje usunięte.

**Kiedy jej użyć.** Gdy zmieniasz wewnętrzny interfejs, z którego nie korzystają zewnętrzni użytkownicy wymagający zgodności wstecznej.

**Co daje w praktyce.** Agent wprowadza nową funkcję pobierania klienta, zmienia wszystkie jej wywołania i testy, a w tej samej serii zmian usuwa starą funkcję.

@@en-guide
**Purpose.** Prevents two versions of the same internal API from being maintained for a long time. Once callers move to the new API, the old one is deleted.

**When to use it.** When changing an internal interface that has no external users requiring backward compatibility.

**What it gives you.** The agent introduces a new function for fetching a customer, updates all calls and tests, and deletes the old function in the same wave of changes.

@@pl
### Opis

Stosuj podczas wprowadzania nowego wewnętrznego API, gdy nadal istnieją wywołania starego. Przenieś wywołania i usuń stare API w tej samej serii zmian zamiast zachowywać warstwy zgodności.

### Migrate Callers Then Delete Legacy APIs — przenieś wywołania i usuń stare API

- Zaktualizuj testy, aby sprawdzały nowy kontrakt, i usuń testy, które chronią tylko szczegóły implementacji sprzed refaktoryzacji

**Kiedy to stosować:**
- Żaden użytkownik zewnętrzny nie zależy od zgodności wstecznej
- Projekt może przyjąć skoordynowane zmiany niekompatybilne wstecz
- Nowe API jest częścią upraszczania lub refaktoryzacji

@@pl-after
Zobacz też: [Refaktoryzacja](site:playbooks/refactoring), [Działaj z myślą o wyniku](site:principles/outcome-oriented-execution).

@@en-after
See also: [Refactoring](site:playbooks/refactoring), [Outcome-Oriented Execution](site:principles/outcome-oriented-execution).

