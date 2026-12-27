---
title: "Działaj z myślą o wyniku"
description: "Zasada Outcome-Oriented Execution z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Działaj z myślą o wyniku

<span class="doc-tag">Zasada · <code>principle-outcome-oriented-execution</code></span>

<GuideBox>

**Po co jest ta zasada.** Kieruje migrację lub przepisywanie kodu prosto do docelowej architektury. Zapobiega pozostawianiu tymczasowych rozwiązań, które z czasem stają się stałe.

**Kiedy jej użyć.** Przy zaplanowanych migracjach i przepisywaniu kodu, gdy etapy pracy są wyraźnie określone.

**Co daje w praktyce.** Podczas przenoszenia modułu do nowego API zespół z góry ustala, w której gałęzi i na jakim etapie część testów może nie przechodzić. Nie buduje dodatkowej warstwy zgodności tylko po to, by ukryć ten przejściowy stan.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas planowanego przepisywania kodu i migracji z wyraźnymi granicami etapów. Doprowadź system do docelowej architektury; nie utrzymuj płynnych stanów pośrednich za pomocą jednorazowego kodu zapewniającego zgodność.

### Outcome-Oriented Execution — działaj z myślą o wyniku {#outcome-oriented-execution}

Optymalizuj pod kątem zamierzonego, sprawdzalnego stanu końcowego zamiast utrzymywać płynne stany pośrednie.

**Dlaczego:** Utrzymywanie pełnej stabilności każdego kroku pośredniego często prowadzi do powstania tymczasowego kodu zapewniającego zgodność, który staje się długotrwałym długiem technicznym. Doprowadź system do docelowej architektury i udowadniaj poprawność na wyraźnie określonych granicach weryfikacji.

**Podstawowa reguła:**
- Stawiaj integralność stanu końcowego ponad stabilność stanów przejściowych
- Przejściowe zakłócenia działania są dopuszczalne, gdy są zaplanowane, ograniczone zakresem i odwracalne

**Zabezpieczenia:**
- Stosuj to do planowanego przepisywania kodu i migracji z wyraźnymi granicami etapów
- Określ, gdzie tymczasowe zakłócenia działania są dopuszczalne
- Podczas migracji utrzymuj kontrole dające wiarygodne informacje o aktywnie zmienianych obszarach
- Po zakończeniu planu wymagaj pełnej weryfikacji statycznej i weryfikacji podczas działania programu.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-outcome-oriented-execution/SKILL.md</div>

<<< @/sources/skills/principle-outcome-oriented-execution/SKILL.md {md}

</details>

Zobacz też: [Przenieś wywołania i usuń stare API](/principles/migrate-callers-then-delete-legacy-apis), [Plan wieloetapowy](/playbooks/multi-phase-plan).
