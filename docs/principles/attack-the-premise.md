---
title: "Sprawdź założenie"
description: "Zasada Attack the Premise z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Sprawdź założenie

<span class="doc-tag">Zasada · <code>principle-attack-the-premise</code></span>

<GuideBox>

**Po co jest ta zasada.** Przerywa serię nieskutecznych poprawek i kieruje uwagę na wspólne założenie, które może być błędne.

**Kiedy jej użyć.** Gdy co najmniej dwie próby naprawy oparte na tym samym przypuszczeniu zakończyły się niepowodzeniem w tej samej kontroli.

**Co daje w praktyce.** Załóżmy, że dwie poprawki zwiększające czas oczekiwania na odpowiedź serwera nie usunęły błędu. Obie zakładały, że serwer odpowiada zbyt wolno. Agent sprawdza to założenie bezpośrednio, na przykład mierząc, czy żądanie w ogóle dociera do serwera.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj, gdy dwie lub więcej poprawek opartych na tym samym założeniu nie przeszło tej samej kontroli. Zapisz to założenie i przetestuj je bezpośrednio, zanim napiszesz kolejną poprawkę, która się na nim opiera.

### Attack the Premise — sprawdź założenie {#attack-the-premise}

Gdy dwie lub więcej poprawek opartych na tym samym założeniu nie przeszło tej samej kontroli, podejrzewaj założenie, a nie poprawki.

- Zapisz założenie: jedno zdanie, które przyjmowała każda nieudana poprawka.
- Przetestuj je przed następną poprawką. Znajdź obserwację, która dałaby inny wynik, gdyby założenie było fałszywe, i przeprowadź ją. Patrz na to, jak rozkładają się niepowodzenia, a nie tylko na ich skalę.
- Jeśli dowody przeczą założeniu, poszukaj tego, co łączy niepowodzenia, a czego założenie nie przewidywało. Jeśli jedna część zawsze przegrywa, zmień to, co ją do tego doprowadza, zamiast dodawać mechanizm sprzątający po niej skutki.

Nie rozpoczynaj następnej poprawki, zanim założenie nie zostanie zapisane i przetestowane.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-attack-the-premise/SKILL.md</div>

<<< @/sources/skills/principle-attack-the-premise/SKILL.md {md}

</details>

Zobacz też: [Usuwaj przyczyny problemów](/principles/fix-root-causes), [Naprawa błędu](/playbooks/bug-fix).
