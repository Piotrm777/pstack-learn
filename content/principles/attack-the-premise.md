@@pl-guide
**Po co jest ta zasada.** Przerywa serię nieskutecznych poprawek i kieruje uwagę na wspólne założenie, które może być błędne.

**Kiedy jej użyć.** Gdy co najmniej dwie próby naprawy oparte na tym samym przypuszczeniu zakończyły się niepowodzeniem w tej samej kontroli.

**Co daje w praktyce.** Załóżmy, że dwie poprawki zwiększające czas oczekiwania na odpowiedź serwera nie usunęły błędu. Obie zakładały, że serwer odpowiada zbyt wolno. Agent sprawdza to założenie bezpośrednio, na przykład mierząc, czy żądanie w ogóle dociera do serwera.

@@en-guide
**Purpose.** Stops a series of ineffective fixes and draws attention to a shared premise that may be wrong.

**When to use it.** When at least two attempted fixes based on the same assumption have failed the same check.

**What it gives you.** Suppose two fixes that increase the timeout for a server response did not remove the error. Both assumed the server was too slow. The agent tests this premise directly, for example by checking whether the request reaches the server at all.

@@pl
### Opis

Stosuj, gdy dwie lub więcej poprawek opartych na tym samym założeniu nie przeszło tej samej kontroli. Zapisz to założenie i przetestuj je bezpośrednio, zanim napiszesz kolejną poprawkę, która się na nim opiera.

### Attack the Premise — sprawdź założenie

Gdy dwie lub więcej poprawek opartych na tym samym założeniu nie przeszło tej samej kontroli, podejrzewaj założenie, a nie poprawki.

- Zapisz założenie: jedno zdanie, które przyjmowała każda nieudana poprawka.
- Przetestuj je przed następną poprawką. Znajdź obserwację, która dałaby inny wynik, gdyby założenie było fałszywe, i przeprowadź ją. Patrz na to, jak rozkładają się niepowodzenia, a nie tylko na ich skalę.
- Jeśli dowody przeczą założeniu, poszukaj tego, co łączy niepowodzenia, a czego założenie nie przewidywało. Jeśli jedna część zawsze przegrywa, zmień to, co ją do tego doprowadza, zamiast dodawać mechanizm sprzątający po niej skutki.

Nie rozpoczynaj następnej poprawki, zanim założenie nie zostanie zapisane i przetestowane.

@@pl-after
Zobacz też: [Usuwaj przyczyny problemów](site:principles/fix-root-causes), [Naprawa błędu](site:playbooks/bug-fix).

@@en-after
See also: [Fix Root Causes](site:principles/fix-root-causes), [Bug fix](site:playbooks/bug-fix).

