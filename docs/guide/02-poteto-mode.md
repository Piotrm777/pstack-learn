---
title: "Codzienna praca z poteto-mode"
description: "Codzienna praca z poteto-mode"
---

# Codzienna praca z poteto-mode

<GuideBox>

**Po co jest.** Wyjaśnia, jak `/poteto-mode` wybiera playbook i jakie informacje powinien zawierać prompt.

**Kiedy użyć.** Gdy przygotowujesz zadanie, przechodzisz do innego tematu w tym samym czacie, uruchamiasz kilku agentów lub zostawiasz pracę bez nadzoru.

**Co daje w praktyce.** Piszesz krótkie prompty z celem, warunkiem zakończenia i oczekiwanym dowodem. Agent sam dobiera kolejne kroki, a ty ingerujesz tylko wtedy, gdy chcesz zmienić konkretną decyzję.

</GuideBox>

## Tłumaczenie

`/poteto-mode` to główne wejście. Podajesz mu cel, a on dopasowuje jeden z dwudziestu dwóch playbooków, kopiuje kroki tego playbooka do listy zadań i wywołuje pozostałe skille, gdy wymagają tego kroki. Na tej stronie dowiesz się, jak wygląda dobry prompt i jak niewiele w rzeczywistości musi zawierać.

![Dyspozytorka pociąga za dźwignię zwrotnicy, kierując roboty na drezynach do oświetlonych bram; nad nimi tablica odjazdów /poteto-mode pokazuje BUG FIX, FEATURE i INVESTIGATION.](/guide-images/router.jpg)

### Co dzieje się z twoim promptem {#what-happens-to-your-prompt}

<FlowDiagram name="routing" />

Diagram pokazuje typowe ścieżki. Istnieją też playbooki do stopniowej poprawy metryki, diagnozowania objawów podczas działania programu i zapisanych śladów wykonania, prototypów, zgodności wizualnej, tworzenia i ewaluacji skilli, pracy autonomicznej, otwierania PR, doprowadzania PR lub stosu zmian do gotowości do scalenia, dostarczania zweryfikowanego stosu, obsługi kolejki PR lub stosu na autopilocie, wznawiania sesji, bezpiecznego wstrzymywania pracy, planów wieloetapowych i porządkowania worktree. Pełny zestaw znajduje się w [katalogu playbooków](/playbooks/).

### Podaj cel, nie procedurę {#say-the-goal-not-the-ceremony}

Nie piszesz specyfikacji. Mówisz, co jest nie tak lub czego chcesz, i dodajesz wszystko, co już wiesz, a co oszczędzi agentowi czasu:

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

To prompt dla Bug fix. „repro first” jest rzeczywistym ograniczeniem, a nie formułką grzecznościową, i playbook je respektuje. Zobacz, jak lista zadań wypełnia się krokami Bug fix.

### Co umieścić w prompcie {#what-goes-in-a-prompt}

Przydatny prompt zawiera do pięciu elementów, a każdy mieści się w jednym zdaniu:

- **Cel.** Powiedz, co jest nie tak lub czego chcesz.
- **Warunek zakończenia.** Musi móc zakończyć się powodzeniem lub niepowodzeniem. „Zrób to lepiej” i „pracuj nad tym przez godzinę” nie są takimi warunkami.
- **Dowód, który chcesz zobaczyć.** Poproś o rzeczywisty wynik polecenia, film z przebiegu działania, zapisaną wartość lub liczbę przed zmianą i po niej.
- **To, co już wiesz.** Objaw, krok odtwarzający błąd, linia logu lub odnośnik oszczędza agentowi szukania.
- **Rzeczywiste ograniczenia.** „repro first”, „don't change any code yet”, „zero behavior change” i „let me review before proceeding” zmieniają sposób działania agenta.

Oto prompt zawierający wszystkie pięć elementów:

```text
/poteto-mode the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.
```

Dwie rzeczy warto pominąć:

- **Sposób wykonania.** Powiedz, co osiągnąć, i zostaw agentowi swobodę znalezienia lepszej drogi niż ta, którą wybrałbyś sam. To samo dotyczy listy skilli, opisanej w pułapce poniżej.
- **Twoją teorię przyczyny, na początku.** Podane przypuszczenie zawęża poszukiwania do miejsca, które wskazałeś. Pozwól agentowi powtórzyć problem własnymi słowami, zanim podzielisz się swoim podejrzeniem.

Przy nieuporządkowanym zgłoszeniu, takim jak długi wątek lub niejasny opis błędu, uczyń powtórzenie problemu pierwszym krokiem:

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

Błędne zrozumienie ujawnia się w tym powtórzeniu, zanim powstanie jakikolwiek kod. Popraw je wtedy, a będzie cię to kosztować jedną wiadomość zamiast jednej błędnej poprawki. Jeśli potrzebujesz samego powtórzenia, bez playbooka, uruchom [`/in-your-own-words`](/skills/in-your-own-words). Przedstawia on, jak agent rozumie twoje cele i problem, który próbujesz rozwiązać.

Gdy nie masz pewności, czy prompt jest dobrze ukierunkowany, przed wysłaniem uruchom na nim [`/sharpen`](/skills/sharpen):

```text
/sharpen write a migration guide for the v2 config format.
```

Agent mówi, co zrobiłby wybitny profesjonalista, o co nie poprosiłeś, od jakich najbardziej podstawowych materiałów by zaczął, jakich metod i narzędzi by użył oraz co, poza tobą lub agentem, pokazałoby, że wynik jest poprawny. Następnie przepisuje twój prompt tak, aby wymagał dokładnie tego: jest głębszy, ale nie większy. Przepisany prompt prosi agenta o przygotowanie prototypu dla każdego wyboru, który można rozstrzygnąć eksperymentem, i o zarekomendowanie opcji na podstawie obserwacji, a wybory dotyczące produktu i preferencji pozostawia tobie. Nie wykonuje zadania. Przeczytaj nową wersję, a następnie ją wyślij, na przykład z `/poteto-mode`.

