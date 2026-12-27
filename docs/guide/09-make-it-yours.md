---
title: "Dostosowanie pstack do siebie"
description: "Dostosowanie pstack do siebie"
---

# Dostosowanie pstack do siebie

<GuideBox>

**Po co jest.** Opisuje dostosowanie pstack do własnego sposobu pracy i usuwanie powtarzających się błędów agentów.

**Kiedy użyć.** Gdy ten sam problem pojawił się co najmniej dwa razy, chcesz utworzyć własny tryb lub skill albo sprawdzić zmianę istniejącego skilla.

**Co daje w praktyce.** Wnioski z pracy trafiają do architektury, testów i skilli. Zmiany skilli przechodzą ślepą ewaluację, zanim zaczniesz im ufać.

</GuideBox>

## Tłumaczenie

poteto-mode to styl jednej osoby. Działające pod nim playbooki, kierowanie pracą i role modeli równie dobrze sprawdzą się z twoim stylem. Ta strona opisuje generowanie własnego trybu, zapisywanie wniosków z sesji, poprawianie repozytorium tak, aby agenci przestali powtarzać błędy, ograniczanie tekstu przeznaczonego dla agentów, tworzenie skilla o wąskim zakresie i testowanie zmiany skilla, zanim jej zaufasz.

Zacznij od mniejszego zakresu, niż myślisz. Pierwszego dnia nie potrzebujesz wielu skilli ani nawet całej tej wtyczki. Pisz proste prompty, obserwuj, gdzie agenci zawodzą, i dodaj skill lub kontrolę, gdy ten sam błąd pojawi się drugi raz.

### Wygeneruj własny tryb przez `/automate-me` {#generate-your-own-mode-with-automate-me}

```text
/automate-me
```

Nie opisujesz swojego stylu, ponieważ [`/automate-me`](/skills/automate-me) odczytuje go z twojej historii. Przeszukuje twoje ostatnie transkrypcje w aktywnym obszarze roboczym w poszukiwaniu powtarzających się preferencji dotyczących odpowiedzi, delegowania, weryfikacji, kodu, tekstu i procesu, a następnie pyta, które wzorce naprawdę cię opisują. Tworzy szkic `.cursor/skills/<your-name>-mode/SKILL.md` przez wbudowany w Cursor proces `create-skill`, poprawia go przez [`/unslop`](/skills/unslop) i otwiera PR z worktree, abyś przejrzał go jak każdą inną zmianę.

Uruchom go ponownie, gdy twoje nawyki się zmienią:

```text
/automate-me update my mode skill with everything since its last edit
```

Tryb aktualizacji przeszukuje tylko historię od ostatniej zmiany skilla. Zachowuje reguły, którym nie zaprzeczyłeś, poprawia te, dla których są nowe dowody, i dodaje sekcje tylko dla nowych wzorców.

### Zapisz wnioski z sesji przez `/reflect` {#capture-a-sessions-lessons-with-reflect}

Zaraz po zadaniu, które czegoś cię nauczyło, uruchom:

```text
/reflect that took way too long. capture what we learned so the next run doesn't repeat it.
```

[`/reflect`](/skills/reflect) czyta transkrypcję, zachowuje tylko wnioski, które zmieniłyby przyszłą pracę agenta, i dzieli propozycje na `Accepted`, `Rejected` i `Backlog`. Czeka na twoją zgodę przed jakąkolwiek zmianą skilla. Zatwierdzaj propozycję tylko wtedy, gdy zmieniłaby przyszłą decyzję. Jedna dziwna sesja to anegdota, a nie reguła.

### Popraw środowisko przez `/correct` {#fix-the-environment-with-correct}

Gdy raz za razem poprawiasz agentów za ten sam błąd, poprawka powinna znaleźć się w repozytorium, a nie w twoim następnym prompcie. Uporządkuj opcje według ich skuteczności:

1. Uniemożliw błąd przez architekturę lub lepszą strukturę danych.
2. Zablokuj go typami albo kontrolą lintera lub CI, której komunikat błędu wskazuje poprawkę.
3. Wykrywaj go testem.
4. Zapisz go jako dokument lub regułę dla agenta. Gdy agent pominie regułę, nic nie kończy się niepowodzeniem, dlatego ta opcja jest ostatnia.

