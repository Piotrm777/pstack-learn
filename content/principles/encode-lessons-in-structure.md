@@pl-guide
**Po co jest ta zasada.** Zamienia powtarzające się pouczenia w automatyczne mechanizmy. Reguła zapisana w narzędziu działa bez polegania na pamięci ludzi i agentów.

**Kiedy jej użyć.** Gdy ta sama instrukcja jest pisana drugi raz albo ten sam błąd trzeba poprawiać wielokrotnie.

**Co daje w praktyce.** Jeśli programiści regularnie zapominają dodać opis do nowego pola konfiguracji, projekt może automatycznie odrzucać taką konfigurację podczas kontroli zamiast dodawać kolejne przypomnienie do dokumentacji.

@@en-guide
**Purpose.** Turns repeated reminders into automatic mechanisms. A rule built into a tool works without relying on the memory of people or agents.

**When to use it.** When the same instruction is written a second time, or the same mistake has to be corrected repeatedly.

**What it gives you.** If developers regularly forget to add a description to a new configuration field, the project can automatically reject such a configuration during a check instead of adding another reminder to the documentation.

@@pl
### Opis

Stosuj, gdy zauważysz, że drugi raz piszesz tę samą instrukcję, lub dostrzeżesz powtarzającą się poprawkę. Zapisz regułę jako regułę lintera, flagę metadanych, kontrolę podczas działania programu lub skrypt, zamiast dodawać kolejny tekst.

### Encode Lessons in Structure — zapisuj wnioski w strukturze

Jeśli wniosek wymaga oceny sytuacji i nie da się go zapisać w takiej formie, wyeksponuj instrukcję i dodaj przykład błędnego działania.

**Wniosek:** Jeśli poprawka ma charakter strukturalny, zastosuj tylko poprawkę strukturalną. Instrukcja jest objawem.

@@pl-after
Zobacz też: [Zbuduj narzędzie](site:principles/build-the-lever), [Tworzenie skilla](site:playbooks/authoring-a-skill).

@@en-after
See also: [Build the Lever](site:principles/build-the-lever), [Authoring a skill](site:playbooks/authoring-a-skill).

