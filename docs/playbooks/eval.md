---
title: "Ewaluacja"
description: "Playbook Eval z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Ewaluacja

<span class="doc-tag">Playbook · <code>eval</code></span>

<GuideBox>

**Po co jest ten playbook.** Sprawdza w ślepym eksperymencie, czy zmiana w instrukcjach lub narzędziach rzeczywiście poprawia pracę agentów. Porównuje nowy wariant z niezmienioną wersją kontrolną.

**Kiedy go użyć.** Gdy zmieniasz skill, prompt lub sposób pracy agenta i chcesz wiedzieć, czy warto przyjąć tę zmianę. Przy czysto mechanicznych poprawkach pełną ewaluację można pominąć.

**Co daje w praktyce.** Kryteria oceny są ustalane przed rozpoczęciem testów. Badany agent nie wie, że uczestniczy w eksperymencie, a oceniający nie zna nazw modeli. Na końcu główny agent sam czyta wszystkie wyniki i rekomenduje przyjęcie, ograniczenie lub odrzucenie zmiany.

</GuideBox>

## Tłumaczenie

### Eval {#eval}

**Ty odpowiadasz za projekt eksperymentu. Planuj, zapewnij ślepą próbę, uruchom, podsumuj.** Dostosuj skalę projektu do zmiany: pomijaj pełne ewaluacje przy poprawkach mechanicznych i używaj tylko tych kontroli, które mogą zmienić decyzję o scaleniu.

**Bezwzględne zasady ślepej próby:**

- Nie używaj słów `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate` ani `arena` w żadnym katalogu, pliku ani prompcie, który widzi badany agent.
- Prompt dla badanego agenta wygląda jak naturalne polecenie użytkownika. Podaj cel, a nie informacje o samym eksperymencie.
- Nie dawaj wskazówek skłaniających do odtwarzania łańcucha instrukcji. Nie proś badanego agenta o wymienienie skilli, zasad ani plików, które zastosował. Poproś ogólnie o notatki projektowe i oceniaj przestrzeganie łańcucha instrukcji na podstawie struktury kodu, a nie deklaracji agenta.
- Oczyść nazwy katalogów i identyfikatory tekstowe z podpowiedzi. Używaj nazw przypominających projekty, jakie mógłby wybrać użytkownik.
- Nie mów badanemu agentowi, że istnieją inni badani agenci.
- Oceniający może wiedzieć, że ocenia, ale widzi wyniki wyłącznie pod neutralnymi etykietami, nigdy pod nazwą modelu.
- Porównywanie dwóch wariantów: jeden oceniający punktuje oba zestawy w jednym przebiegu na jednej skali, nie wiedząc, z którego zestawu pochodzi dany wynik. Przy ocenie parami zamień kolejność A/B w dwóch przebiegach (zmianę zwycięzcy wskutek kolejności licz jako remis), aby zniwelować wpływ kolejności, i sprawdź, czy zwycięskie odpowiedzi nie są po prostu dłuższe (stronniczość na rzecz rozwlekłości).

**Kroki:**

