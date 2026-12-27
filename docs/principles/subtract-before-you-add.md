---
title: "Usuń, zanim dodasz"
description: "Zasada Subtract Before You Add z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Usuń, zanim dodasz

<span class="doc-tag">Zasada · <code>principle-subtract-before-you-add</code></span>

<GuideBox>

**Po co jest ta zasada.** Zmniejsza złożoność systemu przed dodaniem do niego czegokolwiek. Dotyczy zarówno kodu, jak i promptów oraz dokumentacji.

**Kiedy jej użyć.** Przed rozszerzeniem funkcji, refaktoryzacją lub przepisaniem części systemu.

**Co daje w praktyce.** Przed dodaniem nowego formatu eksportu agent usuwa nieużywany format i powtarzające się sprawdzenia. Nową funkcję buduje dopiero na tak uproszczonej podstawie.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas ustalania kolejności dodawania, refaktoryzacji lub przepisywania. Najpierw usuń martwy kod, nadmiarowe walidatory i puste odwołania, a potem buduj na prostszej podstawie.

### Subtract Before You Add — usuń, zanim dodasz {#subtract-before-you-add}

Rozwijając system, najpierw usuń złożoność, a potem buduj. Domyślnie zaczynaj od usuwania.

Upraszczanie traktuj jako ciągłą inwestycję. Pozostaw projekt nieco prostszy i bardziej funkcjonalny, z takim samym lub mniejszym interfejsem niż ten, który zastałeś.

- Usuwaj przed budowaniem
- Ograniczaj przed dopracowywaniem (doprowadź rozwiązanie do minimum, zanim zainwestujesz w jakość)
- Projektuj pod zaobserwowane użycie, a nie spekulacyjne przypadki brzegowe
- Nie dodawaj spekulacyjnych walidatorów, parserów ani warunków zabezpieczających wykraczających poza wymagania specyfikacji
- Upraszczaj prompty (usuwaj nadmiarowe instrukcje i nadmiernie rozbudowane szablony)
- Gdy odwołanie nie wnosi nowej treści, usuń je zamiast zostawiać pusty element zastępczy.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-subtract-before-you-add/SKILL.md</div>

<<< @/sources/skills/principle-subtract-before-you-add/SKILL.md {md}

</details>

Zobacz też: [Protokół lenistwa](/principles/laziness-protocol), [Refaktoryzacja](/playbooks/refactoring).
