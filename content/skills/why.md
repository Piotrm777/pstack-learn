@@pl-guide
**Po co jest ten skill.** Wyjaśnia, dlaczego system działa w określony sposób, na podstawie historii decyzji: commitów, dyskusji w PR i innych zapisów.

**Kiedy go użyć.** Gdy pytasz o uzasadnienie projektu, analizujesz regresję, przygotowujesz analizę po awarii albo sprawdzasz, skąd wzięła się wartość progowa oparta na danych.

**Co daje w praktyce.** Otrzymujesz wyjaśnienie z odwołaniami do źródeł. Oddziela ono to, co zapisali autorzy, od wniosków samego agenta i wskazuje pytania, na które historia nie odpowiada.

@@en-guide
**Purpose.** Explains why a system works the way it does, based on the history of decisions: commits, PR discussions, and other records.

**When to use it.** When asking for design rationale, investigating a regression, preparing a postmortem, or checking where a data-backed threshold came from.

**What it gives you.** A cited explanation that separates what the authors wrote from the agent's own inferences and identifies questions the record does not answer.

@@pl
**Opis:** Używaj dla pytań „dlaczego X działa w ten sposób”, „dlaczego wybraliśmy Y”, do ustalania uzasadnienia projektu, analizy regresji, analiz po awariach lub wartości progowych opartych na danych. Zwraca opartą na źródłach analizę decyzji i kompromisów. Do wyjaśniania działania programu użyj `how`.

Odpowiadaj na podstawie zapisów, a nie kodu: przeczytaj commity i dyskusje w PR, które wprowadziły badany element oraz każdą późniejszą zmianę, a jeśli śladów jest niewiele, także inne źródła. Cytuj to, co napisali autorzy, oznaczaj własne wnioski jako wnioski i powiedz, na co zapisy nie dają odpowiedzi.

@@pl-after
Zobacz też: [how](site:skills/how), [teach](site:skills/teach).
@@en-after
See also: [how](site:skills/how), [teach](site:skills/teach).
