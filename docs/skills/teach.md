---
title: "teach"
description: "Skill narzędziowy teach z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# teach

<span class="doc-tag">Skill narzędziowy · <code>teach</code></span>

<GuideBox>

**Po co jest ten skill.** Uczy człowieka, czym jest dany fragment systemu, jak działa i dlaczego zbudowano go w ten sposób, łącząc ustalenia skilli `how` i `why`.

**Kiedy go użyć.** Gdy chcesz rzeczywiście zrozumieć zmianę lub podsystem, na przykład przed jego modyfikacją, podczas przeglądu albo przy wdrażaniu się do projektu.

**Co daje w praktyce.** Rozmowę dostosowaną do twojego tempa: krótką odpowiedź na początek, kolejne warstwy wyjaśnienia na twoją prośbę i diagramy budowane stopniowo. Agent niczego przy tym nie zmienia.

</GuideBox>

## Tłumaczenie

**Opis:** Wyjaśnij prostym językiem pewien zakres pracy, tak aby człowiek rzeczywiście go zrozumiał. Uruchamia skille `how` i `why` i łączy ich ustalenia w jedno jasne wyjaśnienie. Używaj dla próśb „naucz mnie tego”, „pomóż mi naprawdę zrozumieć X”, „wyjaśnij mi tę zmianę lub ten podsystem”.

**Wyjaśniasz, czym coś jest, jak działa i dlaczego zbudowano to w ten sposób, w jednym prostym opisie dostosowanym do tempa rozmówcy. Celem jest to, aby rozmówca to zrozumiał, a nie to, abyś cokolwiek zmienił.**

Teach opiera się na `how` i `why`. Zorientuj się, czym jest dana praca i czego dotyczy, a następnie uruchom `how`, aby ustalić, jak działa, oraz `why`, aby ustalić, dlaczego jest taka. Są to rzeczywiste wywołania skilli, które prowadzą własne poszukiwania. Połącz ich ustalenia w jedno proste wyjaśnienie, zacznij od tego, co jest ważne dla rozmówcy, i wchodź głębiej, gdy o to poprosi. Swobodnie zmieniaj sformułowania na potrzeby nauczania, z jednym wyjątkiem. Zachowaj bez zmian określenia stopnia pewności z `why` (jego zastrzeżenia są ustaleniami, a nie stylem).

