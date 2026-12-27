---
title: "Zapisuj wnioski w strukturze"
description: "Zasada Encode Lessons in Structure z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Zapisuj wnioski w strukturze

<span class="doc-tag">Zasada · <code>principle-encode-lessons-in-structure</code></span>

<GuideBox>

**Po co jest ta zasada.** Zamienia powtarzające się pouczenia w automatyczne mechanizmy. Reguła zapisana w narzędziu działa bez polegania na pamięci ludzi i agentów.

**Kiedy jej użyć.** Gdy ta sama instrukcja jest pisana drugi raz albo ten sam błąd trzeba poprawiać wielokrotnie.

**Co daje w praktyce.** Jeśli programiści regularnie zapominają dodać opis do nowego pola konfiguracji, projekt może automatycznie odrzucać taką konfigurację podczas kontroli zamiast dodawać kolejne przypomnienie do dokumentacji.


**Dlaczego i jaki jest koszt.** Jak zatrzymać powtarzające się uwagi z review bez przepalania tokenów na LLM opisuje ścieżka [Zamień zasady w kontrole](/quality/deterministic-gates#sciezka-5-powtarzajace-sie-bledy).

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj, gdy zauważysz, że drugi raz piszesz tę samą instrukcję, lub dostrzeżesz powtarzającą się poprawkę. Zapisz regułę jako regułę lintera, flagę metadanych, kontrolę podczas działania programu lub skrypt, zamiast dodawać kolejny tekst.

### Encode Lessons in Structure — zapisuj wnioski w strukturze {#encode-lessons-in-structure}

Jeśli wniosek wymaga oceny sytuacji i nie da się go zapisać w takiej formie, wyeksponuj instrukcję i dodaj przykład błędnego działania.

**Wniosek:** Jeśli poprawka ma charakter strukturalny, zastosuj tylko poprawkę strukturalną. Instrukcja jest objawem.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-encode-lessons-in-structure/SKILL.md</div>

<<< @/sources/skills/principle-encode-lessons-in-structure/SKILL.md {md}

</details>

Zobacz też: [Zbuduj narzędzie](/principles/build-the-lever), [Tworzenie skilla](/playbooks/authoring-a-skill).
