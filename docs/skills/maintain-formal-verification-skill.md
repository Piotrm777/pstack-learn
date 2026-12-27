---
title: "maintain-formal-verification-skill"
description: "Skill narzędziowy maintain-formal-verification-skill z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# maintain-formal-verification-skill

<span class="doc-tag">Skill narzędziowy · <code>maintain-formal-verification-skill</code></span>

<GuideBox>

**Po co jest ten skill.** Przywraca zgodność weryfikacji formalnej z kodem po zmianach, przy których nie zaktualizowano modelu ani kontroli.

**Kiedy go użyć.** Po scaleniach, refaktoryzacjach lub innych zmianach kodu objętego weryfikacją formalną oraz gdy chcesz sprawdzić, czy model nadal opisuje rzeczywisty kod. Wywołaj go poleceniem `/maintain-formal-verification-skill`.

**Co daje w praktyce.** Dla każdej kontroli otrzymujesz jednoznaczny wynik. Agent odróżnia nieaktualną weryfikację od błędu w kodzie i pokazuje, że zaktualizowana kontrola nadal potrafi wykryć naruszenie.

</GuideBox>

## Tłumaczenie

**Opis:** Przywróć zgodność weryfikacji formalnej projektu z kodem po zmianach kodu: znajdź commity, które dotyczyły weryfikowanego kodu, zaktualizuj model, środowisko weryfikacyjne lub właściwości tak, aby opisywały obecny kod, uruchom ponownie kontrole i powiedz, czy każde niepowodzenie jest rozbieżnością weryfikacji, czy błędem w kodzie. Używaj dla `/maintain-formal-verification-skill`, „czy model nadal jest wierny kodowi” lub po scaleniach i refaktoryzacjach, które dotyczyły weryfikowanego kodu bez jego ponownego sprawdzenia.

Kontrola formalna dowodzi właściwości tego, co opisuje. Gdy kod się zmienia, a weryfikacja nie, kontrola może nadal przechodzić, mimo że opisuje kod, który już nie istnieje. Taki pozytywny wynik jest niebezpiecznym przypadkiem, ponieważ wygląda jak dowód. Ten skill jest pętlą utrzymania skilla weryfikacyjnego wygenerowanego przez `/create-formal-verification-skill` lub dowolnego lokalnego dla projektu skilla, który uruchamia narzędzie do weryfikacji modeli, narzędzie dowodzące lub weryfikator na poziomie kodu dla wskazanego kodu. Lokalny dla projektu skill obsługuje zmianę, którą agent wprowadza podczas korzystania z tego skilla. Ten skill obsługuje zmiany, które go pominęły: scalenia, edycje wykonane bez skilla i rozbieżności narastające w wielu commitach.

### Wyniki {#outcomes}

Przypisz każdej kontroli jeden wynik i powiedz, który:

- **in sync**: żadna zmiana od ostatniej synchronizacji nie zmienia tego, co opisuje kontrola, a kontrola przechodzi.
- **updated**: kod się zmienił, weryfikacja opisuje teraz nowy kod, a kontrola przechodzi.
- **bug**: weryfikacja opisuje obecny kod, a kod narusza właściwość. Jest to ustalenie dotyczące kodu. Nie jest to rozbieżność.
- **blocked**: nie udało się przywrócić zgodności kontroli lub nie udało się jej uruchomić. Powiedz dokładnie dlaczego.

Kontrola może być jednocześnie zaktualizowana i wykazywać błąd: aktualizacja sprawia, że weryfikacja ponownie opisuje kod, a następnie właściwość okazuje się w nim naruszona.

### Zakres edycji {#edit-scope}

Edytuj tylko weryfikację: modele, środowiska weryfikacyjne, pliki właściwości i sam skill weryfikacyjny. Nigdy nie edytuj kodu produktu podczas uruchomienia, chyba że użytkownik cię o to poprosi. Gdy właściwość jest naruszona w obecnym kodzie, nie osłabiaj właściwości ani modelu, aby kontrola przeszła. Zgłoś niepowodzenie.

### Przebieg {#pass}

1. **Znajdź kontrole.** Skill weryfikacyjny nie ma stałej nazwy, więc znajdź go po tym, co robi: jest to skill projektu, który uruchamia narzędzie do weryfikacji modeli, narzędzie dowodzące lub inny weryfikator dla wskazanego kodu. Przeczytaj każdy znaleziony skill albo ten, który wskazał użytkownik. Dla każdej kontroli zbierz właściwość, kod, który obejmuje, ograniczenia i założenia, polecenie, które ją uruchamia, oraz commit, w którym ostatnio potwierdzono, że opisuje kod. Jeśli nie istnieje żaden skill weryfikacyjny, zatrzymaj się i wskaż `/create-formal-verification-skill`. Jeśli skill nie zapisuje commita synchronizacji, użyj ostatniego commita, który zmienił pliki weryfikacji, i napisz, że tak zrobiono.

2. **Uruchom w obecnym stanie.** Uruchom każdą kontrolę raz, zanim cokolwiek zmienisz, i zapisz wynik. Pozytywny wynik na tym etapie nie mówi, że kod jest poprawny. Mówi, że stary opis nadal zachodzi. Niepowodzenie na tym etapie może być rozbieżnością lub błędem. Nie rozstrzygaj, czym jest, przed krokiem 5.

