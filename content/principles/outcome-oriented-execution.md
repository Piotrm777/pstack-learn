@@pl-guide
**Po co jest ta zasada.** Kieruje migrację lub przepisywanie kodu prosto do docelowej architektury. Zapobiega pozostawianiu tymczasowych rozwiązań, które z czasem stają się stałe.

**Kiedy jej użyć.** Przy zaplanowanych migracjach i przepisywaniu kodu, gdy etapy pracy są wyraźnie określone.

**Co daje w praktyce.** Podczas przenoszenia modułu do nowego API zespół z góry ustala, w której gałęzi i na jakim etapie część testów może nie przechodzić. Nie buduje dodatkowej warstwy zgodności tylko po to, by ukryć ten przejściowy stan.

@@en-guide
**Purpose.** Directs a migration or rewrite straight toward the target architecture. It prevents temporary solutions from becoming permanent over time.

**When to use it.** During planned migrations and rewrites with clearly defined phases.

**What it gives you.** When moving a module to a new API, the team decides in advance on which branch and at which stage some tests may fail. It does not build an extra compatibility layer merely to hide that transitional state.

@@pl
### Opis

Stosuj podczas planowanego przepisywania kodu i migracji z wyraźnymi granicami etapów. Doprowadź system do docelowej architektury; nie utrzymuj płynnych stanów pośrednich za pomocą jednorazowego kodu zapewniającego zgodność.

### Outcome-Oriented Execution — działaj z myślą o wyniku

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

@@pl-after
Zobacz też: [Przenieś wywołania i usuń stare API](site:principles/migrate-callers-then-delete-legacy-apis), [Plan wieloetapowy](site:playbooks/multi-phase-plan).

@@en-after
See also: [Migrate Callers Then Delete Legacy APIs](site:principles/migrate-callers-then-delete-legacy-apis), [Multi-phase plan](site:playbooks/multi-phase-plan).