Gdy nie potrafisz nazwać tego, do czego dążysz, najpierw uruchom [`/reframe`](/skills/reframe) na własnym opisie i plikach:

```text
/reframe the settings page saves some fields right away and others only on submit, and people lose edits.
```

Agent podaje od 8 do 12 specjalistycznych terminów, uporządkowanych według tego, jak bardzo każdy zmieniłby to, co budujesz. Przy każdym wskazuje część twojego opisu, którą termin nazywa, prawdziwy projekt, który go używa, ze sprawdzonym odnośnikiem, oraz to, o co dzięki niemu możesz poprosić agenta. Zapożycza też terminy z 2 lub 3 sąsiednich dziedzin, które rozwiązały ten sam problem pod innymi nazwami, i mówi, gdzie każda analogia przestaje działać. Następnie przepisuje twój opis z użyciem nowych słów. Wyślij nową wersję lub uruchom na niej `/sharpen`.

### Kontynuuj krótko {#follow-up-short}

Gdy rozmowa zawiera już kontekst, prompt skraca się niemal do zera. Każdy z poniższych wystarczy:

```text
/poteto-mode do it
```

```text
continue
```

```text
keep going until done
```

Krótkie polecenia działają, ponieważ playbook przechowuje strukturę pracy, a tryb niestandardowy utrzymuje `/poteto-mode` w kontekście w każdej turze. Rozdział [Instalacja i konfiguracja pstack](/guide/01-setup#run-your-first-task) pokazuje, jak go włączyć. Twoje słowa przekazują intencję, a skill zapewnia rzetelność.

### Zmieniaj zadania przez „new task” {#switch-tasks-with-new-task}

Długi czat gromadzi kontekst z ostatniego zadania. Gdy zmieniasz temat, powiedz o tym:

```text
/poteto-mode new task. figure out why the cache entry survives logout. don't change any code yet.
```

„new task” mówi `/poteto-mode`, aby ponownie dopasował playbook zamiast kontynuować poprzedni. „don't change any code yet” przypisuje to zadanie do Investigation. Bez tych dwóch zwrotów tryb działający w trakcie Feature zwykle traktuje twoje pytanie jako kolejny krok tworzenia funkcji.

### Daj pracy równoległej osobną maszynę {#give-parallel-work-its-own-machine}

Jeśli uruchomisz kilku agentów w jednym repozytorium na jednym komputerze, będą rywalizować o drzewo robocze, porty i wyniki budowania. Najczystszą izolację zapewnia [subagent w chmurze](https://cursor.com/docs/subagents#cloud-subagents). Każdy otrzymuje własną maszynę wirtualną i gałąź, więc może instalować zależności, uruchamiać aplikację i nagrywać film z wyniku bez ingerencji w twój komputer. Wpisz `/in-cloud` przed zadaniem lub poproś nadrzędny czat o przekazanie pracy subagentom w chmurze.

Gdy praca musi pozostać lokalna, od razu poproś o worktree:

```text
/poteto-mode new task. branch off <base> in a fresh worktree, then port the parser change there.
```

Każde zadanie we własnej gałęzi i własnym worktree oznacza, że żaden agent nie nadpisuje plików innego. Worktree zajmują dysk i zasoby maszyny, więc laptop obsłuży jednocześnie tylko kilka z nich. [Playbook Opening a PR](/playbooks/opening-a-pr) już pracuje w worktree przy zmianach kodu, więc najczęściej piszesz o tym tylko wtedy, gdy znaczenie ma konkretna wersja bazowa lub lokalizacja.

Worktree się gromadzą. Gdy brakuje miejsca na dysku, zapytaj:

```text
/poteto-mode what's eating my disk? prune the worktrees that are safe to prune.
```

[Playbook Worktree cleanup](/playbooks/worktree-cleanup) klasyfikuje każdy worktree według stanu scalenia, pracy bez commita i czatów, które nadal z niego korzystają. Usuwa tylko to, na co pozwalają te dowody, i zatrzymuje się, czekając na twoją decyzję, przy wszystkim, co zawiera pracę bez commita.

### Zostaw pracę w toku {#leave-it-running}

Gdy odchodzisz, powiedz, co oznacza zakończenie, i odejdź:

```text
/poteto-mode im stepping away. keep going until the migration check reports zero old callers. log your decisions.
```

Praca, którą przejrzysz później, trafia do [`/figure-it-out`](/skills/figure-it-out), który projektuje etapy pracy i prowadzi dziennik decyzji [`/show-me-your-work`](/skills/show-me-your-work). Pełne ustalenia na czas nocnej pracy opisuje rozdział [Praca podczas twojego snu](/guide/07-overnight).

**Pułapka:** nie wymieniaj skilli w prompcie („use /architect, then /arena, then /interrogate...”). Playbook już ustala ich kolejność, a ręcznie napisana sekwencja zwykle zmienia kolejność lub pomija kroki, które playbook by zachował. Podawaj nazwę skilla tylko wtedy, gdy chcesz zmienić konkretny wybór.

Pełne reguły kierowania pracą przeczytasz w samym [`poteto-mode`](/entry/poteto-mode).

Dalej: [Rozumienie kodu](/guide/03-understand).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/02-poteto-mode.md</div>

<<< @/sources/docs/guide/02-poteto-mode.md {md}

</details>