1. **Określ ramy i zarejestruj je z wyprzedzeniem.** Przed uruchomieniem zamroź warianty, zadania, kontrole oceniające, regułę wykluczania i próg przyjęcia zmiany. Zestaw wariant z niezmienioną grupą kontrolną na identycznych parach `(task, model)`. Dodaj zadanie kontroli negatywnej, gdy zmiana mogłaby uruchamiać się zbyt często lub niepotrzebnie rozbudowywać niepowiązaną pracę. Przy zmianach składających się z wielu części przeprowadź analizę ablacyjną (minimalny podzbiór lub pomijanie kolejno pojedynczych elementów), aby nieskuteczne fragmenty nie przeszły razem z resztą. Najpierw zdefiniuj deterministyczne kontrole zachowania; rubrykę z 3–6 kryteriami napisz tylko dla subiektywnych wymiarów, które musi ocenić oceniający, i nie udostępniaj ani kontroli, ani rubryki badanym agentom.
2. **Przygotuj oczyszczone środowiska.** Dla każdego badanego agenta osobny katalog roboczy z umieszczonym w nim wariantem. Umieść w nim cały kontekst, który miałoby naturalne zadanie: szkielet projektu i skille, które agent naturalnie by przeczytał.
3. **Napisz naturalne prompty.** Użyj tego, co wpisałby użytkownik. Nie ujawniaj, co jest mierzone. Raz przeprowadź pilotaż wersji bazowej, aby wykluczyć efekt sufitu lub podłogi przed zwiększeniem skali.
4. **Uruchom N równoległych badanych agentów** na różnych modelach zgodnie z fazą B skilla **arena**. Każdy pracuje we własnym oczyszczonym katalogu z tym samym promptem dla danej pary `(task, model)`. Uruchom `k >= 2` niezależnych prób na parę, gdy losowa zmienność mogłaby zmienić werdykt (podaj rozrzut lub `pass^k`, a różnice mieszczące się w szumie uznaj za nierozstrzygające). Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents. Agent, który tylko przydziela zadania, odpytuje o stan lub pakuje wyniki, działa na `claude-opus-5-5-medium-fast`.
5. **Najpierw oceń deterministycznie, potem uruchom jednego oceniającego w ślepej próbie**, korzystającego z modelu innego dostawcy niż twój, zgodnie z fazą C skilla **arena** (pomiń oceniającego, gdy o wyniku decydują kontrole deterministyczne). Oceniający widzi wyniki wyłącznie pod neutralnymi etykietami oraz rubrykę oceny subiektywnej. Nigdy nie widzi nazwy modelu.
6. **Zweryfikuj zgodność z warunkami eksperymentu i brak zanieczyszczenia danych na podstawie transkrypcji, a nie deklaracji agentów.** Przeczytaj lokalną transkrypcję każdego badanego agenta w katalogu `agent-transcripts/` aktywnego obszaru roboczego (tę ścieżkę podaje prompt systemowy). Nie wyszukuj plików wzorcem w `~/.cursor/projects/*/`. To przekracza granice obszarów roboczych i odczytuje prywatne czaty z niepowiązanych projektów. Potwierdź, że agent z grupy badanej otworzył wariant, a agent z grupy kontrolnej nigdy nie czytał innych wariantów, historii Git ani innych uruchomień. Oceniaj przestrzeganie łańcucha instrukcji na podstawie rzeczywiście przeczytanych plików i struktury wyniku, nigdy na podstawie deklaracji agenta. Gdy wystąpią przerwania prób lub niezgodność z warunkami eksperymentu, podaj łączne wyniki dla wszystkich przypisanych uruchomień (analiza zgodna z zaplanowanym przydziałem, intention-to-treat), zanim przedstawisz jakikolwiek wycinek obejmujący tylko uruchomienia zgodne z protokołem.
7. **Sam przeczytaj każdy wynik każdego badanego agenta** od początku do końca. Porównaj go z werdyktem oceniającego. Niezgodność oznacza, że któryś model jest stronniczy albo rubryka jest niejednoznaczna. Gdy jakość wyniku dotyczy tekstu czytanego przez człowieka lub oceny, dołącz zaślepione pary wersji bazowej i wariantu, aby operator mógł bezpośrednio ocenić jakość. Sformułuj wnioski.

**Odpowiedź:** badany wariant, kontrole i rubryka, notatki o każdym badanym agencie, werdykt oceniającego (jeśli go uruchomiono), zaślepione pary (gdy liczy się tekst lub ocena), twoje podsumowanie oraz rekomendacja, czy przyjąć, ograniczyć czy odrzucić wariant.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/eval.md</div>

<<< @/sources/skills/poteto-mode/playbooks/eval.md {md}

</details>

Zobacz też: [Wyjaśnij liczbę](/principles/explain-the-number), [Tworzenie skilla](/playbooks/authoring-a-skill).
