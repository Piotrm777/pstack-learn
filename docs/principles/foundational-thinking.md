---
title: "Myślenie o podstawach"
description: "Zasada Foundational Thinking z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Myślenie o podstawach

<span class="doc-tag">Zasada · <code>principle-foundational-thinking</code></span>

<GuideBox>

**Po co jest ta zasada.** Ustala kolejność pracy: najpierw dane i wspólne podstawy, potem logika. Dobrze dobrane struktury danych upraszczają cały kod, który z nich korzysta.

**Kiedy jej użyć.** Przed rozpoczęciem implementacji, zwłaszcza gdy kilka części programu będzie korzystać z tych samych danych lub działać równocześnie.

**Co daje w praktyce.** Przed dodaniem obsługi rezerwacji agent określa, jak zapisać rezerwację i kto będzie ją odczytywał. Sprawdza, co się stanie, gdy dwa procesy zmienią ją jednocześnie, a następnie przygotowuje wspólne typy i testy.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj przed napisaniem logiki: przy wyborze podstawowych typów i struktur danych, ustalaniu kolejności prac nad szkieletem i funkcjami oraz pytaniu, co współdzielą równolegle działające podmioty. Dobrze zaprojektuj struktury danych, aby dalszy kod stał się oczywisty.

### Foundational Thinking — myślenie o podstawach {#foundational-thinking}

Dobrze określ strukturę danych przed napisaniem logiki. Wcześnie zdefiniuj podstawowe typy, prześledź każdy sposób dostępu do danych i wybierz struktury odpowiadające dominującym ścieżkom. Stosuj DRY (nie powtarzaj się) do struktury, a nie do każdej linii.

Zanim zaczniesz współdzielić stan między podmiotami, zapytaj, co się stanie, jeśli inny podmiot zmodyfikuje go współbieżnie. Jeśli odpowiedź nie brzmi „nic”, odizoluj ten stan.

Najpierw szkielet. Wszystko, co pomaga na każdym późniejszym etapie (CI, testy, współdzielone typy), powstaje najpierw, po usunięciu martwego kodu. Utrzymuj małe commity służące jednemu celowi.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-foundational-thinking/SKILL.md</div>

<<< @/sources/skills/principle-foundational-thinking/SKILL.md {md}

</details>

Zobacz też: [Modeluj domenę](/principles/model-the-domain), [Rozdzielaj współdzielony stan przed szeregowaniem](/principles/separate-before-serializing-shared-state).
