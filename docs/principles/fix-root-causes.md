---
title: Usuwaj przyczyny problemów
description: Zasada Fix Root Causes z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał.
---

# Usuwaj przyczyny problemów

<span class="doc-tag">Zasada · <code>principle-fix-root-causes</code></span>

<GuideBox>

**Po co jest ta zasada.** Kieruje agenta do miejsca, w którym problem naprawdę powstaje. Miejsce, w którym użytkownik widzi błąd, często jest tylko końcem łańcucha zdarzeń.

**Kiedy jej użyć.** Podczas debugowania, zwłaszcza gdy pierwsza propozycja poprawki polega na dodaniu warunku, ponowieniu operacji albo zignorowaniu błędu.

**Co daje w praktyce.** Załóżmy, że raport czasami pokazuje pustą datę. Ukrycie pustego pola w raporcie usuwa objaw. Ta zasada każe ustalić, dlaczego data jest pusta, poprawić źródło problemu i sprawdzić inne miejsca, które korzystają z tych samych danych.


**Dlaczego i jaki jest koszt.** Pełną ścieżkę od powracającego błędu do testu idempotencji w CI opisuje strona [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-1-quick-fix).

</GuideBox>

## Tłumaczenie

### Opis

Stosuj podczas debugowania. Prześledź każdy objaw wstecz do pierwszego miejsca, w którym system zadziałał nieprawidłowo, i tam wprowadź poprawkę. Warunek zabezpieczający jest poprawką tylko wtedy, gdy stan, który obsługuje, jest prawidłowy.

### Fix Root Causes — usuwaj przyczyny problemów

Napraw usterkę, a nie miejsce, w którym się ujawniła. Przyczyna źródłowa to pierwsze miejsce, w którym system zrobił coś, czego nie powinien, albo nie obsłużył stanu, który powinien obsłużyć.

- Najpierw odtwórz problem. Pytaj „dlaczego”, aż odpowiedzią będzie błędna decyzja w kodzie. Gdy utkniesz, dodaj instrumentację i odczytaj rzeczywisty stan.
- Zadaj pytanie, czy stan, który wywołał objaw, jest prawidłowy. Jeśli tak, obsłuż go w miejscu, w którym kod zawiódł. Jeśli taki stan nigdy nie powinien istnieć, dodanie tam sprawdzenia ukryje błąd, więc znajdź to, co ten stan wytworzyło. Warunki zabezpieczające, ponowienia, połykanie błędów, ograniczanie wartości do zakresu i odrzucanie stanu to typowe sposoby ukrywania błędu.
- Napraw wzorzec, a nie pojedynczy przypadek. Znajdź wszystkie miejsca z tą samą usterką.
- Jeśli ustalenie decydującego faktu wymagało głębokiej analizy, zaproponuj tani, stale działający sygnał, który pokazałby go już przy pierwszym spojrzeniu.

## Oryginał

<SourceDoc name="fix-root-causes" />

Ta zasada uzupełnia playbook [Naprawa błędu](/playbooks/bug-fix).
