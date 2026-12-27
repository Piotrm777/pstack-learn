@@pl-guide
**Po co jest ta zasada.** Zmniejsza złożoność systemu przed dodaniem do niego czegokolwiek. Dotyczy zarówno kodu, jak i promptów oraz dokumentacji.

**Kiedy jej użyć.** Przed rozszerzeniem funkcji, refaktoryzacją lub przepisaniem części systemu.

**Co daje w praktyce.** Przed dodaniem nowego formatu eksportu agent usuwa nieużywany format i powtarzające się sprawdzenia. Nową funkcję buduje dopiero na tak uproszczonej podstawie.

@@en-guide
**Purpose.** Reduces a system's complexity before anything is added to it. It applies to code as well as prompts and documentation.

**When to use it.** Before extending a feature, refactoring, or rewriting part of a system.

**What it gives you.** Before adding a new export format, the agent removes an unused format and duplicate checks. Only then does it build the new feature on the simplified base.

@@pl
### Opis

Stosuj podczas ustalania kolejności dodawania, refaktoryzacji lub przepisywania. Najpierw usuń martwy kod, nadmiarowe walidatory i puste odwołania, a potem buduj na prostszej podstawie.

### Subtract Before You Add — usuń, zanim dodasz

Rozwijając system, najpierw usuń złożoność, a potem buduj. Domyślnie zaczynaj od usuwania.

Upraszczanie traktuj jako ciągłą inwestycję. Pozostaw projekt nieco prostszy i bardziej funkcjonalny, z takim samym lub mniejszym interfejsem niż ten, który zastałeś.

- Usuwaj przed budowaniem
- Ograniczaj przed dopracowywaniem (doprowadź rozwiązanie do minimum, zanim zainwestujesz w jakość)
- Projektuj pod zaobserwowane użycie, a nie spekulacyjne przypadki brzegowe
- Nie dodawaj spekulacyjnych walidatorów, parserów ani warunków zabezpieczających wykraczających poza wymagania specyfikacji
- Upraszczaj prompty (usuwaj nadmiarowe instrukcje i nadmiernie rozbudowane szablony)
- Gdy odwołanie nie wnosi nowej treści, usuń je zamiast zostawiać pusty element zastępczy.

@@pl-after
Zobacz też: [Protokół lenistwa](site:principles/laziness-protocol), [Refaktoryzacja](site:playbooks/refactoring).

@@en-after
See also: [Laziness Protocol](site:principles/laziness-protocol), [Refactoring](site:playbooks/refactoring).

