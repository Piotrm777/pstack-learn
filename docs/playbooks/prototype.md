---
title: "Prototyp"
description: "Playbook Prototype z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Prototyp

<span class="doc-tag">Playbook · <code>prototype</code></span>

<GuideBox>

**Po co jest ten playbook.** Pozwala szybko i tanio rozstrzygnąć decyzję projektową na jednorazowym prototypie. Kod prototypu nie jest przeznaczony do wdrożenia.

**Kiedy go użyć.** Gdy nie wiadomo, który układ ekranu, sposób interakcji lub wariant działania będzie najlepszy, a odpowiedź można uzyskać, uruchamiając prosty przykład.

**Co daje w praktyce.** Agent buduje kilka wariantów w odizolowanym katalogu i umieszcza je pod jednym przełącznikiem. Pokazuje je użytkownikowi wraz z rekomendacją, a właściwą implementację przekazuje do playbooka nowej funkcji.

</GuideBox>

## Tłumaczenie

### Prototype {#prototype}

**Ty odpowiadasz za decyzję projektową, a nie za kod. Prototyp jest narzędziem jednorazowym. Właściwa implementacja przebiega zgodnie z playbookiem Feature.**

To jedyny playbook, w którym odwracają się reguła „najmniejszej zmiany” z Laziness Protocol i wymagania dotyczące weryfikacji. Szybkość jest ważniejsza niż dopracowanie, jakość kodu nie ma znaczenia, nie ma planowania. Rzetelność polega na tanim wyborze właściwego projektu. Proponuj warianty, o które użytkownik nie prosił, odrzucaj jedno podejście i próbuj innego.

1. Określ decyzję, dla której powstaje prototyp: który układ, która interakcja, która gęstość informacji, a w przypadku wyboru wymagającego eksperymentu — które zachowanie, które czasy działania lub które podejście. Brak decyzji oznacza brak prototypu. Skieruj pracę do playbooka Feature.
2. Gdy przestrzeń projektowa jest otwarta, zbierz materiały odniesienia. Wyszukaj istniejące rozwiązania, podsumuj w formie tablicy inspiracji motywy, palety i układy, a przed rozpoczęciem budowy pozwól użytkownikowi wybrać kierunki. Pomiń ten krok, gdy kierunek jest ustalony.
3. Buduj jednorazowy prototyp w odizolowanym katalogu roboczym, oddzielonym od produkcyjnego kodu źródłowego. Przy decyzji wizualnej użyj czystego HTML/CSS/JS lub najlżejszego zestawu technologii, który pokaże pomysł, zależności z CDN oraz serwera deweloperskiego z automatycznym przeładowywaniem. Przy decyzji dotyczącej zachowania lub czasu działania użyj najmniejszego skryptu, który sprawdza dane pytanie. Bez produkcyjnego frameworka, bez testów, bez abstrakcji.
4. Porównując alternatywy, zbuduj je pod jednym przełącznikiem (przyciski lub naciśnięcie klawisza) i opisz każdy wariant. To tania realizacja skilla zasady **exhaust-the-design-space**.
5. Zweryfikuj w odpowiednim interfejsie. Przy decyzji wizualnej wykonaj zrzut ekranu każdego wariantu za pomocą skilla sterującego i przeprowadź interakcję. Przy decyzji dotyczącej zachowania lub czasu działania obserwuj to, o czym decydujesz, zapisując czasy w logach, wypisując wynik lub śledząc renderowanie. Testem jest tutaj obserwacja, a nie asercja.
6. Przedstaw alternatywy, kompromisy i rekomendację. Wynikiem jest decyzja oraz jednorazowy artefakt, a nie kod nadający się do dostarczenia. Wybrany kierunek przekaż do **Feature** (lub do `architect`, aby określić strukturę) w celu właściwej implementacji.

**Odpowiedź:** zbadane warianty, dowody (zrzuty ekranu przy decyzji wizualnej, zaobserwowany wynik lub czas działania przy decyzji dotyczącej zachowania), kompromisy, twoja rekomendacja i ścieżka do katalogu roboczego. Napisz wprost, że prototyp jest jednorazowy.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/prototype.md</div>

<<< @/sources/skills/poteto-mode/playbooks/prototype.md {md}

</details>

Zobacz też: [Zbadaj różne warianty projektu](/principles/exhaust-the-design-space), [Nowa funkcja](/playbooks/feature).
