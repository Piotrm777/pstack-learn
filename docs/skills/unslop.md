---
title: "unslop"
description: "Skill narzędziowy unslop z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# unslop

<span class="doc-tag">Skill narzędziowy · <code>unslop</code></span>

<GuideBox>

**Po co jest ten skill.** Usuwa z tekstu charakterystyczne, powtarzalne wzorce pisania przez AI, zachowując znaczenie i zamierzony ton.

**Kiedy go użyć.** Podczas redagowania dokumentacji, opisów PR, komunikatów commitów lub innych tekstów. Korzystają z niego również inne skille, na przykład `technical-writing` i `automate-me`.

**Co daje w praktyce.** Tekst staje się konkretny i bezpośredni. Numery reguł są stałe, dlatego inne skille mogą się na nie powoływać mimo przerw w numeracji.

</GuideBox>

## Tłumaczenie

**Opis:** Usuń z dowolnego tekstu oznaki pisania przez AI.

Zredaguj tekst, aby usunąć wzorce typowe dla AI. Wyszukaj poniższe wzorce, a następnie przepisz tekst. Zachowaj znaczenie i dopasuj tekst do zamierzonego tonu.

Numery reguł są stałymi identyfikatorami, na które powołują się inne skille. Po usuniętej regule pozostaje luka w numeracji.

3. Nie dodawaj na końcu zdań fraz z angielską końcówką „-ing”, które nie wnoszą żadnego faktu („highlighting...”, „ensuring...”).
5. Nie używaj nieprecyzyjnych powołań na źródła („eksperci uważają”). Wskaż źródło albo usuń takie stwierdzenie.
7. Nie używaj słownictwa typowego dla AI: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Pisz „jest” lub „ma”, a nie „służy jako”, „stanowi”, „może poszczycić się”, „wyróżnia się”.
9. Nie używaj konstrukcji „nie tylko X, ale i Y”. Wyraź sedno.
10. Nie układaj na siłę myśli w trójki.
11. Jedna nazwa dla jednej rzeczy. Powtarzaj ją.
12. Nie używaj konstrukcji „od X do Y”, chyba że X i Y leżą na rzeczywistej skali.
13. Nie używaj długich pauz, półpauz ani łączników w roli myślników, a także nie zastępuj ich nawiasami. Użyj kropki lub przecinka.
14. Dwukropek stawia się przed listą lub przykładem, nigdy w środku zdania jako łącznik.
15. Nie pogrubiaj każdej nazwy własnej ani każdego skrótu.
16. Nie używaj pogrubionej etykiety z dwukropkiem, która powtarza treść wiersza („**Wydajność:** Wydajność się poprawiła...”). Pogrubione wprowadzenie zakończone kropką, które dodaje nowy szczegół, jest dopuszczalne.
17. W nagłówkach pisz wielką literą tylko pierwsze słowo i nazwy własne.
18. Nie używaj ozdobnych emoji.
19. Używaj prostych cudzysłowów.
20. Nie używaj zwrotów typowych dla chatbotów („Mam nadzieję, że to pomoże!”, „Daj znać, jeśli...”).
22. Nie zaczynaj od pochwał ani wyrażania zgody. Odpowiadaj bezpośrednio.
23. Usuwaj wypełniacze. „W celu zrobienia” zamień na „aby”. Usuń „warto zauważyć, że”.
24. Używaj najwyżej jednego złagodzenia wypowiedzi: „może”.
25. Nie pisz ogólnych podsumowań. Podawaj konkretne plany lub fakty.
26. Nie używaj abstrakcyjnych rzeczowników metaforycznych: podłoże, klin, wektor, węzeł powiązań, prymityw, uprząż, powierzchnia, rusztowanie, paradygmat, mechanizm zapadkowy, gwiazda przewodnia, koło zamachowe. Użyj konkretnego słowa.
27. Mów, co dana rzecz robi, a nie jakie wywołuje wrażenie. Podaj mechanizm lub liczbę. Usuń zdanie, które mogłoby bez zmian wystąpić w dokumentacji innego projektu.
28. Jedna myśl na zdanie. Podziel zdanie, które czytelnik musi przeczytać ponownie.
29. Używaj strony czynnej. Wskazuj wykonawcę, chyba że jest nieznany lub nie ma znaczenia.
30. Usuwaj przysłówki albo użyj mocniejszego czasownika. Podaj liczbę.
31. Używaj prostego słowa: „używać”, a nie „wykorzystywać” ani „zaprzęgać”.
32. Nie używaj metafor, aforyzmów, personifikacji kodu ani czasowników w znaczeniu przenośnym, jeśli istnieje dosłowne określenie.
33. Pisz pełne zdania z rodzajnikami i czasownikami. Rozpisuj strzałki i skróty słowami.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/unslop/SKILL.md</div>

<<< @/sources/skills/unslop/SKILL.md {md}

</details>
