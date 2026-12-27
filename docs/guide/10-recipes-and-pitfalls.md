---
title: "Przepisy i pułapki"
description: "Przepisy i pułapki"
---

# Przepisy i pułapki

<GuideBox>

**Po co jest.** Zbiera gotowe prompty do typowych zadań oraz listę błędów, które często popełnia się podczas pracy z pstack.

**Kiedy użyć.** Gdy znasz już podstawy i potrzebujesz szybko znaleźć odpowiedni prompt lub sprawdzić, dlaczego praca agenta poszła w złym kierunku.

**Co daje w praktyce.** Kopiujesz prompt, zastępujesz ścieżki i warunki zakończenia własnymi i od razu zaczynasz pracę. Lista pułapek pomaga uniknąć zbędnych instrukcji i przedwczesnego uznania zadania za zakończone.

</GuideBox>

## Tłumaczenie

Prompty warte skopiowania, a następnie błędy, które każdy popełnia raz. Wstaw własne ścieżki i warunki zakończenia. Przepisy są celowo nieformalne. Tak wpisuje się je w praktyce, a skille dobrze odczytują intencję.

![Kobieta próbuje gotowego dania, a roboty gotują według przepisów z pudełka; nad blatem wiszą przypięte kartki z napisami /how, /tdd i /loop.](/guide-images/recipes.jpg)

### Zrozum nieznany podsystem {#understand-an-unfamiliar-subsystem}

```text
use /how first to understand how this initialization works. then use /why to figure out why it broke recently.
```

Najpierw mechanizm działania, potem historia. Raport każdego skilla mówi, jakie źródła przeszukał, więc wiesz, na czym opiera się odpowiedź.

### Poproś o powtórzenie nieuporządkowanego zgłoszenia przed zmianą kodu {#restate-a-noisy-report-before-touching-code}

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

Błędne zrozumienie ujawnia się w powtórzeniu, gdzie jego poprawienie kosztuje jedną wiadomość. Zachowaj własną teorię dla siebie, dopóki agent nie przedstawi swojej. `/in-your-own-words` prosi o samo powtórzenie, bez playbooka.

### Doprecyzuj prompt przed wysłaniem {#sharpen-a-prompt-before-you-send-it}

```text
/sharpen write the onboarding doc for the new billing service.
```

Agent wskazuje, co zrobiłby ekspert, o co nie poprosiłeś, od jakich materiałów źródłowych by zaczął, jakich metod i narzędzi by użył oraz jaka zewnętrzna kontrola potwierdziłaby poprawność wyniku. Zwraca twój prompt przepisany tak, aby wymagał tego wszystkiego, i nie wykonuje zadania. Wyślij nową wersję, gdy brzmi właściwie.

### Przygotuj prototyp przed wyborem {#prototype-before-you-pick}

```text
/poteto-mode prototype a few options for the settings layout. put them behind a switcher and send me screenshots of each.
```

Wybierasz spośród działających rozwiązań, a nie opisów. Po drodze agent sam odpowiada na swoje pytania dotyczące układu i czasu działania.

### Zamień ustalony projekt w plan {#turn-a-settled-design-into-a-plan}

```text
/poteto-mode turn this design into a plan. small verifiable PRs, each with its own proof.
```

Poproś o plan dopiero po ustaleniu projektu. Wynikiem jest plan, który wskazuje playbook, który go wykona.

### Uzyskaj drugą opinię o projekcie {#get-a-second-opinion-on-a-design}

```text
ask /arena for a second opinion on this thread and our approach
```

Twój obecny projekt staje się jednym z kilku kandydatów, a synteza mówi, czy zespół znalazł coś lepszego, czy potwierdził to, co miałeś. Kosztuje to niewiele w porównaniu z projektem, którego cofnięcie jest kosztowne.

### Sprawdź niezależne części równolegle {#check-independent-slices-in-parallel}

```text
/swarm check every package under packages/ against its check.sh. one worker per package. one report.
```

Każdy wykonawca odpowiada za jeden pakiet. Agent nadrzędny czeka na każdą część i zwraca jeden raport `PASS`, `ISSUES` lub `BLOCKED` zamiast surowych wyników wykonawców.

### Przejrzyj gałąź sceptycznie {#review-a-branch-skeptically}

```text
/interrogate the whole branch, but skeptically. don't change anything yet. no nitpicks unless it's an actual bug or regression in behavior.
```

