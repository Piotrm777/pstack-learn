@@pl-guide
**Po co jest ten skill.** Buduje obraz działania podsystemu: jego architektury, przepływu wykonania oraz podziału odpowiedzialności między warstwami i pakietami.

**Kiedy go użyć.** Przed zmianą nieznanego kodu, przy wdrażaniu się do projektu lub gdy zastanawiasz się, gdzie umieścić nową funkcjonalność.

**Co daje w praktyce.** Subagent z dostępem tylko do odczytu przygotowuje wyjaśnienie dla doświadczonego inżyniera, a agent prowadzący przedstawia je bez istotnego przepisywania.

@@en-guide
**Purpose.** Builds a picture of how a subsystem works: its architecture, runtime flow, and division of responsibility across layers and packages.

**When to use it.** Before changing unfamiliar code, when onboarding to a project, or when deciding where a new feature should live.

**What it gives you.** A read-only subagent prepares an explanation for a senior engineer, and the leading agent presents it without substantially rewriting it.

@@pl
**Opis:** Używaj dla pytań „jak działa X”, do omawiania kodu przed wprowadzeniem zmiany oraz do pytań o umiejscowienie, odpowiedzialność i warstwy („gdzie to powinno się znajdować”, „który pakiet za to odpowiada”, „czy to właściwa warstwa”). Wyjaśnia architekturę podsystemów, przepływ wykonania i modele myślowe pomocne przy wdrażaniu się do projektu. Do ustalania motywacji użyj `why`.

Przeanalizuj bazę kodu, aby odpowiedzieć na pytania „jak działa X?”.

Jeśli zakres jest niejednoznaczny, przedstaw swoją interpretację i rozpocznij analizę. Użytkownik może skierować cię w inną stronę.

### 1. Wyjaśnij

Uruchom jednego subagenta narzędziem Task z ustawieniami `subagent_type: generalPurpose` i `readonly: true`, który w jednym przebiegu przeanalizuje kod i go wyjaśni. Przekaż mu pytanie użytkownika oraz następującą instrukcję:

> Piszesz wyjaśnienie architektury dla doświadczonego inżyniera. Przeanalizuj bazę kodu i napisz wyjaśnienie, po którego przeczytaniu doświadczony inżynier nieznający tego obszaru będzie miał solidny model myślowy. Powinien rozumieć architekturę na tyle dobrze, by pewnie rozpocząć w niej pracę. Masz dostęp do bazy kodu tylko do odczytu.

### 2. Przedstaw

Przedstaw wynik pracy subagenta. Drobne poprawki zwiększające przejrzystość lub dodające kontekst z rozmowy są dozwolone. Nie przepisuj go w istotnym zakresie.

@@pl-after
Zobacz też: [why](site:skills/why), [teach](site:skills/teach).
@@en-after
See also: [why](site:skills/why), [teach](site:skills/teach).
