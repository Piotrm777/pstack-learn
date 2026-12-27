@@pl-guide
**Po co jest ten playbook.** Wyjaśnia problem na podstawie już zapisanego pliku diagnostycznego. Agent czyta ten plik i nie uruchamia programu ponownie.

**Kiedy go użyć.** Gdy masz profil procesora, zrzut sterty lub zapis zawieszenia procesu, na przykład z komputera klienta albo z wcześniejszego uruchomienia.

**Co daje w praktyce.** Agent zamienia zapis na dane, do których może kierować zapytania, i wskazuje miejsce w kodzie. Jeśli nie ma drugiego zapisu do porównania, wyraźnie oznacza wniosek jako najsilniejszą hipotezę.

@@en-guide
**Purpose.** Explains a problem from an existing diagnostic file. The agent reads that file and does not rerun the program.

**When to use it.** When you have a CPU profile, a heap snapshot, or a record of a hung process, for example from a customer's computer or an earlier run.

**What it gives you.** The agent converts the capture into queryable data and identifies the location in the code. If there is no second capture for comparison, it clearly marks its conclusion as the strongest hypothesis.

@@pl
### Trace forensics

**Ty odpowiadasz za diagnozę na podstawie artefaktu.**

Ten playbook różni się od **Runtime forensics**, który dodaje instrumentację do działającego procesu. Tutaj zapis już istnieje. Artefakt jest niezmiennym zbiorem danych: czytaj go, nie uruchamiaj ponownie. Używaj ogólnych narzędzi: DevTools lub parsera śladów dla cpuprofile i `.json.gz`, edytora tekstu dla spindump, swoich narzędzi do analizy sterty dla heapsnapshot.

1. Rozpoznaj format i wczytaj plik odpowiednim narzędziem. Duże artefakty analizuj za pomocą subagenta (skill **principle-guard-the-context-window**), a w głównym wątku zachowaj skrócony wynik. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
2. Przekształć surowy artefakt w postać umożliwiającą zadawanie zapytań. Zapisz ślad lub zrzut sterty do sqlite, po jednym wierszu na próbkę, ramkę lub węzeł. Doprowadź dane do postaci umożliwiającej zadawanie zapytań, zanim zaczniesz je czytać.
3. Zawęź poszukiwania do przyczyny. Wyszukaj zapytaniem ramki, które zajmują najwięcej czasu, i przejdź po drzewie wywołań do najczęściej wykonywanej ścieżki (hot path). W przypadku wycieku prześledź łańcuch odwołań od obiektu objętego wyciekiem do korzenia odśmiecania pamięci (GC root). W przypadku spindump znajdź wątek zablokowany lub utknięty podczas używania CPU oraz przyczynę jego oczekiwania.
4. Przypisz ustalenia do kodu źródłowego. Powiąż ramkę zużywającą najwięcej czasu z plikiem, symbolem i linią za pomocą symboli zawartych w samym artefakcie. Ramka bez powiązania z kodem źródłowym nie jest jeszcze diagnozą. Rozwiąż symbole albo napisz wprost, że artefakt ich nie zawiera.
5. Jeśli masz sparowany zapis, porównaj artefakty sprzed zmiany i po niej, aby potwierdzić ustalenie. W przeciwnym razie oznacz ustalenie jako najsilniejszą hipotezę popartą przez artefakt, a nie jako potwierdzoną przyczynę.
6. Przekaż diagnozę z odwołaniami do źródeł, bez poprawki, chyba że o nią poproszono. Gdy przyczyna jest znana, skieruj pracę do playbooka Bug fix lub Perf issue. Punkt kontrolny przepustowości (throughput checkpoint) pozostaje jedną linią: `throughput checkpoint: n/a, read-only forensics`.

**Odpowiedź:** artefakt i jego format, skrócony wynik analizy, miejsce w kodzie źródłowym, ścieżki do artefaktów oraz informacja, czy sparowany zapis potwierdził ustalenie.

@@pl-after
Zobacz też: [Analiza działającego programu](site:playbooks/runtime-forensics), [Chroń okno kontekstu](site:principles/guard-the-context-window).

@@en-after
See also: [Runtime forensics](site:playbooks/runtime-forensics), [Guard the Context Window](site:principles/guard-the-context-window).

