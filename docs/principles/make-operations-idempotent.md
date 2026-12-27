---
title: "Twórz operacje idempotentne"
description: "Zasada Make Operations Idempotent z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Twórz operacje idempotentne

<span class="doc-tag">Zasada · <code>principle-make-operations-idempotent</code></span>

<GuideBox>

**Po co jest ta zasada.** Sprawia, że ponowne uruchomienie operacji jest bezpieczne. Operacja idempotentna po jednym i po wielu wykonaniach daje ten sam końcowy stan.

**Kiedy jej użyć.** Przy projektowaniu poleceń, importów, migracji i pętli, które mogą zostać przerwane awarią lub uruchomione ponownie.

**Co daje w praktyce.** Import faktur przed zapisem sprawdza, które faktury już istnieją, i dodaje tylko brakujące. Jeśli import przerwie się w połowie, następne uruchomienie nie utworzy duplikatów.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas projektowania poleceń, kroków cyklu życia lub pętli przetwarzania działających w warunkach awarii, restartów i ponowień. Doprowadzaj do tego samego stanu końcowego niezależnie od częściowo wykonanych wcześniejszych uruchomień.

### Make Operations Idempotent — twórz operacje idempotentne {#make-operations-idempotent}

Projektuj każdą operację zmieniającą stan tak, aby doprowadzała do prawidłowego stanu niezależnie od tego, ile razy zostanie uruchomiona i w którym miejscu zatrzymało się poprzednie uruchomienie.

Wyprowadzaj każdy krok z istniejącego stanu, a nie z tego, co poprzednie uruchomienie zamierzało zrobić. Odczytaj bieżący stan, porównaj go z celem i wprowadź tylko różnicę.

Wszystko, co pozostawia uruchomienie (blokada, plik tymczasowy, częściowo zapisany rekord, przejęte zadanie), musi być rozpoznawalne przez następne uruchomienie jako nieaktualne, na podstawie dowodów zachowujących ważność niezależnie od miejsca, w którym mogło zatrzymać się poprzednie uruchomienie. Zapisuj do ścieżki tymczasowej i zmieniaj nazwę pliku, przenosząc go na docelowe miejsce.

Test: co się stanie, jeśli to uruchomi się dwa razy? A co, jeśli poprzednie uruchomienie uległo awarii w każdym możliwym punkcie? Jeśli odpowiedź zależy od tego, co pozostało, dodaj krok uzgadniania stanu.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-make-operations-idempotent/SKILL.md</div>

<<< @/sources/skills/principle-make-operations-idempotent/SKILL.md {md}

</details>

Zobacz też: [Zbuduj narzędzie](/principles/build-the-lever), [Rozdzielaj współdzielony stan przed szeregowaniem](/principles/separate-before-serializing-shared-state).
