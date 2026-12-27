---
title: "recall"
description: "Skill narzędziowy recall z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# recall

<span class="doc-tag">Skill narzędziowy · <code>recall</code></span>

<GuideBox>

**Po co jest ten skill.** Odtwarza bieżący kontekst pracy na podstawie ostatnich rozmów, aktualnego stanu repozytorium oraz wspólnych zapisów, takich jak zgłoszenia użytkowników i incydenty.

**Kiedy go użyć.** Przed rozpoczęciem lub wznowieniem pracy, gdy pytasz, nad czym ostatnio pracowano albo w którym miejscu przerwano zadanie.

**Co daje w praktyce.** Krótką notatkę o stanie poszczególnych wątków, powtarzających się problemach i jednym najbardziej użytecznym następnym działaniu.

</GuideBox>

## Tłumaczenie

**Opis:** Odtwórz swój ostatni kontekst pracy na podstawie własnej historii czatów, bieżącego stanu i wspólnych zapisów (zgłoszeń użytkowników, wcześniejszych poprawek, incydentów), a następnie przekaż zwięzłą notatkę o obecnym stanie. Używaj dla próśb „przypomnij moją pracę nad X”, „wprowadź mnie w aktualny stan”, „nad czym pracowałem”, „gdzie skończyłem”, przed rozpoczęciem lub wznowieniem pracy.

**Zanim rozpoczniesz lub wznowisz pracę, odtwarzasz ostatni kontekst pracy użytkownika i przekazujesz zwięzłe podsumowanie obecnego stanu oraz tego, co zrobić dalej.**

Pisz zwięźle i na temat. Czytaj tylko to, czego wymagają wątki objęte zakresem, a potem przestań.

Twój kontekst znajduje się w dwóch rodzajach zapisów. Twoja własna historia czatów zawiera to, co zrobiono i zdecydowano. Wspólne zapisy zawierają wszystko, co wydarzyło się wokół tego samego kodu pod innymi nazwami: objawy stale zgłaszane przez użytkowników, poprawki, które dostarczono i wycofano, oraz błędy nadal występujące w środowisku produkcyjnym. Te drugie zapisy znajdują się w systemie kontroli wersji, systemie śledzenia zgłoszeń, kanałach czatu i zgłoszeń, obszernych dokumentach oraz systemie śledzenia błędów. W przypadku funkcji z długą historią błędów większość jej historii znajduje się właśnie tam, więc nie odtwarzaj jej wyłącznie na podstawie swoich zapisów rozmów.

Zapisy rozmów znajdują się w `~/.cursor/projects/<slug>/agent-transcripts/<uuid>/<uuid>.jsonl`, gdzie `<slug>` to ścieżka obszaru roboczego bez początkowego ukośnika, w której każdy znak „/” zamieniono na „-” (więc `/Users/you/proj` staje się `Users-you-proj`). Każdy wiersz to jedna wiadomość czatu.

