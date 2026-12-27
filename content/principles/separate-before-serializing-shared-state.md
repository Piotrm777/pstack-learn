@@pl-guide
**Po co jest ta zasada.** Usuwa konflikty między równoległymi zadaniami przez przydzielenie każdemu z nich osobnego miejsca zapisu. Blokady są rozwiązaniem stosowanym dopiero wtedy, gdy rozdzielenie nie jest możliwe.

**Kiedy jej użyć.** Gdy kilku agentów, procesów lub wątków może jednocześnie zmieniać ten sam plik, gałąź albo dane.

**Co daje w praktyce.** Trzy subagenty zapisują wyniki audytu w trzech osobnych plikach, a główny agent łączy je podczas tworzenia raportu. Żaden z nich nie nadpisuje pracy pozostałych.

@@en-guide
**Purpose.** Removes conflicts between parallel tasks by giving each one a separate place to write. Locks are used only when separation is not possible.

**When to use it.** When several agents, processes, or threads may change the same file, branch, or data at the same time.

**What it gives you.** Three subagents write their audit results to three separate files, and the main agent combines them when creating the report. None of them overwrites the work of the others.

@@pl
### Opis

Stosuj, gdy równolegle działające podmioty mogą zapisywać do tego samego pliku, gałęzi, klucza lub obiektu stanu. Najpierw wyeliminuj współdzielenie; szereguj dostęp za pomocą struktury systemu tylko wtedy, gdy jeden współdzielony zapisujący jest rzeczywistym niezmiennikiem.

### Separate Before Serializing Shared State — rozdzielaj współdzielony stan przed szeregowaniem

Gdy równolegle działające podmioty mogą zapisywać do tego samego pliku, gałęzi, klucza lub obiektu, najpierw zapytaj, czy potrzebują jednego współdzielonego obiektu, czy publikują niezależne fakty. Domyślnie przydziel każdemu podmiotowi własny plik, klucz, gałąź lub katalog stanu i łącz dane tylko tam, gdzie stan jest odczytywany. Dwóch wykonawców zapisujących własne pole do jednego pliku `state.json` nadal oznacza współdzieloną modyfikację.

Tylko wtedy, gdy jedno współdzielone miejsce zapisu jest rzeczywistym niezmiennikiem, szereguj dostęp za pomocą struktury systemu (plik blokady, jeden zapisujący, kolejne fazy, operacja porównania z zamianą). Instrukcje nie są mechanizmem kontroli współbieżności, a stwierdzenie „potrzebujemy blokady” jest sygnałem ostrzegawczym, który najpierw trzeba sprawdzić.

@@pl-after
Zobacz też: [Zgodność wizualna](site:playbooks/visual-parity), [Myślenie o podstawach](site:principles/foundational-thinking).

@@en-after
See also: [Visual parity](site:playbooks/visual-parity), [Foundational Thinking](site:principles/foundational-thinking).

