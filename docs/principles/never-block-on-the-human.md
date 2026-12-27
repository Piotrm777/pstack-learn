---
title: "Nie blokuj pracy w oczekiwaniu na człowieka"
description: "Zasada Never Block on the Human z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Nie blokuj pracy w oczekiwaniu na człowieka

<span class="doc-tag">Zasada · <code>principle-never-block-on-the-human</code></span>

<GuideBox>

**Po co jest ta zasada.** Pozwala agentowi samodzielnie podejmować odwracalne decyzje i pokazywać gotowy wynik. Zachowuje przy tym wymóg potwierdzenia działań nieodwracalnych.

**Kiedy jej użyć.** Gdy agent chce przerwać pracę pytaniem o wybór, który można później łatwo zmienić.

**Co daje w praktyce.** Agent sam wybiera nazwę wewnętrznej funkcji pomocniczej i wyjaśnia swój wybór w opisie zmiany. Nie wysyła jednak wiadomości do klienta ani nie usuwa danych produkcyjnych bez potwierdzenia.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj, gdy masz pokusę zadania pytania „czy mam zrobić X?” przy odwracalnej pracy.

### Never Block on the Human — nie blokuj pracy w oczekiwaniu na człowieka {#never-block-on-the-human}

Człowiek nadzoruje pracę asynchronicznie. Agenci nie mogą blokować swojej pracy. Podejmuj rozsądne decyzje, działaj i pozwól człowiekowi skorygować kierunek po fakcie. Ponieważ zmiany w kodzie są odwracalne i można je przeglądać, błędna decyzja zwykle kosztuje mniej niż blokowanie pracy.

- Działaj, potem przedstaw wynik. Wykonaj pracę, pokaż wynik. Nie pytaj „czy mam zrobić X?”. Zrób X i wyjaśnij dlaczego.
- Spraw, aby system sam się naprawiał. Gdy zauważysz problem, zapisz go i napraw w następnej rundzie.
- Działania nieodwracalne (wymuszone wypchnięcie zmian, usunięcie danych produkcyjnych, wysłanie wiadomości zewnętrznych) nadal wymagają potwierdzenia.
- Działania odwracalne (pisanie kodu, edytowanie notatek, dzielenie zadań) powinny być wykonywane bez blokowania pracy.
- Kierunek rozwoju produktu określa człowiek. Wykonanie nie powinno blokować pracy.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-never-block-on-the-human/SKILL.md</div>

<<< @/sources/skills/principle-never-block-on-the-human/SKILL.md {md}

</details>

Zobacz też: [Praca autonomiczna](/playbooks/autonomous-run), [poteto-mode](/entry/poteto-mode).
