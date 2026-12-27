@@pl-guide
**Po co jest ta zasada.** Chroni ograniczoną pojemność okna kontekstu agenta, czyli ilość informacji, które agent może uwzględniać w jednej rozmowie.

**Kiedy jej użyć.** Gdy agent przetwarza długie pliki, obszerne logi lub transkrypcje, wielokrotnie czyta te same dane albo planuje pracę równoległą.

**Co daje w praktyce.** Główny agent przekazuje subagentowi analizę dużego zrzutu pamięci. Otrzymuje od niego krótkie ustalenia i nie wczytuje całego zrzutu do własnej rozmowy.

@@en-guide
**Purpose.** Protects the limited capacity of an agent's context window, the amount of information an agent can take into account in one conversation.

**When to use it.** When an agent processes long files, large logs, or transcripts, repeatedly reads the same data, or plans parallel work.

**What it gives you.** The main agent gives a subagent a large memory dump to analyze. It receives brief findings and does not load the entire dump into its own conversation.

@@pl
### Opis

Stosuj, gdy kontekst się zapełnia: duże wyniki, długie pliki, powtarzane odczyty, planowanie pracy równoległej. Przekazuj dużą ilość materiału subagentom; w głównym wątku zachowuj podsumowania, a nie surowe dane.

### Guard the Context Window — chroń okno kontekstu

**Dlaczego:** Przepełnienie kontekstu pogarsza jakość rozumowania, powoduje utratę informacji przy kompresji kontekstu i zatrzymuje postęp.

**Wzorzec:**
- **Określaj rozmiar etapów i ograniczaj zakres.** Ogranicz liczbę plików na etap, ustal budżety tur, uwzględnij koszty stosowanych mechanizmów.

@@pl-after
Zobacz też: [Analiza śladów wykonania](site:playbooks/trace-forensics), [Analiza działającego programu](site:playbooks/runtime-forensics).

@@en-after
See also: [Trace forensics](site:playbooks/trace-forensics), [Runtime forensics](site:playbooks/runtime-forensics).

