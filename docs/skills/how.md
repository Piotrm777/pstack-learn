---
title: "how"
description: "Skill narzędziowy how z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# how

<span class="doc-tag">Skill narzędziowy · <code>how</code></span>

<GuideBox>

**Po co jest ten skill.** Buduje obraz działania podsystemu: jego architektury, przepływu wykonania oraz podziału odpowiedzialności między warstwami i pakietami.

**Kiedy go użyć.** Przed zmianą nieznanego kodu, przy wdrażaniu się do projektu lub gdy zastanawiasz się, gdzie umieścić nową funkcjonalność.

**Co daje w praktyce.** Subagent z dostępem tylko do odczytu przygotowuje wyjaśnienie dla doświadczonego inżyniera, a agent prowadzący przedstawia je bez istotnego przepisywania.

</GuideBox>

## Tłumaczenie

**Opis:** Używaj dla pytań „jak działa X”, do omawiania kodu przed wprowadzeniem zmiany oraz do pytań o umiejscowienie, odpowiedzialność i warstwy („gdzie to powinno się znajdować”, „który pakiet za to odpowiada”, „czy to właściwa warstwa”). Wyjaśnia architekturę podsystemów, przepływ wykonania i modele myślowe pomocne przy wdrażaniu się do projektu. Do ustalania motywacji użyj `why`.

Przeanalizuj bazę kodu, aby odpowiedzieć na pytania „jak działa X?”.

Jeśli zakres jest niejednoznaczny, przedstaw swoją interpretację i rozpocznij analizę. Użytkownik może skierować cię w inną stronę.

### 1. Wyjaśnij {#1-explain}

Uruchom jednego subagenta narzędziem Task z ustawieniami `subagent_type: generalPurpose` i `readonly: true`, który w jednym przebiegu przeanalizuje kod i go wyjaśni. Przekaż mu pytanie użytkownika oraz następującą instrukcję:

> Piszesz wyjaśnienie architektury dla doświadczonego inżyniera. Przeanalizuj bazę kodu i napisz wyjaśnienie, po którego przeczytaniu doświadczony inżynier nieznający tego obszaru będzie miał solidny model myślowy. Powinien rozumieć architekturę na tyle dobrze, by pewnie rozpocząć w niej pracę. Masz dostęp do bazy kodu tylko do odczytu.

### 2. Przedstaw {#2-present}

Przedstaw wynik pracy subagenta. Drobne poprawki zwiększające przejrzystość lub dodające kontekst z rozmowy są dozwolone. Nie przepisuj go w istotnym zakresie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/how/SKILL.md</div>

<<< @/sources/skills/how/SKILL.md {md}

</details>

Zobacz też: [why](/skills/why), [teach](/skills/teach).
