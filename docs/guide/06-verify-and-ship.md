---
title: "Weryfikacja i dostarczanie zmian"
description: "Weryfikacja i dostarczanie zmian"
---

# Weryfikacja i dostarczanie zmian

<GuideBox>

**Po co jest.** Wyjaśnia, jak udowodnić działanie zmiany w prawdziwej aplikacji, sprawdzić pomiary, a następnie otworzyć PR i doprowadzić go do scalenia.

**Kiedy użyć.** Przy ustalaniu warunku zakończenia zadania, tworzeniu narzędzi weryfikacyjnych dla projektu oraz przygotowywaniu i scalaniu PR.

**Co daje w praktyce.** Agent sam przeprowadza powtarzalne kontrole i przedstawia artefakty, które możesz obejrzeć. Nie musisz ręcznie sprawdzać każdego wyniku, a scalanie opiera się na niezależnej weryfikacji.


**Dlaczego i jaki jest koszt.** Konkretny szablon pakietu dowodowego, test własnościowy i bramkę CI dla dużych PR znajdziesz w [Przegląd dowodów zamiast przeglądu kodu](/quality/evidence-review#sciezka-4-przeglad-dowodow).

</GuideBox>

## Tłumaczenie

„Kod się kompiluje” nie jest dowodem. [Zasada Prove It Works](/principles/prove-it-works) wymaga od agenta sprawdzenia rzeczywistego artefaktu przed zgłoszeniem sukcesu, a twoim zadaniem jest sprawić, by „rzeczywisty artefakt” dało się sprawdzić. Ta strona opisuje określanie warunku zakończenia, sprawdzanie zmierzonej liczby, generowanie skilla weryfikacyjnego dla aplikacji, formalną weryfikację właściwości, do której testy rzadko docierają, otwieranie PR i doprowadzanie go do scalenia.

Weryfikacja jest najwolniejszym krokiem większości prac agentów, ponieważ zwykle to na tym kroku czeka się na człowieka. Spraw, aby agent mógł ją wykonać, a przestaniesz być wąskim gardłem. Pomiń ją, a uruchomienie większej liczby agentów da ci tylko więcej niesprawdzonej pracy do przeglądu.

![Prototyp samolotu przelatuje prawdziwą trasę testową, kobieta mierzy czas stoperem, a roboty filmują próbę i wypełniają listę kontrolną; terminal pokazuje verify: pass, evidence: captured.](/guide-images/verification.jpg)

### Określ warunek zakończenia z góry {#state-the-finish-condition-up-front}

Umieść w pierwszym prompcie informację, co oznacza zakończenie, używając dowolnych pasujących słów:

```text
/poteto-mode add json output to this command. text output stays byte-identical, the json parses, both run against the sample project. show me the evidence.
```

Teraz agent ma trzy kontrole, które może przeprowadzić, a nie nieokreślone oczekiwanie do spełnienia. Gdy otrzymasz odpowiedź, powinna zawierać dokładne polecenia i ich wyniki. Jeśli nie udało się przeprowadzić kontroli, dobra odpowiedź mówi „inconclusive”. Pewna siebie odpowiedź bez dowodów jest sygnałem ostrzegawczym.

Dopasuj kontrolę do zmiany:

- Zmiana w CLI uruchamia prawdziwe polecenie.
- Zmiana w UI przechodzi przez zmieniony przebieg w działającej aplikacji. Gdy musi odpowiadać wzorcowi co do piksela, [playbook Visual parity](/playbooks/visual-parity) porównuje zrzuty ekranu z zamrożonym wzorcem zamiast oceniać na oko.
- Parser lub migracja ponownie przetwarza zapisane dane wejściowe.
- Zmiana wydajności porównuje profile przed zmianą i po niej.
- Zmiana w przechowywaniu danych odczytuje zapisaną wartość.

Poproś o dowód w postaci artefaktu, który możesz samodzielnie obejrzeć: test zakończony niepowodzeniem, a potem ten sam test zakończony powodzeniem, film przed zmianą i po niej, ślad wykonania, zrzut ekranu. Jeśli poprawkę już scalono, poproś o ponowne wykonanie tej samej kontroli na main. Artefakt jest lepszy niż wiarygodne wyjaśnienie, ponieważ możesz go zakwestionować bez powtarzania całego uruchomienia.

Przy małym diffie, któremu nie w pełni ufasz, [`/blast-radius`](/skills/blast-radius) ustala, co może on zepsuć w innych miejscach. Znajduje jeden fakt, dzięki któremu zmiana jest bezpieczna, i udowadnia go przez uruchomienie kodu, a nie przez argumentację.

### Sprawdź zmierzoną liczbę przez `/benchmark-checklist` {#vet-a-measured-number-with-benchmark-checklist}

Liczby przed zmianą i po niej to dowód, przy którym najłatwiej przypadkowo popełnić błąd. Rozgrzana pamięć podręczna, wersja debugowa po jednej stronie lub praca, która nigdy nie wykonała się w mierzonym przedziale czasu, mogą dać przekonujące przyspieszenie. Zanim zaraportujesz liczbę lub podejmiesz na jej podstawie działanie, wpisz:

```text
/benchmark-checklist vet the export speedup before it goes in the pr
```

[`/benchmark-checklist`](/skills/benchmark-checklist) zadaje siedem pytań i dla każdego wymaga dowodów z uruchomienia:

1. Co ogranicza tę liczbę i dlaczego nie jest ona dwa razy większa?
2. Czy każda strona działała z takim dostrojeniem jak w środowisku produkcyjnym?
3. Czy wynik przekracza fizyczne ograniczenie, takie jak przepustowość dysku lub liczba rdzeni?
4. Czy wystąpił jakiś błąd lub nieprawidłowy wynik?
5. Czy wynik powtarza się w naprzemiennych uruchomieniach, z podaniem mediany i zakresu?
6. Czy ma znaczenie dla całego procesu, na ścieżce, na której czeka użytkownik?
7. Czy praca rzeczywiście wykonała się w mierzonym przedziale czasu?

Werdykt brzmi: szybciej, wolniej, brak mierzalnej różnicy lub nierozstrzygnięte, wraz z liczbą uruchomień, zakresem i czynnikiem ograniczającym. Wynik jest nierozstrzygnięty, gdy nie da się wskazać czynnika ograniczającego lub jedna ze stron działała bez dostrojenia. `/poteto-mode` już uruchamia tę listę kontrolną w playbookach Perf issue i Hillclimb, więc samodzielnie wpisujesz to polecenie, gdy zmierzyłeś coś poza nimi lub gdy cudza liczba wygląda zbyt dobrze. To praktyczna postać [zasady Explain the Number](/principles/explain-the-number).

### Utwórz skill weryfikacyjny projektu {#create-a-project-verification-skill}

Powyższy punkt dotyczący UI kryje rzeczywiste wymaganie. Agent potrzebuje sposobu sterowania aplikacją za pomocą skryptów. Jeśli twój projekt go ma, świetnie. Jeśli nie, uruchom:

```text
/create-verification-skill
```

[`/create-verification-skill`](/skills/create-verification-skill) bada repozytorium, a nie wypytuje ciebie. Ustala, z czym styka się użytkownik, jak aplikacja uruchamia się lokalnie, co może nią sterować (najpierw istniejący harness, w przeciwnym razie przeglądarka i CDP, PTY lub zwykłe HTTP), jakie dowody potwierdzają zachowanie i czy dwie instancje mogą działać równolegle. Pyta cię tylko o to, na co kod nie może odpowiedzieć.

Zapisuje `.cursor/skills/verify-<app>/`, czyli instrukcje dla agentów z dokładnymi sekcjami Launch, Doctor, Drive, Evidence i Cleanup, sekcją Helpers dla każdego dołączonego skryptu oraz mapą funkcji w `features/`, która indeksuje to, co robi aplikacja, i wynik potwierdzający działanie każdej funkcji. Skill zawiera [przykładową mapę funkcji](/skills/create-verification-skill) z indeksem README i jednym plikiem na funkcję, używającym czterech wymaganych nagłówków H2. Przed przekazaniem generator jednorazowo sprawdza skill od początku do końca: uruchamia aplikację, wykonuje kontrolę diagnostyczną, obsługuje jedną funkcję, zapisuje dowody, sprząta, a następnie potwierdza, że dowody przetrwały sprzątanie. Jeśli ta próba się nie powiedzie, nie używaj wyniku.

Od tej chwili „zweryfikuj to w aplikacji” jest krokiem, który każdy agent może wykonać w tym repozytorium bez rozmowy o konfiguracji. Wskaż skill w prompcie, gdy chcesz otrzymać dowód w określonej formie:

```text
/poteto-mode build the bulk-archive action. use /verify-<app> to verify your changes and show me a video and screenshots as proof.
```

```text
/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.
```

Gdy skill weryfikacyjny działa, [`/swarm`](/skills/swarm) może podzielić pełny przegląd według pozycji mapy funkcji i połączyć wyniki. Grupa weryfikatorów potwierdza też poprawę wydajności na wystarczająco dużej próbce lub testuje aplikację losowymi danymi w poszukiwaniu regresji przed dostarczeniem PR.

Traktuj skill weryfikacyjny jako infrastrukturę, a nie jednorazowe rozwiązanie. Zapisz go commitem, aby każda osoba i każdy agent w zespole obsługiwali aplikację tak samo. Następnie [zbuduj narzędzie](/principles/build-the-lever). Gdy agenci stale piszą jednorazowe skrypty do przeklikiwania aplikacji, poproś o małe sterujące CLI, które skill będzie wywoływał zamiast nich. Agenci zużywają mniej tokenów, a każde uruchomienie staje się powtarzalne. CLI, z którego agenci dobrze korzystają, ma następujące cechy:

- Kilka poleceń, które można łączyć, z których każde wykonuje rzeczywistą pracę, zamiast wielu powierzchownych.
- Opcja `--dry-run` dla każdej operacji niszczącej dane.
- Podpolecenia stopniowo odkrywające funkcje zamiast pokazywania wszystkich naraz.
- Komunikaty błędów mówiące, co zrobić zamiast tego.
- Rozbudowany tekst `--help`.
- Wynik czytelny dla maszyn, na przykład JSON.

Przy okazji zadbaj też o powtarzalność konfiguracji środowiska deweloperskiego: początkowe dane, użytkowników testowych i jedno polecenie, które za każdym razem uruchamia środowisko tak samo.

### Dbaj o rzetelność skilla weryfikacyjnego {#keep-the-verification-skill-honest}

Aplikacje się zmieniają, a mapy funkcji się dezaktualizują. Uruchamiaj to co najmniej raz dziennie, najlepiej z zaplanowanej automatyzacji, aby nikt nie musiał o tym pamiętać:

```text
/maintain-verification-skill
```

[`/maintain-verification-skill`](/skills/maintain-verification-skill) przeprowadza audyt wygenerowanego skilla: równolegle jeden agent tylko do odczytu czyta kod źródłowy każdej funkcji, a następnie jeden przebieg na żywo uruchamia każdą zmapowaną funkcję. Kończy się dokładnie jednym z trzech wyników. `clean` oznacza pełne pokrycie i brak zmian do dostarczenia. `changed` oznacza jeden PR z udowodnionymi poprawkami, ograniczony do katalogu samego skilla weryfikacyjnego. `blocked` wskazuje przeszkodę. Nigdy nie edytuje kodu produktu. Jeśli przebieg na żywo wykryje regresję produktu, zgłasza ją zamiast ukrywać przez edycję dokumentacji.

### Udowodnij właściwość przez skill weryfikacji formalnej {#prove-a-property-with-a-formal-verification-skill}

Skill weryfikacyjny potwierdza ścieżki, które uruchamiasz. Niektóre błędy występują na ścieżkach, których nikt nie uruchamia: dwa nakładające się ponowienia, blokada wygasająca w trakcie zapisu, zmiana stanu przychodząca w niewłaściwej kolejności. Testy rzadko docierają do takich przypadków. Dla kodu, w którym taki błąd jest kosztowny, uruchom:

```text
/create-formal-verification-skill
```

[`/create-formal-verification-skill`](/skills/create-formal-verification-skill) wybiera cel na podstawie kodu: obietnicę, którą składa kod, której złamanie szkodzi użytkownikom, a testy rzadko docierają do przypadku, który ją łamie. Wybiera najważniejszy cel, a nie najłatwiejszy do zweryfikowania. Podaj obszar lub błąd, aby zacząć od niego:

```text
/create-formal-verification-skill the job lease and retry logic. a job must never run twice at once.
```

Pytanie decyduje o wyborze narzędzia. Do sprawdzenia, czy zdarzenia mogą wystąpić w nieprawidłowej kolejności, nadaje się narzędzie do weryfikacji modeli działające na małym modelu projektu; domyślnym wyborem w każdym języku jest TLA+. Do sprawdzenia, czy kod zachowuje się poprawnie dla każdych danych wejściowych, nadaje się weryfikator działający na kodzie. Jeśli żaden weryfikator nie obsługuje twojego języka, agent informuje o tym i testuje prawdziwy kod wygenerowanymi danymi wejściowymi, a nie ręcznie napisany model funkcji. Właściwość, która musi zachodzić dla każdego rozmiaru, może wymagać dowodu. Agent mówi ci, które narzędzie wybrał i dlaczego.

Weryfikuje jedną właściwość i pokazuje jej naruszenie na zepsutym wariancie kodu, ponieważ kontrola, której nigdy nie widziałeś zakończonej niepowodzeniem, niczego nie dowodzi. Gdy bieżący kod już narusza tę właściwość, otrzymujesz kontrprzykład w postaci krótkiej sekwencji kroków opisanych pojęciami z twojego kodu. Właściwość pozostaje w podanej postaci, więc ustalenie pozostaje ustaleniem. Kod produktu nie zmienia się, chyba że o to poprosisz.

Zapisuje lokalny skill projektu, który mówi następnemu agentowi, czy zmiana dotyczy zweryfikowanego kodu, jak uruchomić kontrolę jednym poleceniem i jak odróżnić prawdziwy błąd od błędu modelowania. Przed przekazaniem generator jednorazowo wykonuje ten skill na tymczasowej zmianie naruszającej właściwość, a kontrola musi ją wykryć. Przekazanie informuje, co zweryfikowano, jakim narzędziem i w jakich granicach, co wykryła kontrola i czego nie obejmuje. Pozytywny wynik dotyczy modelu lub zakresu, a nie całego systemu.

Skill zapisuje też, jaki kod obejmuje każda kontrola i przy którym commicie kontrola ostatnio była z nim zgodna. Scalenia i refaktoryzacje pomijające ten skill mogą sprawić, że kontrola nadal będzie przechodzić dla opisu kodu, którego już nie ma. Po nich uruchom [`/maintain-formal-verification-skill`](/skills/maintain-formal-verification-skill). Aktualizuje weryfikację na podstawie kodu, uruchamia ją ponownie, pokazuje, że każda zaktualizowana kontrola nadal może zakończyć się niepowodzeniem, i mówi, czy każde niepowodzenie wynika z rozbieżności w weryfikacji, czy z błędu w kodzie.

### Pokaż zachowanie jako diagram stanów {#show-the-behavior-as-a-statechart}

Kontrprzykład opisany pojęciami modelu przekonuje ciebie. Menedżer produktu lub projektant odpowiedzialny za zachowanie musi zobaczyć je w swoich pojęciach. Uruchom:

```text
/statechart what the user sees when they edit a note offline
```

[`/statechart`](/skills/statechart) rysuje w Mermaid diagram stanów tego, co widzi użytkownik, wygenerowany z modelu TLA+, dzięki czemu rysunek i sprawdzony model nie mogą się rozjechać. Reguły czytelnika („nigdy nie widzisz stanu Synced, gdy jesteś offline”) stają się niezmiennikami. Diagram oznacza każdy stan naruszający regułę, a raport podaje najkrótszą drogę do niego słowami czytelnika. Przed przekazaniem agent odtwarza każdą ścieżkę błędu w prawdziwym kodzie, aby błąd modelowania nie dotarł do czytelnika jako błąd programu. Przekształca też dowód Lean 4 w schemat zależności lematów i drzewo dowodu, oznaczając nieudowodnione luki, błędne kroki, kod natywny i niestandardowe aksjomaty.

### Otwórz PR {#open-the-pr}

```text
/poteto-mode open the pr. small ordered commits, evidence in the description.
```

[Playbook Opening a PR](/playbooks/opening-a-pr) pracuje w worktree, przebudowuje historię pracy na małe commity gotowe do scalenia, czyści diff, pisze jako treść PR informację, którą można przeczytać w minutę, i otwiera gotowy PR. Kolejne zmiany ułożone w stos są lepsze niż rosnąca gałąź.

### Doprowadź PR do gotowości do scalenia przez Babysit {#drive-the-pr-to-merge-ready-with-babysit}

Otwarty PR natychmiast zaczyna zbierać przeszkody. Kontrole kończą się niepowodzeniem, recenzenci komentują, główna gałąź się zmienia. Przekaż te bieżące prace [playbookowi Babysit](/playbooks/babysit):

```text
/poteto-mode babysit this pr. get it green.
```

Babysit obserwuje PR za pomocą dołączonego narzędzia monitorującego na GitHubie lub CLI Origin, jeśli jest dostępne, i zajmuje się przeszkodami po kolei: konfliktami, następnie wątkami przeglądu, potem CI. Nigdy nie przebudowuje historii gałęzi ani nie wykonuje wymuszonego wypchnięcia zmian. Konflikt lub nieaktualna baza wraca do ciebie ze wskazaniem gałęzi wymagającej przebudowy historii. Przy klasyfikacji komentarzy jest sceptyczny, ponieważ ludzie i boty umieszczają na tej samej liście prawdziwe problemy i nieistotne uwagi. Prawdziwe ustalenie otrzymuje poprawkę, a nieistotna uwaga jest odrzucana z opublikowaniem w wątku dowodu jej nietrafności. Gdy chcesz poznać tylko stan, zadaj węższe pytanie, a Babysit odpowie bez uruchamiania pętli:

```text
/poteto-mode check on pr 123. anything outstanding?
```

Babysit zatrzymuje się na gotowości do scalenia. Nigdy nie scala, nawet gdy wszystko jest zielone, ponieważ scalenie jest osobną decyzją.

### Scal stos zmian przez Shipping {#land-the-stack-with-shipping}

Zielony wynik to nie to samo co bezpieczeństwo. Gdy jesteś gotowy do scalenia, powiedz to:

```text
/poteto-mode land the stack.
```

[Playbook Shipping](/playbooks/shipping) niezależnie weryfikuje każdy PR, zanim cokolwiek uruchomi. Jeden nowy agent dla każdego PR potwierdza zachowanie na żywo, a agent oceniający zmianę nigdy nie jest tym, który ją napisał. Następnie Shipping scala tylko ciągłą serię zweryfikowanych zmian od dołu, po jednym PR, domyślnie przez GitHub lub przez Origin, gdy jego CLI jest dostępne, i zgłasza pierwszy PR przerywający łańcuch. Zweryfikowany PR znajdujący się nad niezweryfikowanym czeka, ponieważ jego scalenie pociągnęłoby za sobą niezweryfikowaną zmianę znajdującą się pod nim.

Dalej: [Praca podczas twojego snu](/guide/07-overnight).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/06-verify-and-ship.md</div>

<<< @/sources/docs/guide/06-verify-and-ship.md {md}

</details>
