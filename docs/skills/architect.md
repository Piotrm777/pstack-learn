---
title: "architect"
description: "Skill narzędziowy architect z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# architect

<span class="doc-tag">Skill narzędziowy · <code>architect</code></span>

<GuideBox>

**Po co jest ten skill.** Pozwala ustalić strukturę rozwiązania, zanim powstanie kod. Agent porównuje dwa różne projekty i uczestniczy w implementacji wybranego rozwiązania.

**Kiedy go użyć.** Przed nietrywialną pracą, w której zbyt wczesne pisanie kodu mogłoby utrwalić niewłaściwy podział systemu. Wywołaj go poleceniem `/architect` albo poproś: „Zaprojektuj to”.

**Co daje w praktyce.** Otrzymujesz projekt, w którym każdy element stanu ma jednego właściciela, każde zadanie wykonuje się w jeden sposób, a kod korzystający z modułów musi wiedzieć o nich jak najmniej.

</GuideBox>

## Tłumaczenie

**Opis:** Naszkicuj typy, sygnatury i strukturę modułów przed napisaniem kodu, a następnie nadal uczestnicz w pracy, gdy implementacja uzupełnia ten projekt. Używaj dla `/architect`, poleceń „zaprojektuj architekturę tego”, „zaprojektuj to” lub nietrywialnej pracy, w której natychmiastowe przejście do kodu utrwaliłoby niewłaściwą strukturę.

Przed napisaniem kodu prześledź każdy system, którego dotyczy zmiana, a następnie naszkicuj dwie różne postacie rozwiązania (typy, sygnatury, granice modułów) i wybierz tę, w której każdy element stanu ma jednego właściciela, każde zadanie ma jeden sposób wykonania, a kod wywołujący musi wiedzieć najmniej. Jeśli obejścia problemu się powtarzają, zaprojektuj rozwiązanie od nowa zamiast je łatać.

W przypadku dużego lub spornego projektu uruchom skill **arena** zamiast samodzielnie szkicować rozwiązanie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/architect/SKILL.md</div>

<<< @/sources/skills/architect/SKILL.md {md}

</details>

Zobacz też: [arena](/skills/arena), [Przemyśl projekt od nowa](/principles/redesign-from-first-principles).
