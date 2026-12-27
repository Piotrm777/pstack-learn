---
title: "Dyscyplina na granicach"
description: "Zasada Boundary Discipline z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Dyscyplina na granicach

<span class="doc-tag">Zasada · <code>principle-boundary-discipline</code></span>

<GuideBox>

**Po co jest ta zasada.** Oddziela sprawdzanie danych przychodzących z zewnątrz od właściwej logiki programu. Dane są sprawdzane raz, przy wejściu do systemu.

**Kiedy jej użyć.** Gdy program odczytuje konfigurację, argumenty poleceń, odpowiedzi API lub inne dane z sieci albo gdy łączy się z frameworkiem.

**Co daje w praktyce.** Formularz zamówienia sprawdza kwotę i walutę przy zapisie. Funkcja obliczająca podatek otrzymuje już sprawdzone dane i nie zależy od tego, czy pochodzą one z formularza, czy z API.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas podłączania walidacji, obsługi błędów lub adapterów frameworków. Skup warunki zabezpieczające na granicach systemu (CLI, konfiguracja, sieć, zewnętrzne API); ufaj wewnętrznym typom i utrzymuj logikę biznesową w czystych funkcjach.

### Boundary Discipline — dyscyplina na granicach {#boundary-discipline}

Przeprowadzaj walidację, zawężaj typy i obsługuj błędy tam, gdzie dane przekraczają granicę systemu (argumenty CLI, pliki konfiguracyjne, zewnętrzne API, sieć). Wewnątrz ufaj typom: bez ponownej walidacji i bez nadmiarowych sprawdzeń wartości null. Parsuj surowe dane na typy domenowe na granicy i nie dopuszczaj typów transportowych ani typów frameworka do publicznego interfejsu. Logika biznesowa znajduje się w czystych funkcjach bez zależności od frameworka. Powłoka, która je wywołuje, jest cienka.

Dwa testy. Czy te dane właśnie przekraczają granicę? Jeśli nie, walidacja jest nadmiarowa. Czy może to być czysta funkcja, którą powłoka tylko wywołuje? Jeśli tak, wydziel ją.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-boundary-discipline/SKILL.md</div>

<<< @/sources/skills/principle-boundary-discipline/SKILL.md {md}

</details>

Zobacz też: [Dyscyplina systemu typów](/principles/type-system-discipline), [Zmniejsz wysiłek czytelnika](/principles/minimize-reader-load).