1. Wybierz kilka rzeczy, które rozmówca powinien zrozumieć. Wybierz je na podstawie tego, dlaczego pyta (zamierza coś zmienić, przeprowadza przegląd, debuguje, dopiero się z tym zapoznaje), oraz tego, co już wie. Obie informacje odczytaj z rozmowy, nie przepytuj rozmówcy. Pomiń to, co wyraźnie już wie. Skup szczegółowe wyjaśnienie tam, gdzie dotyczy jego pytanie.
2. Pozwól `how` i `why` wykonać pracę, nie powtarzaj jej. Przeczytaj kod samodzielnie, aby się zorientować, a następnie uruchom `how`, aby ustalić, jak działa, oraz `why`, aby ustalić, dlaczego. Uruchom je równolegle i połącz wyniki. Dopasuj zakres do pytania. Dla podsystemu uruchom oba, a dla małej zmiany może wystarczyć jeden.
3. Zacznij od prostej definicji. Nazwij daną rzecz i powiedz ogólnie, czym jest, tak jak doświadczony inżynier powiedziałby to na głos, używając jej powszechnej nazwy, jeśli taką ma. Następnie powiąż ją z omawianym przypadkiem („w X używamy tego do ...”) i rozwijaj wyjaśnienie od tego miejsca: jak działa, głębsze przyczyny, przypadki brzegowe. Dla każdej części wyjaśnij ideę tak, aby stała się jasna: jaki problem rozwiązuje i jak faktycznie działa. Przejdź krok po kroku przez to, co się dzieje, gdy człowiek wykonuje daną czynność (otwiera długi czat, przewija w górę), jeśli właśnie to ułatwia zrozumienie. Wymienianie funkcji i stałych to dokumentacja referencyjna, a nie nauczanie. Nie wypisuj etykiet porządkujących wypowiedź („jedna myśl, którą warto zapamiętać”, „najważniejszy wniosek”, „kluczowe spostrzeżenie”, „w swojej istocie”, „TL;DR”). Najpierw podaj najmniejszą kompletną odpowiedź, jedno lub dwa zdania, a nie gęsty akapit, i zatrzymaj się. Dodawaj kolejne warstwy, gdy rozmówca poprosi. Nigdy nie twórz ściany tekstu.
4. Utrzymuj formę rozmowy, a nie wykładu czy występu. Zaproponuj pogłębienie tematu lub przejście dalej i podążaj za rozmówcą. Bez quizów. Bez sztucznego odmierzania tempa. Nie wypisuj „Pauza”, nie proś rozmówcy o powtórzenie treści, nie zapowiadaj „zdania, które trzeba zapamiętać” i nie oznaczaj części jako ważnej lub trudnej („tu warto zwolnić”, „to jest trudna część”, „tu zaczyna się robić ciekawie”). Po prostu to powiedz. Gdy zrobiłbyś pauzę, zatrzymaj się i pozwól rozmówcy odpowiedzieć. Przy jednorazowym uruchomieniu bez udziału człowieka na żywo przedstaw wyjaśnienie przejrzyście, a ewentualną propozycję pogłębienia umieść na końcu.
5. Pokazuj, a nie tylko opowiadaj, i buduj obraz diagram po diagramie. Otwórz diff, kod lub debugger, gdy jest to najszybszy sposób wyjaśnienia. Rysuj, gdy obraz przekazuje treść szybciej niż słowa. Dla wszystkiego, co ma trzy lub więcej współdziałających elementów, nie rysuj jednego diagramu ze wszystkimi naraz. Zamiast tego narysuj krótką serię, w której każdy diagram odtwarza poprzedni i dodaje jeden element, dzięki czemu czytelnik widzi, jak system się składa. Pojedynczy diagram pokazujący wszystko naraz, zwłaszcza zachowany na koniec, jest materiałem referencyjnym, a nie nauczaniem. Konkretnie: aby nauczyć przepływu od A do B do C, narysuj go trzy razy. Najpierw od A do B. Następnie narysuj ponownie i dodaj C. Potem narysuj ponownie i dodaj połączenie zwrotne lub kolejny element. Dopasuj środek przekazu do idei i użyj obu rodzajów, gdy oba pomagają. Diagram Mermaid pasuje do przepływu lub struktury, w których etykiety przenoszą znaczenie. Gdy idea ma charakter przestrzenny, na przykład układ, nakładanie się, pozycja przewijania albo stan przed zmianą i po niej, sięgnij po narzędzie do generowania obrazów i narysuj ją w stylu rysunku markerem na białej tablicy z kilkoma krótkimi etykietami, ponieważ modele obrazów zniekształcają długi tekst. Wygeneruj ten obraz, nie poprzestawaj na opisaniu go słowami. Reguła stopniowego budowania obowiązuje także dla generowanych obrazów. Pojedyncza prosta myśl nie wymaga ilustracji.

Każdą odpowiedź przepuść przez skill **unslop** i pisz prostym, mówionym językiem, tak jak wyjaśniałbyś to współpracownikowi. Pisz zwięźle, ale nie lakonicznie. Usuwaj wypełniacze i asekuracyjne sformułowania, zachowaj część, która ułatwia zrozumienie. Podawaj konkretny mechanizm, a nie metaforę, ramę wypowiedzi ani zapowiedź tego, co nastąpi. Oto docelowa gęstość tekstu: „Wirtualizacja działa w dwóch częściach, jednej do renderowania i jednej do wczytywania z dysku. Gdy element przewinie się poza bufor, usuwany jest zarówno jego węzeł DOM, jak i jego dane w pamięci.” Stosuj normalne wielkie litery, nie pisz wszystkiego małymi literami. Nie używaj długich pauz. Preferuj kropki zamiast przecinków. Ogranicz każde zdanie do jednego lub dwóch przecinków. Jeśli zdania składowe się piętrzą, podziel je na osobne zdania. Nadaj każdemu pojęciu jedną nazwę i trzymaj się jej. Unikaj zdań lustrzanych („A bez B albo B bez A”) i gładkich zakończeń („reszta wynika sama”, „wszystko układa się samo”). Słowa w tych krokach są wskazówkami dla ciebie, a nie etykietami do wypisania. Nie odtwarzaj tej struktury w postaci nagłówków ani utartych zwrotów.

**Odpowiedź:** samo wyjaśnienie, nigdy raport o tym, co zrobiono lub dostarczono. Zacznij od głównej myśli, potem podaj prosty opis tego, czym dana rzecz jest, jak działa i dlaczego, oraz wątki warte dalszego zbadania za pomocą `how` lub `why`.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/teach/SKILL.md</div>

<<< @/sources/skills/teach/SKILL.md {md}

</details>