Przeglądu przez człowieka nie ma na tej liście. Recenzent, który musi wychwytywać ten sam błąd w każdym PR, jest problemem, który to rozwiązuje. Pracę wykonuje [`/correct`](/skills/correct):

```text
/correct agents keep calling the database client directly instead of going through the repository layer
```

Czyta ostatnie commity, wycofania zmian, komentarze z przeglądów i komentarze wyjaśniające obejścia, a następnie grupuje błędy w klasy. Klasa liczy się, gdy wystąpiła dwukrotnie. Naprawia najczęstsze klasy, każdą w osobnym commicie, na najwyższym skutecznym poziomie, i udowadnia, że każda nowa kontrola kończy się niepowodzeniem na prawdziwym wcześniejszym błędzie. Prowadzi też w pliku instrukcji dla agentów tabelę przypisującą każdej regule mechanizm, który ją egzekwuje, dzięki czemu reguła, której nic nie egzekwuje, ujawnia się jako powtarzający się problem. Odpowiedź wymienia każdą klasę z dowodami, wybranym poziomem i wyjaśnieniem, dlaczego wyższy poziom nie zadziałał.

Uruchom go bez argumentów, a sam znajdzie klasy błędów w historii. `/reflect` i `/correct` dzielą między sobą pracę. `/reflect` ulepsza skille na podstawie jednej sesji. `/correct` zmienia repozytorium tak, aby dana klasa błędów nie mogła wrócić. Połącz go z `/architect`, gdy poprawką jest nowa granica. Sekcja [Prowadź wiele projektów równolegle](/guide/07-overnight#run-many-projects-in-parallel) zawiera prompt, który robi jedno i drugie w całym repozytorium.

### Ogranicz tekst dla agentów przez `/no-prose` {#prune-agent-facing-prose-with-no-prose}

```text
/no-prose
```

[`/no-prose`](/skills/no-prose) przeprowadza audyt nieustrukturyzowanego tekstu markdown przeznaczonego dla agentów w danym zakresie (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, `.cursor/skills/**` i dokumentacja architektury), zapisuje wymagania, które da się egzekwować mechanicznie, jako kod, typy, reguły lintera lub testy i usuwa wymagania, które kod lub istniejące kontrole już egzekwują. Jeśli tekst pozostanie, przeprowadza ślepy test usunięcia w trzech wariantach zgodnie z [playbookiem Eval](/playbooks/eval) i usuwa każdy tekst, który nie spełnia wcześniej ustalonego progu zachowania.

`/correct` i `/no-prose` dzielą między sobą pracę. `/correct` zaczyna od powtarzających się błędów agentów i zapisuje poprawki. `/no-prose` przeprowadza odgórny audyt istniejących dokumentów, reguł i skilli oraz usuwa tekst, który nie przejdzie ślepego testu usunięcia.

### Napisz skill o wąskim zakresie {#author-a-focused-skill}

Gdy już wiesz, jaki proces pracy chcesz zapisać:

```text
/poteto-mode write a skill for verifying database migrations in this repo
```

Pisanie skilla odpowiada [playbookowi tworzenia lub modyfikowania skilla](/playbooks/authoring-a-skill), który korzysta z wbudowanego w Cursor `create-skill`, sprawdza poprawność frontmattera i odnośników oraz dostarcza wynik przez playbook Opening a PR. Tekst dla agentów musi spełniać wyższe wymagania niż tekst dla ludzi, ponieważ nieprzydatne zdanie staje się instrukcją, którą wykona jakiś przyszły agent. Pozwól playbookowi pilnować tych wymagań zamiast pisać `SKILL.md` bez jego pomocy.

Dwa szczególne przypadki mają własne generatory. Skill, który musi sterować aplikacją i udowadniać jej zachowanie, jest skillem weryfikacyjnym, więc użyj zamiast tego [`/create-verification-skill`](/skills/create-verification-skill) i [`/maintain-verification-skill`](/skills/maintain-verification-skill). Skill, który sprawdza właściwość kodu za pomocą weryfikacji modeli, dowodu lub innego weryfikatora, jest skillem weryfikacji formalnej, więc użyj [`/create-formal-verification-skill`](/skills/create-formal-verification-skill) i [`/maintain-formal-verification-skill`](/skills/maintain-formal-verification-skill). Oba rodzaje opisuje rozdział [Weryfikacja i dostarczanie zmian](/guide/06-verify-and-ship#prove-a-property-with-a-formal-verification-skill).

### Pisz dokumentację według standardu przez `/technical-writing` {#write-docs-to-a-standard-with-technical-writing}

Skille nie są jedynym tekstem, który dostarczasz. Dla dokumentacji, RFC, plików readme, opisów PR i opisów commitów:

```text
/technical-writing review the readme changes
```

[`/technical-writing`](/skills/technical-writing) stosuje wielowarstwowy standard. Jego celem jest tekst, który zmęczony inżynier zrozumie przy pierwszym czytaniu. Najpierw wybiera rodzaj dokumentu (samouczek, instrukcja, dokumentacja referencyjna lub wyjaśnienie), a następnie pracuje zdanie po zdaniu: kto co robi, jedna myśl w zdaniu, nic, co da się odczytać na dwa sposoby. Używaj go do przeglądu tego, co właśnie napisałeś ty lub agent, albo wskaż go z góry, gdy prosisz o dokument.

### Przetestuj zmianę skilla w ślepej próbie {#test-a-skill-change-blind}

Edycja skilla wpływa na każdą przyszłą sesję, więc testuj ją jak eksperyment, którym jest. To samo dotyczy przyjmowania cudzego skilla. Zanim go zachowasz, sprawdź, czy agent dzięki niemu lepiej wykonuje twoją pracę.

```text
/poteto-mode run the eval playbook on this skill change. same task for both variants, candidates stay blind.
```

Gdy skill stale zawodzi i wiesz, co powinien robić, zmień go i przetestuj w jednym zadaniu:

```text
/poteto-mode update the review skill so it flags missing migrations, and eval the change.
```

Poproszenie o ewaluację z góry zapewnia rzetelność edycji. Poprawka napisana na podstawie jednej złej sesji zwykle nadmiernie dopasowuje się do tej sesji, a po wielu edycjach skill odbiega od pierwotnego celu. Ewaluacja wykrywa to odchylenie przed dostarczeniem zmiany.

[Playbook Eval](/playbooks/eval) zbudowano wokół jednego rodzaju niepowodzenia: efektu obserwatora. Agent, który wie, że jest oceniany, zachowuje się inaczej. Dlatego agenci kandydaci otrzymują naturalnie wyglądające zadanie w oczyszczonych katalogach, nigdy nie widzą słów „eval” ani „candidate” i nigdy nie wiedzą o swoim istnieniu. Jeden sędzia ocenia wszystkie wyniki pod neutralnymi oznaczeniami, a przestrzeganie sekwencji instrukcji ocenia się na podstawie plików, które każdy kandydat rzeczywiście przeczytał, a nie na podstawie jego deklaracji.

Przeczytaj samodzielnie każdy wynik przed przyjęciem werdyktu. Jeśli nie zgadzasz się z sędzią, najpierw zakwestionuj kryteria oceny, a dopiero potem własny osąd.

### Zbuduj interfejs bota przez `/make-bot-ui` {#build-a-bot-ui-with-make-bot-ui}

Jeden skill przeznaczony do określonych sytuacji jest dla użytkowników Grok Bot. [`/make-bot-ui`](/skills/make-bot-ui) buduje małą stronę, której przyciski wybudzają bota przez procedurę webhooka. Możesz na przykład przesuwać elementy kolejki przeglądu, a każde przesunięcie poprosi bota o wykonanie działania na danym elemencie. Serwer na twoim komputerze przechowuje klucz nadawcy webhooka, więc klucz nigdy nie trafia do przeglądarki ani czatu. Skill opisuje też udostępnianie strony w Tailscale.

**Pułapka:** nie edytuj skilla w trakcie zadania, ponieważ działa nieprawidłowo. Napraw go w osobnym PR i kontynuuj zadanie. Edycja skilla dostarczona razem z pracą nad funkcją jest niewidoczna dla przeglądu i nie da się jej poddać ewaluacji.

Dalej: [Przepisy i pułapki](/guide/10-recipes-and-pitfalls).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/09-make-it-yours.md</div>

<<< @/sources/docs/guide/09-make-it-yours.md {md}

</details>
