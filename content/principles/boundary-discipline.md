@@pl-guide
**Po co jest ta zasada.** Oddziela sprawdzanie danych przychodzących z zewnątrz od właściwej logiki programu. Dane są sprawdzane raz, przy wejściu do systemu.

**Kiedy jej użyć.** Gdy program odczytuje konfigurację, argumenty poleceń, odpowiedzi API lub inne dane z sieci albo gdy łączy się z frameworkiem.

**Co daje w praktyce.** Formularz zamówienia sprawdza kwotę i walutę przy zapisie. Funkcja obliczająca podatek otrzymuje już sprawdzone dane i nie zależy od tego, czy pochodzą one z formularza, czy z API.

@@en-guide
**Purpose.** Separates checking incoming external data from the program's actual logic. Data is checked once, when it enters the system.

**When to use it.** When a program reads configuration, command arguments, API responses, or other network data, or when it connects to a framework.

**What it gives you.** An order form checks the amount and currency on submission. The function that calculates tax receives already checked data and does not depend on whether it came from a form or an API.

@@pl
### Opis

Stosuj podczas podłączania walidacji, obsługi błędów lub adapterów frameworków. Skup warunki zabezpieczające na granicach systemu (CLI, konfiguracja, sieć, zewnętrzne API); ufaj wewnętrznym typom i utrzymuj logikę biznesową w czystych funkcjach.

### Boundary Discipline — dyscyplina na granicach

Przeprowadzaj walidację, zawężaj typy i obsługuj błędy tam, gdzie dane przekraczają granicę systemu (argumenty CLI, pliki konfiguracyjne, zewnętrzne API, sieć). Wewnątrz ufaj typom: bez ponownej walidacji i bez nadmiarowych sprawdzeń wartości null. Parsuj surowe dane na typy domenowe na granicy i nie dopuszczaj typów transportowych ani typów frameworka do publicznego interfejsu. Logika biznesowa znajduje się w czystych funkcjach bez zależności od frameworka. Powłoka, która je wywołuje, jest cienka.

Dwa testy. Czy te dane właśnie przekraczają granicę? Jeśli nie, walidacja jest nadmiarowa. Czy może to być czysta funkcja, którą powłoka tylko wywołuje? Jeśli tak, wydziel ją.

@@pl-after
Zobacz też: [Dyscyplina systemu typów](site:principles/type-system-discipline), [Zmniejsz wysiłek czytelnika](site:principles/minimize-reader-load).

@@en-after
See also: [Type System Discipline](site:principles/type-system-discipline), [Minimize Reader Load](site:principles/minimize-reader-load).

