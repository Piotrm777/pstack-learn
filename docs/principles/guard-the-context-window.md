---
title: "Chroń okno kontekstu"
description: "Zasada Guard the Context Window z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Chroń okno kontekstu

<span class="doc-tag">Zasada · <code>principle-guard-the-context-window</code></span>

<GuideBox>

**Po co jest ta zasada.** Chroni ograniczoną pojemność okna kontekstu agenta, czyli ilość informacji, które agent może uwzględniać w jednej rozmowie.

**Kiedy jej użyć.** Gdy agent przetwarza długie pliki, obszerne logi lub transkrypcje, wielokrotnie czyta te same dane albo planuje pracę równoległą.

**Co daje w praktyce.** Główny agent przekazuje subagentowi analizę dużego zrzutu pamięci. Otrzymuje od niego krótkie ustalenia i nie wczytuje całego zrzutu do własnej rozmowy.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj, gdy kontekst się zapełnia: duże wyniki, długie pliki, powtarzane odczyty, planowanie pracy równoległej. Przekazuj dużą ilość materiału subagentom; w głównym wątku zachowuj podsumowania, a nie surowe dane.

### Guard the Context Window — chroń okno kontekstu {#guard-the-context-window}

**Dlaczego:** Przepełnienie kontekstu pogarsza jakość rozumowania, powoduje utratę informacji przy kompresji kontekstu i zatrzymuje postęp.

**Wzorzec:**
- **Określaj rozmiar etapów i ograniczaj zakres.** Ogranicz liczbę plików na etap, ustal budżety tur, uwzględnij koszty stosowanych mechanizmów.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-guard-the-context-window/SKILL.md</div>

<<< @/sources/skills/principle-guard-the-context-window/SKILL.md {md}

</details>

Zobacz też: [Analiza śladów wykonania](/playbooks/trace-forensics), [Analiza działającego programu](/playbooks/runtime-forensics).
