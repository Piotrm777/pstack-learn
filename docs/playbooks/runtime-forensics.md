---
title: "Analiza działającego programu"
description: "Playbook Runtime forensics z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Analiza działającego programu

<span class="doc-tag">Playbook · <code>runtime-forensics</code></span>

<GuideBox>

**Po co jest ten playbook.** Diagnozuje problem na podstawie danych pobranych z uruchomionego procesu. Wynikiem jest udokumentowana diagnoza, a nie poprawka.

**Kiedy go użyć.** Gdy proces zużywa procesor bez wyraźnego powodu, traci pamięć albo interfejs wyświetla się nieprawidłowo, a problem można zaobserwować podczas działania programu.

**Co daje w praktyce.** Agent zbiera profil procesora, zrzut pamięci lub ślad z przeglądarki, wskazuje konkretną funkcję i potwierdza mechanizm błędu na działającym procesie. Dopiero potem można przejść do naprawy.

</GuideBox>

## Tłumaczenie

### Runtime forensics {#runtime-forensics}

**Ty odpowiadasz za diagnozę. Dodaj instrumentację do działającego procesu, nie teoretyzuj na podstawie kodu źródłowego.** Wynikiem pracy jest diagnoza z odwołaniami do źródeł, a nie poprawka.

1. Zarejestruj sygnał z działającego programu w odpowiednim interfejsie za pomocą skilla sterującego: profil CPU dla procesu kręcącego się w pętli, zrzut sterty (heap snapshot) dla wycieku pamięci, ślad CDP dla usterki wizualnej. Rzeczywisty artefakt, a nie przypuszczenie.
2. Sprowadź artefakt do rozstrzygającego dowodu: funkcji na najczęściej wykonywanej ścieżce (hot path), łańcucha odwołań utrzymujących obiekt objęty wyciekiem, prowadzącego do korzenia odśmiecania pamięci (GC root), albo pętli uruchamiającej się bez danych wejściowych. Duże artefakty analizuj za pomocą subagenta (skill zasady **guard-the-context-window**), a w głównym wątku zachowaj skrócony wynik. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
3. Udowodnij mechanizm, zanim w niego uwierzysz. Wstrzyknij instrumentację do działającego procesu, wykonując kod przez CDP, albo wprowadź szybką poprawkę do działającego kodu bez ponownego wczytywania, aby tanio potwierdzić hipotezę.
4. Powiąż ustalenie z kodem źródłowym: plikiem, symbolem i linią, która przydziela pamięć lub planuje wykonanie.
5. Punkt kontrolny przepustowości (throughput checkpoint) pozostaje jedną linią: `throughput checkpoint: n/a, read-only forensics`.

**Odpowiedź:** zarejestrowany sygnał, skrócony wynik analizy, sposób udowodnienia mechanizmu, miejsce w kodzie źródłowym, ścieżki do artefaktów. Bez poprawki, chyba że o nią poproszono. Gdy przyczyna jest znana, przekaż pracę do playbooka Bug fix lub Perf.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/runtime-forensics.md</div>

<<< @/sources/skills/poteto-mode/playbooks/runtime-forensics.md {md}

</details>

Zobacz też: [Analiza śladów wykonania](/playbooks/trace-forensics), [Chroń okno kontekstu](/principles/guard-the-context-window).
