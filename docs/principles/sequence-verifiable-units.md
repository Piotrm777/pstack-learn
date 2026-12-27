---
title: "Dziel pracę na sprawdzalne części"
description: "Zasada Sequence work into verifiable units z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Dziel pracę na sprawdzalne części

<span class="doc-tag">Zasada · <code>principle-sequence-verifiable-units</code></span>

<GuideBox>

**Po co jest ta zasada.** Dzieli większą pracę na małe kroki, po których można jednoznacznie stwierdzić, czy wszystko działa. Kolejność commitów pomaga też recenzentowi zrozumieć zmianę.

**Kiedy jej użyć.** Przy migracjach, seriach podobnych zmian oraz planowaniu podziału na commity i PR.

**Co daje w praktyce.** Przy naprawie błędu pierwszy commit zawiera test, który kończy się niepowodzeniem, a drugi poprawkę, po której test przechodzi. Jeśli któryś krok się nie powiedzie, wiadomo dokładnie, która zmiana spowodowała problem.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj do pracy wieloetapowej (masowe zmiany, migracje, serie podobnych edycji) oraz do sposobu układania commitów i PR w stosy. Podziel pracę na małe części, z których każda kończy się stanem możliwym do zweryfikowania, sprawdzaj każdą przed następną i ustal kolejność dostarczania tak, aby sama sekwencja potwierdzała poprawność przed recenzentem.

### Sequence work into verifiable units — dziel pracę na sprawdzalne części {#sequence-work-into-verifiable-units}

Uporządkuj pracę w małe części, z których każda kończy się stanem, który możesz sprawdzić, i nie przechodź dalej, dopóki bieżąca część nie przejdzie kontroli.

Przy masowej zmianie, migracji lub serii podobnych edycji każda część ma określone ramy: znany dobry stan, jedna zmiana, uruchomienie kontroli, przejście dalej. Uruchamiaj kontrolę dla każdej części nawet wtedy, gdy edycje wykonuje narzędzie.

Dostarczaj w kolejności, która udowadnia poprawność pracy: najpierw test zakończony niepowodzeniem, potem poprawka. Usunięcie zbędnych elementów przed zmianą struktury. Pomiar bazowy przed wprowadzeniem zmiany. Każdy commit jest scalany samodzielnie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-sequence-verifiable-units/SKILL.md</div>

<<< @/sources/skills/principle-sequence-verifiable-units/SKILL.md {md}

</details>

Zobacz też: [Naprawa błędu](/playbooks/bug-fix), [Plan wieloetapowy](/playbooks/multi-phase-plan).