3. **Przeczytaj każdą zmianę objętego kodu.** Porównaj objęte pliki między commitem synchronizacji a bieżącym commitem i przeczytaj komunikat każdego commita. Szukaj też kodu, który został przeniesiony: objęta funkcja, której zmieniono nazwę, którą podzielono lub przeniesiono do innego pliku, nadal jest objętym kodem. Szukaj też nowego kodu, który dotyczy stanu chronionego przez kontrolę, na przykład nowej funkcji zapisującej te same pola. Dla każdej zmiany zdecyduj, do której z poniższych kategorii należy:
   - **Brak wpływu.** Zmiana nie zmienia niczego, co opisuje weryfikacja, na przykład formatowanie, komentarze lub ścieżki kodu, których weryfikacja nie obejmuje. Sprawdź to względem modelu lub środowiska weryfikacyjnego, a nie względem komunikatu commita.
   - **Weryfikacja nie opisuje już kodu.** Krok, który był jednym niepodzielnym działaniem, jest teraz dwoma, dodano lub usunięto rozgałęzienie, przeniesiono kontrolę, nowa ścieżka dociera do chronionego stanu albo wartość ma teraz inny zakres. Model lub środowisko weryfikacyjne muszą się zmienić.
   - **Obietnica zmieniła się celowo.** Zmiana zmienia to, co obiecuje kod, a dowody w zmianie wskazują, że jest to zamierzone: komentarz dokumentacyjny, testy, dziennik zmian lub komunikat commita. Właściwość musi się zmienić i musisz przytoczyć te dowody.
   - **Obietnica może być złamana.** Kod się zmienił i żadne dowody nie wskazują, że zmieniła się obietnica. Traktuj wynikające z tego niepowodzenie jako możliwy błąd.

4. **Aktualizuj na podstawie kodu, a nie wyniku.** Zmień model lub środowisko weryfikacyjne tak, aby każda zmieniona część ponownie wskazywała kod, który osoba przeprowadzająca przegląd może otworzyć, i zachowaj jeden niepodzielny krok w kodzie jako jeden krok w weryfikacji. Napisz aktualizację na podstawie kodu przed ponownym uruchomieniem i nie kształtuj jej według tego, co sprawia, że kontrola przechodzi. Zmieniaj właściwość tylko wtedy, gdy obietnica zmieniła się celowo. Zapisz stare brzmienie, nowe brzmienie i dowody. Zachowaj ograniczenia, chyba że zmiana sprawia, że są błędne. Jeśli musisz zmniejszyć ograniczenie, napisz o tym w raporcie.

5. **Uruchom ponownie i oceń każdy wynik.**
   - **Pozytywny:** kontrola może teraz przechodzić na opisie, który utracił zdolność wykrywania błędów. Zepsuj nowy kod w sposób, przed którym chroni właściwość, na przykład usuwając nową kontrolę lub zmieniając kolejność nowego kroku, i potwierdź, że kontrola to wykrywa. Następnie odrzuć tę psującą zmianę.
   - **Negatywny:** odtwórz kontrprzykład na rzeczywistym kodzie, krok po kroku. Jeśli któryś krok nie może wystąpić w kodzie, weryfikacja jest błędna. Napraw weryfikację i powiedz, co było błędne. Jeśli każdy krok może wystąpić, jest to błąd. Wskaż commit, który go wprowadził, przedstaw kontrprzykład jako sekwencję kroków słowami samego kodu i opisz szkodę w jednym zdaniu. Jeśli tani test lub sposób odtworzenia błędu na rzeczywistym kodzie pokazuje błąd, dodaj go do raportu jako dowód. Nie zatwierdzaj go commitem w kodzie produktu.

6. **Zaktualizuj skill weryfikacyjny.** Zaktualizuj kod objęty każdą kontrolą, polecenia, ograniczenia, założenia i commit synchronizacji. Ustaw commit synchronizacji na commit, który sprawdzono. Nie przesuwaj commita synchronizacji dla zablokowanej kontroli i napisz o tym w raporcie. Następnie wykonaj raz skill weryfikacyjny tak, jak zrobiłby to następny agent, aby wiedzieć, że jego kroki nadal działają.

### Raport {#report}

Dla każdej kontroli powiedz użytkownikowi:

- jaki jest wynik i które commity przeczytano;
- co zmieniło się w weryfikacji i dlaczego, z krótkim uzasadnieniem każdej zmiany: kod zmienił postać albo obietnica zmieniła się celowo (wraz z dowodami);
- jaki jest wynik ponownego uruchomienia i jakiego uszkodzenia użyto, aby pokazać, że zaktualizowana kontrola nadal może zakończyć się niepowodzeniem;
- każdy błąd, prostymi słowami: kontrprzykład jako kroki słowami kodu, szkodę i commit, który go wprowadził;
- czego weryfikacja nadal nie obejmuje, w tym nowy kod, który powinna obejmować, a nie obejmuje.

Powiedz wprost, które niepowodzenia były rozbieżnościami weryfikacji, a które błędami w kodzie. W przypadku kontroli, która przeszła przed aktualizacją, a po niej kończy się niepowodzeniem, powiedz, że poprzedni pozytywny wynik dotyczył nieaktualnego opisu.

Umieść aktualizacje weryfikacji w osobnej zmianie, oddzielonej od wszelkich poprawek produktu.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/maintain-formal-verification-skill/SKILL.md</div>

<<< @/sources/skills/maintain-formal-verification-skill/SKILL.md {md}

</details>