Doprecyzowania mają rzeczywiste znaczenie. „don't change anything yet” utrzymuje pracę w trybie tylko do odczytu, a reguła dotycząca drobiazgów z góry odfiltrowuje nieistotne uwagi, aby zweryfikowane ustalenia były warte twojego czasu.

### Napraw błąd przez test zakończony niepowodzeniem {#fix-a-bug-through-a-failing-test}

```text
/poteto-mode repro the duplicate write first. if there's a cheap test path, /tdd it. then fix and rerun.
```

„if there's a cheap test path” ma znaczenie. Wymuszanie testu za pomocą kruchych atrap dowodzi mniej niż uruchomienie prawdziwego polecenia, a playbook może to powiedzieć.

### Odtwórz i napraw zgłoszony błąd z dowodem {#repro-and-fix-a-report-with-proof}

```text
/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.
```

„if it repros on main” pozwala wcześnie zakończyć pracę, gdy błąd już nie występuje. Film pozwala sprawdzić poprawkę przed przeczytaniem diffa.

### Udowodnij właściwość, do której testy rzadko docierają {#prove-a-property-tests-rarely-reach}

```text
/create-formal-verification-skill the retry queue. a message must never be delivered twice.
```

Otrzymujesz jedną właściwość sprawdzoną w każdym przypadku w określonym zakresie, kontrprzykład opisany pojęciami z twojego kodu, jeśli kod już ją narusza, oraz skill projektu, który następny agent uruchamia przy każdej zmianie tego kodu.

### Sprawdź liczbę przed jej opublikowaniem {#vet-a-number-before-you-post-it}

```text
/benchmark-checklist vet this 40% speedup before it goes in the pr description
```

Otrzymujesz wynik: szybciej, wolniej, brak mierzalnej różnicy lub nierozstrzygnięte, wraz z liczbą uruchomień, zakresem i czynnikiem ograniczającym tę liczbę.

### Przestań poprawiać ten sam błąd {#stop-correcting-the-same-mistake}

```text
/correct agents keep adding new config flags without registering them in the schema
```

Poprawka trafia do repozytorium jako architektura, typ, reguła lintera lub test, więc następny agent nie może popełnić tego błędu.

### Zapytaj jak, nie rozpoczynając pracy {#ask-how-without-starting-the-work}

```text
/poteto-help how do i get poteto-mode to stay on every turn?
```

Otrzymujesz odpowiedź, prompt do wysłania i odnośnik do źródła. Nic się nie uruchamia, dopóki nie wyślesz tego promptu.

### Zachowaj rzetelność pracy podczas swojej nieobecności {#keep-a-run-honest-while-youre-away}

```text
im going to bed, keep going autonomously until every fixture passes. do not stop. keep a decision log i can audit in the morning.
```

Pełne ustalenia znajdują się na [stronie o pracy nocnej](/guide/07-overnight). Krótka forma działa, gdy zadanie i warunek zakończenia są już znane z rozmowy.

### Skoryguj pracę odbiegającą od celu {#redirect-a-drifting-run}

Prompty korygujące mieszczą się w jednej linii:

```text
i said the goal is to repro. i did not ask for a fix yet.
```

```text
apply prove it works. show me the real output, not the build log.
```

```text
/unslop that, no emdashes
```

Rzadko potrzebujesz więcej słów. Potrzebujesz właściwej nazwy, a [strona o zasadach](/guide/08-principles) jest słownikiem tych nazw.

### Otrzymaj odpowiedź prostymi słowami {#get-the-reply-in-plain-words}

```text
/bro
```

To cały prompt. [`/bro`](/skills/bro) powtarza ostatnią wiadomość tak, jak człowiek mówi do człowieka, bez żargonu i krócej. Używaj go, gdy odpowiedź jest technicznie szczegółowa, a ty nadal nie wiesz, co oznacza.

### Sprawdź, co zmieniło się w pozostawionym czacie {#catch-up-on-a-chat-you-left-running}

```text
/ketchup
```

[`/ketchup`](/skills/ketchup) mówi prostymi słowami, co zmieniło się od twojej ostatniej wiadomości, a następnie wymienia każdą decyzję czekającą na ciebie wraz ze swoją propozycją, dowodami i ryzykiem. Podczas raportowania niczego nie zmienia.

