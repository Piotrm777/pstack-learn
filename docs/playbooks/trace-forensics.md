---
title: "Analiza śladów wykonania"
description: "Playbook Trace forensics z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Analiza śladów wykonania

<span class="doc-tag">Playbook · <code>trace-forensics</code></span>

<GuideBox>

**Po co jest ten playbook.** Wyjaśnia problem na podstawie już zapisanego pliku diagnostycznego. Agent czyta ten plik i nie uruchamia programu ponownie.

**Kiedy go użyć.** Gdy masz profil procesora, zrzut sterty lub zapis zawieszenia procesu, na przykład z komputera klienta albo z wcześniejszego uruchomienia.

**Co daje w praktyce.** Agent zamienia zapis na dane, do których może kierować zapytania, i wskazuje miejsce w kodzie. Jeśli nie ma drugiego zapisu do porównania, wyraźnie oznacza wniosek jako najsilniejszą hipotezę.

</GuideBox>

## Tłumaczenie

### Trace forensics {#trace-forensics}

**Ty odpowiadasz za diagnozę na podstawie artefaktu.**

Ten playbook różni się od **Runtime forensics**, który dodaje instrumentację do działającego procesu. Tutaj zapis już istnieje. Artefakt jest niezmiennym zbiorem danych: czytaj go, nie uruchamiaj ponownie. Używaj ogólnych narzędzi: DevTools lub parsera śladów dla cpuprofile i `.json.gz`, edytora tekstu dla spindump, swoich narzędzi do analizy sterty dla heapsnapshot.

1. Rozpoznaj format i wczytaj plik odpowiednim narzędziem. Duże artefakty analizuj za pomocą subagenta (skill **principle-guard-the-context-window**), a w głównym wątku zachowaj skrócony wynik. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
2. Przekształć surowy artefakt w postać umożliwiającą zadawanie zapytań. Zapisz ślad lub zrzut sterty do sqlite, po jednym wierszu na próbkę, ramkę lub węzeł. Doprowadź dane do postaci umożliwiającej zadawanie zapytań, zanim zaczniesz je czytać.
3. Zawęź poszukiwania do przyczyny. Wyszukaj zapytaniem ramki, które zajmują najwięcej czasu, i przejdź po drzewie wywołań do najczęściej wykonywanej ścieżki (hot path). W przypadku wycieku prześledź łańcuch odwołań od obiektu objętego wyciekiem do korzenia odśmiecania pamięci (GC root). W przypadku spindump znajdź wątek zablokowany lub utknięty podczas używania CPU oraz przyczynę jego oczekiwania.
4. Przypisz ustalenia do kodu źródłowego. Powiąż ramkę zużywającą najwięcej czasu z plikiem, symbolem i linią za pomocą symboli zawartych w samym artefakcie. Ramka bez powiązania z kodem źródłowym nie jest jeszcze diagnozą. Rozwiąż symbole albo napisz wprost, że artefakt ich nie zawiera.
5. Jeśli masz sparowany zapis, porównaj artefakty sprzed zmiany i po niej, aby potwierdzić ustalenie. W przeciwnym razie oznacz ustalenie jako najsilniejszą hipotezę popartą przez artefakt, a nie jako potwierdzoną przyczynę.
6. Przekaż diagnozę z odwołaniami do źródeł, bez poprawki, chyba że o nią poproszono. Gdy przyczyna jest znana, skieruj pracę do playbooka Bug fix lub Perf issue. Punkt kontrolny przepustowości (throughput checkpoint) pozostaje jedną linią: `throughput checkpoint: n/a, read-only forensics`.

**Odpowiedź:** artefakt i jego format, skrócony wynik analizy, miejsce w kodzie źródłowym, ścieżki do artefaktów oraz informacja, czy sparowany zapis potwierdził ustalenie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/trace-forensics.md</div>

<<< @/sources/skills/poteto-mode/playbooks/trace-forensics.md {md}

</details>

Zobacz też: [Analiza działającego programu](/playbooks/runtime-forensics), [Chroń okno kontekstu](/principles/guard-the-context-window).
