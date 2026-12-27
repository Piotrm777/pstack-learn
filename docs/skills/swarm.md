---
title: "swarm"
description: "Skill narzędziowy swarm z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# swarm

<span class="doc-tag">Skill narzędziowy · <code>swarm</code></span>

<GuideBox>

**Po co jest ten skill.** Rozdziela pracę między wielu równoległych agentów, zbiera ich wyniki i zwraca jeden raport.

**Kiedy go użyć.** Gdy trzeba sprawdzić wiele niezależnych części systemu, porównać modele lub rozwiązania w wyścigu albo przeprowadzić szerokie rozpoznanie. Wywołaj go poleceniem `/swarm`.

**Co daje w praktyce.** Jeden raport z tabelą wyników, krótkim opisem problemów i listą braków. Brak wyniku dla części pracy nie jest traktowany jako zaliczenie.

</GuideBox>

## Tłumaczenie

**Opis:** Rozdziel pracę między N równoległych wykonawców, zbierz wszystkie ich wyniki i zwróć jeden raport. Używaj dla `/swarm`, polecenia „zrób to rojem” lub do równoległego pokrywania zakresu, wyścigów, serii prób i rozpoznania.

### Początek {#start}

Zanim cokolwiek uruchomisz, utwórz listę zadań z jedną pozycją dla każdej fazy.

1. Określ ramy
2. Rozdziel pracę
3. Zbierz wyniki
4. Zaraportuj

### Faza A: Określ ramy {#phase-a-frame}

1. Określ warunek ukończenia oraz artefakt lub raport, który rój musi zwrócić.
2. Wybierz sposób organizacji. Podziel pracę na fragmenty, przeprowadź wyścig N wykonawców z identycznymi instrukcjami albo połącz oba podejścia. W przypadku wyścigu lub podejścia mieszanego przed uruchomieniem wykonawców zadeklaruj `first pass`, `rank all` lub `best-of`.
3. Wybierz model wykonawców z wiersza `swarm workers` w pliku `~/.cursor/rules/pstack-models.mdc`. Jeśli brakuje tej reguły lub tego wiersza, użyj `claude-opus-5-5-high-fast`. Dla `auto` lub `inherit-parent` pomiń `model`, aby wykonawcy działali na modelu agenta nadrzędnego. Jeśli narzędzie Task odrzuci identyfikator modelu, użyj modelu domyślnego i poinformuj o tym. Jeśli odrzuci model domyślny, użyj najbliższego prawidłowego identyfikatora z tej samej rodziny wskazanego w jego komunikacie błędu. W przypadku wyścigu modeli z góry wskaż model każdego uczestnika. Dobierz poziom rozumowania każdego subagenta do zadania zgodnie z sekcją Subagents skilla **poteto-mode**.
4. Jeśli wykonawca zapisuje dane, przydziel każdemu jego własne miejsce zapisu wyników. Gdy wykonawcy weryfikują lub mierzą commity, każda instrukcja wskazuje dokładne skróty SHA. Instrukcja pomiaru określa również metodę (liczbę próbek, definicję jednej próbki, kolejność). Wykonawca zapisuje obie te informacje w swoim wyniku.

### Faza B: Rozdziel pracę {#phase-b-fan-out}

Uruchom wszystkich N wykonawców w jednej wiadomości z ustawieniami `subagent_type: generalPurpose`, `environment: "cloud"`, `run_in_background: true` oraz modelem z kroku 3, pozostawionym bez wartości dla `auto` lub `inherit-parent`. Używaj `environment: "local"` tylko wtedy, gdy wykonawca potrzebuje dostępu do czegoś na komputerze użytkownika.

Gdy wykonawca musi zacząć od wypchniętej gałęzi innej niż domyślna, przekaż `cloud_base_branch`.

Każda instrukcja jest samodzielna. Zawrzyj w niej cel, zakres, dokładny fragment lub wariant wyścigu, sposób weryfikacji i to, co należy zaraportować. Raporty używają oznaczeń `PASS`, `ISSUES` lub `BLOCKED` wraz z dowodami. Wykonawca, który potrafi udowodnić defekt, raportuje `ISSUES` i wymienia każdy problem, który potrafi udowodnić, a nie tylko pierwszy.

Jeśli wykonawca odpadnie, kontynuuj z N-1 wykonawcami i odnotuj to.

### Faza C: Zbierz wyniki {#phase-c-aggregate}

Przeczytaj wyniki końcowe. Odrzuć wynik, który nie zawiera skrótów SHA i metody wskazanych w instrukcji, i jednokrotnie uruchom ponownie tego wykonawcę. Po drugim braku odnotuj lukę. Luka nie liczy się jako zaliczenie. Przy pokrywaniu zakresu każdy wymagany fragment musi mieć wynik. Przy wyścigu zastosuj regułę wyboru zadeklarowaną z góry. Użyj pierwszego pomyślnego wyniku, rankingu wszystkich wyników lub najlepszego wyniku. Nie wklejaj surowych danych od wykonawców.

### Faza D: Zaraportuj {#phase-d-report}

Zwróć na czacie jeden zbiorczy raport z tabelą wyników, jednozdaniowymi opisami problemów, informacją o lukach lub wykonawcach, którzy odpadli, oraz regułą wyścigu, jeśli go przeprowadzono.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/swarm/SKILL.md</div>

<<< @/sources/skills/swarm/SKILL.md {md}

</details>
