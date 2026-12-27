@@pl-guide
**Po co jest ta zasada.** Sprawia, że ponowne uruchomienie operacji jest bezpieczne. Operacja idempotentna po jednym i po wielu wykonaniach daje ten sam końcowy stan.

**Kiedy jej użyć.** Przy projektowaniu poleceń, importów, migracji i pętli, które mogą zostać przerwane awarią lub uruchomione ponownie.

**Co daje w praktyce.** Import faktur przed zapisem sprawdza, które faktury już istnieją, i dodaje tylko brakujące. Jeśli import przerwie się w połowie, następne uruchomienie nie utworzy duplikatów.

@@en-guide
**Purpose.** Makes rerunning an operation safe. An idempotent operation produces the same final state whether it runs once or many times.

**When to use it.** When designing commands, imports, migrations, and loops that may be interrupted by a crash or run again.

**What it gives you.** Before saving, an invoice import checks which invoices already exist and adds only the missing ones. If the import stops halfway, the next run does not create duplicates.

@@pl
### Opis

Stosuj podczas projektowania poleceń, kroków cyklu życia lub pętli przetwarzania działających w warunkach awarii, restartów i ponowień. Doprowadzaj do tego samego stanu końcowego niezależnie od częściowo wykonanych wcześniejszych uruchomień.

### Make Operations Idempotent — twórz operacje idempotentne

Projektuj każdą operację zmieniającą stan tak, aby doprowadzała do prawidłowego stanu niezależnie od tego, ile razy zostanie uruchomiona i w którym miejscu zatrzymało się poprzednie uruchomienie.

Wyprowadzaj każdy krok z istniejącego stanu, a nie z tego, co poprzednie uruchomienie zamierzało zrobić. Odczytaj bieżący stan, porównaj go z celem i wprowadź tylko różnicę.

Wszystko, co pozostawia uruchomienie (blokada, plik tymczasowy, częściowo zapisany rekord, przejęte zadanie), musi być rozpoznawalne przez następne uruchomienie jako nieaktualne, na podstawie dowodów zachowujących ważność niezależnie od miejsca, w którym mogło zatrzymać się poprzednie uruchomienie. Zapisuj do ścieżki tymczasowej i zmieniaj nazwę pliku, przenosząc go na docelowe miejsce.

Test: co się stanie, jeśli to uruchomi się dwa razy? A co, jeśli poprzednie uruchomienie uległo awarii w każdym możliwym punkcie? Jeśli odpowiedź zależy od tego, co pozostało, dodaj krok uzgadniania stanu.

@@pl-after
Zobacz też: [Zbuduj narzędzie](site:principles/build-the-lever), [Rozdzielaj współdzielony stan przed szeregowaniem](site:principles/separate-before-serializing-shared-state).

@@en-after
See also: [Build the Lever](site:principles/build-the-lever), [Separate Before Serializing Shared State](site:principles/separate-before-serializing-shared-state).