1. Sklasyfikuj, a następnie wybierz właściwą ścieżkę. Wznowienie jednego konkretnego wcześniejszego czatu należy do playbooka `session-pickup`, a nie do tego skilla. Zamiana zwyczajów w trwały skill to `automate-me`. Podsumowanie twojej pracy przeznaczone dla człowieka to inne zadanie. Recall wczytuje kontekst pracy z ostatnich czatów, zanim zaczniesz działać. Jeśli użytkownik przekazał ci już pełny opis stanu (ścieżki, gałąź, zmianę), użyj go i pomiń przeszukiwanie historii.
2. Ustal zakres przed wyszukiwaniem. Określ przedział czasu („ostatnio” oznacza rzeczywisty zakres, domyślnie ostatnie 7 dni), temat, jeśli go podano, oraz obszar roboczy (domyślnie aktywny. Nigdy nie czytaj zapisów rozmów z innego projektu bez wyraźnej prośby). Przedstaw ustalony zakres. Nigdy nie zamieniaj po cichu „wszystko” na „ostatnie N”.
3. Rozdziel pracę nad historią czatów. Uruchom równoległe subagenty na szybkim, tanim modelu, przydzielając każdemu fragment zbioru. Każdemu subagentowi poleć, aby uporządkował kandydatów według rzeczywistego czasu modyfikacji (`ls -t`), a nigdy według nazwy UUID, najpierw wyszukał temat przez grep, a następnie przeczytał tylko pasujące czaty i tylko ich istotne fragmenty oraz pominął bieżący czat i oczywisty szum (czaty subagentów, ewaluacji i testów). Każdy zwraca dane w tym samym schemacie, po jednym bloku na czat: temat, cel użytkownika, decyzje, otwarte wątki, trudności i poprawki oraz artefakty (PR, zgłoszenia, gałęzie), za każdym razem podając UUID czatu. W przypadku jednego lub dwóch czatów pomiń rozdzielanie pracy i wyszukuj bezpośrednio. Surowe zapisy rozmów pozostają u subagentów. Główny wątek otrzymuje tylko ich ustalenia. Dobierz poziom rozumowania każdego subagenta do zadania zgodnie z sekcją Subagents skilla **poteto-mode**.
4. Przeszukaj wspólne zapisy zawsze, gdy temat wskazuje funkcję, plik, podsystem, obszar lub błąd. Jest to zachowanie domyślne, a nie decyzja zależna od oceny, a sformułowanie „moja praca nad X” nie zwalnia z tego kroku. Uruchom po jednym subagencie badawczym dla każdego źródła, w trybie agenta, ponieważ tryb tylko do odczytu odbiera dostęp do MCP, i zapytaj każdego: „jaki jest obecny stan, czego próbowano i co się nie utrzymało oraz co użytkownicy nadal zgłaszają”. Uruchom je równolegle z analizą historii czatów. Brak wyników również jest ustaleniem. Pomiń niedostępny MCP i poinformuj o tym. Włącz otrzymane wyniki do notatki. Pomiń ten krok tylko przy przypominaniu samej aktywności bez wskazanego celu („co robiłem w tym tygodniu”), gdzie twoja własna historia i bieżący stan stanowią całą odpowiedź.
5. Zweryfikuj ustalenia względem bieżącego stanu. Weź PR, gałęzie i zgłoszenia znalezione podczas analizy historii i przeszukiwania wspólnych zapisów i sprawdź je za pomocą `git` i `gh`. Gdy odpowiedź zależy od tego, co agent rzeczywiście zrobił (jakich narzędzi użył, jakie pliki przeczytał, na jakie błędy natrafił), przeczytaj pełny zapis rozmowy, a nie tylko skróconą kopię lokalną.
6. Napisz notatkę zgodnie z poniższymi wymaganiami. Grupuj według wątków. Trzymaj się wskazanego tematu.

### Wymagania dotyczące wyniku {#output-contract}

Zacznij od podsumowania, potem podaj stan wątków, następnie problemy, a na końcu następny krok. Głębsze szczegóły umieść poniżej albo je usuń.

- **Podsumowanie.** Najwyżej 5 punktów. Czym jest ta praca i jaki jest jej ogólny stan.
- **Wątki.** Jeden wiersz na każdy, poprzedzony dokładnie jednym znacznikiem stanu: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]` lub `[planned, not started]`. Wątek bez znacznika nie jest jeszcze ukończony, więc nadaj mu znacznik.
- **Problemy.** Najwyżej 5, te powtarzające się. Uwzględnij objawy stale zgłaszane przez użytkowników oraz każdą poprawkę, którą dostarczono i wycofano, aby następna próba zaczynała się tam, gdzie poprzednia zakończyła się niepowodzeniem.
- **Następny krok.** Jedno najbardziej użyteczne następne działanie, sformułowane konkretnie.

Sąsiednia funkcja lub zgłoszenie pozostaje poza notatką, chyba że blokuje bieżącą pracę. Gdy podsumowanie i wiersze wątków nie mieszczą się na ekranie, skracaj szczegóły, zanim usuniesz wątki. Przepuść notatkę przez skill **unslop**, powołuj się na ustalenia z czatów przez UUID, a na ustalenia ze wspólnych zapisów przez ich źródło (numer PR, identyfikator zgłoszenia, stały odnośnik do czatu, zgłoszenie w systemie śledzenia błędów) i usuń prywatny kontekst przed każdym publicznym udostępnieniem.

**Odpowiedź:** notatka zgodna z powyższymi wymaganiami.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/recall/SKILL.md</div>

<<< @/sources/skills/recall/SKILL.md {md}

</details>
