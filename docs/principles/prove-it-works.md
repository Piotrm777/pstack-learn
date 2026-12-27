---
title: "Udowodnij, że działa"
description: "Zasada Prove It Works z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Udowodnij, że działa

<span class="doc-tag">Zasada · <code>principle-prove-it-works</code></span>

<GuideBox>

**Po co jest ta zasada.** Wymaga bezpośredniego dowodu, że zadanie zostało wykonane. Deklaracja agenta, czas zapisu pliku czy sama kompilacja nie wystarczą.

**Kiedy jej użyć.** Po zakończeniu każdego zadania, zanim agent uzna je za ukończone.

**Co daje w praktyce.** Po dodaniu przycisku eksportu agent klika go w uruchomionej aplikacji i sprawdza pobrany plik. Jeśli kontrola się nie powiedzie, najpierw sprawdza, czy sam sposób sprawdzania był prawidłowy.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj po zakończeniu zadania, zanim ogłosisz je za ukończone. Weryfikuj na rzeczywistym artefakcie (uruchom funkcję, odczytaj faktyczną wartość, sprawdź diff), a nie na zamienniku, deklaracji wykonawcy ani stwierdzeniu „kod się kompiluje”.

### Prove It Works — udowodnij, że działa {#prove-it-works}

Weryfikuj każdy wynik, sprawdzając bezpośrednio rzeczywisty obiekt: uruchom funkcję, odczytaj faktyczną wartość, sprawdź diff. Zamienniki (czasy modyfikacji plików, deklaracje wykonawców, wyniki z pamięci podręcznej, „kod się kompiluje”) się nie liczą. Gdy kontrola zakończy się niepowodzeniem, najpierw podejrzewaj metodę obserwacji, a dopiero potem system.

Automatyzuj kontrolę skryptem, gdy możesz. Deterministyczny skrypt, który ponownie wykonuje porównanie, jest lepszy niż jednorazowe sprawdzenie. Przechowuj jego wynik tam, gdzie człowiek może go zobaczyć, i zatwierdzaj go commitem tylko wtedy, gdy ślad kontroli musi być później możliwy do skontrolowania.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-prove-it-works/SKILL.md</div>

<<< @/sources/skills/principle-prove-it-works/SKILL.md {md}

</details>

Zobacz też: [Zbuduj narzędzie](/principles/build-the-lever), [Testuj zachowanie, nie implementację](/principles/test-behavior-not-implementation).