Aby zamiast tego obejrzeć podsumowanie, uruchom [`/ketchup-video`](/skills/ketchup-video). Pokazuje, co się wydarzyło, w krótkim filmie ze slajdami i napisami, a pod nim wymienia tekstowo decyzje czekające na ciebie.

### Pułapki {#the-pitfalls}

- **Wymienianie skilli w prompcie.** „use /architect then /arena then /interrogate” zmienia kolejność kroków, którą playbook już ustala. Podaj cel i ograniczenia. Wskazuj skill tylko po to, aby zmienić domyślny wybór.
- **Niejasny warunek zakończenia.** „zrób to lepiej” nie daje `/loop` niczego do sprawdzenia. Podaj polecenie lub artefakt, który może przejść kontrolę lub jej nie przejść.
- **Zaczynanie od własnej teorii przyczyny.** Agent szuka tam, gdzie wskazałeś. Poproś go najpierw o powtórzenie problemu, a potem podziel się swoim podejrzeniem.
- **Przyjmowanie pierwszego projektu.** Jedna próba utrwala pierwszy kształt, o którym pomyślał model. Poproś o prototypy lub `/architect` i wybierz na podstawie dowodów.
- **Dopracowywanie abstrakcyjnego planu.** Krytyczny przegląd planu bez kodu wymyśla ryzyka, które nigdy nie wystąpią. Rozstrzygnij otwarte pytania prototypami, a potem przejrzyj to, co zbudowano.
- **Równolegli agenci w jednym worktree.** Nadpisują sobie nawzajem pracę i nikt nie wie, który agent co zmienił. Uruchom ich jako agentów w chmurze lub napisz „own worktree per attempt”.
- **Uruchamianie pętli przed nabraniem do niej zaufania.** Pętla, która nie potrafi zweryfikować własnej pracy, jedynie szybciej produkuje niesprawdzoną pracę. Najpierw doprowadź skill weryfikacyjny do działania.
- **Ufanie niesprawdzonej liczbie.** Rozgrzana pamięć podręczna lub pominięta ścieżka kodu mogą udawać przyspieszenie. Uruchom `/benchmark-checklist`, zanim liczba gdziekolwiek trafi.
- **Ręczne poprawianie tego samego błędu.** Korekta w czacie pomaga w jednym uruchomieniu. `/correct` poprawia repozytorium tak, aby żadne późniejsze uruchomienie nie powtórzyło błędu.
- **Używanie `/arena` do pokrycia zakresu.** `/arena` powtarza jedne instrukcje projektowe lub programistyczne, a następnie wybiera podstawę i przenosi do niej najlepsze części. `/swarm` dzieli pracę na części lub zadeklarowane warianty wyścigu i łączy wyniki w jeden raport.
- **Przyjmowanie każdego komentarza z przeglądu.** Boty i ludzie umieszczają na jednej liście prawdziwe problemy i nieistotne uwagi. `/interrogate` zachowuje tylko ustalenia potwierdzone ponownym uruchomieniem i wymienia, co odrzucił i dlaczego, a ty możesz zmienić każdą z tych decyzji.
- **Traktowanie `auto` jako identyfikatora modelu.** `auto` i `inherit-parent` oznaczają „pomiń pole modelu, aby subagent odziedziczył model nadrzędnego czatu”. Role opisuje rozdział [Instalacja i konfiguracja](/guide/01-setup).
- **Zgłaszanie sukcesu na podstawie udanego budowania.** Budowanie dowodzi, że kod się kompiluje. Poproś o prawdziwe polecenie, przebieg działania, zapisaną wartość lub profil i oczekuj dowodów w odpowiedzi.
- **Pisanie `SKILL.md` bez pomocy playbooka.** Przeprowadź to przez [playbook tworzenia lub modyfikowania skilla](/playbooks/authoring-a-skill), aby odbyła się walidacja i przegląd.

To koniec przewodnika. Jeśli przeskoczyłeś wcześniejsze części, wróć do [konfiguracji](/guide/01-setup) i wykonaj jedno prawdziwe zadanie. Nawyki utrwalają się przez używanie, a nie przez czytanie.

Wróć do [spisu treści przewodnika](/guide/).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/10-recipes-and-pitfalls.md</div>

<<< @/sources/docs/guide/10-recipes-and-pitfalls.md {md}

</details>
