@@pl-guide
**Po co jest ten playbook.** Scala PR dopiero po niezależnej weryfikacji. Każdą zmianę uruchamia jak użytkownik agent, który jej nie napisał.

**Kiedy go użyć.** Gdy jeden lub kilka PR ma trafić do głównej gałęzi, zwłaszcza gdy tworzą zależny od siebie stos zmian.

**Co daje w praktyce.** Agent scala ciągłą serię zweryfikowanych PR, zaczynając od najniższego. Przed scaleniem sprawdza, czy kod nie zmienił się od czasu oceny, a po scaleniu potwierdza rzeczywisty stan PR.

@@en-guide
**Purpose.** Merges PRs only after independent verification. Each change is run as a user would run it, by an agent that did not write it.

**When to use it.** When one or more PRs are to land on the main branch, especially when they form a dependent stack of changes.

**What it gives you.** The agent merges a contiguous series of verified PRs, starting from the bottom. Before merging, it checks whether the code has changed since the verdict, and after merging, it confirms the actual state of the PR.

@@pl
### Shipping

**Ty odpowiadasz za to, co zostaje scalone. Zweryfikuj każdy PR niezależnie, scalaj tylko zweryfikowaną serię od początku stosu, a potem nie ingeruj w stos.**

1. **Ustal platformę repozytorium, a następnie zweryfikuj niezależnie każdy PR przed jego scaleniem.** Domyślnym narzędziem jest GitHub CLI (`gh`). Jeśli `command -v origin` zakończy się powodzeniem i Origin potrafi rozpoznać repozytorium, używaj `origin pr` do każdej operacji na PR. W przeciwnym razie pozostań przy `gh` i odnotuj użycie rozwiązania zastępczego. Nigdy nie wymagaj Graphite (`gt`). Jeden weryfikator na PR, za każdym razem agent Cursor w chmurze, uruchamia zmianę tak, jak zrobiłby to użytkownik, za pomocą odpowiedniego skilla sterującego (takiego jak `control-ui` lub `control-cli` z `cursor-team-kit`), porównując wersję nadrzędną z ostatnim commitem, i publikuje w tym PR wynik `PASS`, `PASS+NOTES` lub `FAIL`. Liczy się tylko werdykt agenta, który nie napisał kodu, ponieważ autor sprawdza to, co zamierzał zbudować. Pomyślne CI i zatwierdzający przegląd bota nie są werdyktami, ponieważ żadne z nich nie uruchamia zmiany tak jak użytkownik.
2. **Scalaj tylko ciągłą zweryfikowaną serię zaczynającą się od dołu.** Przechodź w górę od najniższego niescalonego PR i zatrzymaj się na pierwszym, który nie ma `PASS` ani `PASS+NOTES`. PR znajdujące się poniżej tworzą serię, a najwyższy z nich jest jej górną granicą. Zweryfikowany PR znajdujący się nad niezweryfikowanym czeka, ponieważ nie może zostać scalony bez kodu poniżej. PR, którego gałąź ani nie zawiera tego kodu, ani go nie potrzebuje, może przejść na główną gałąź i zostać scalony samodzielnie. Najpierw potrzebuje nowego werdyktu, ponieważ poprzedni werdykt powstał przy obecności tego kodu pod nim, a główna gałąź go nie zawiera.
3. **Sprawdź ponownie, czy werdykty nadal opisują kod.** Werdykt dotyczy zestawu zmian (patch), a rebase łańcucha przenosi każdy PR powyżej na nowy SHA, nie powodując niepowodzenia żadnej kontroli. Zanim zaufasz starszemu werdyktowi, porównaj `git patch-id` dla SHA, którego dotyczył werdykt, z bieżącym ostatnim commitem. Gdy zestawy zmian różnią się tylko testami, dokumentacją lub konfiguracją lintera, wynik danej ścieżki weryfikacji pozostaje ważny, jeśli to, co uruchomiła, buduje się tak samo dla obu SHA, pomijając szum. Szum to różnica, która pojawia się także między dwoma buildami SHA z werdyktu, albo osadzony SHA commita. Zgłoś każdy rodzaj szumu wraz z plikami, aby czytelnik mógł sprawdzić tę decyzję. Sama zmiana nadal otrzymuje nowe kontrole i przegląd, ponieważ stary werdykt jej nie obejmował. Ścieżka weryfikacji bez wyniku budowania, taka jak serwer deweloperski, nie może tego wykazać, więc uruchom ją ponownie i zweryfikuj ponownie wszystko inne, co uległo zmianie.
4. **Scalaj od dołu, po jednym PR.** Zawsze scalaj najniższy niescalony PR z serii za pomocą `origin pr merge <pr>` lub `gh pr merge <pr> --squash`. W Origin zwykłe polecenie scala także każdy PR poniżej wskazanego, a w GitHubie PR, którego bazą nadal jest gałąź nadrzędnego PR, zostaje scalony z tą gałęzią, a nie z główną. Odczytaj ponownie PR, aby poznać wynik (`origin pr view <pr>` lub `gh pr view <pr> --json state,mergedAt,baseRefName`), ponieważ polecenie scalania może zgłosić powodzenie, gdy kolejka scalania jedynie dodała PR do kolejki, a zlecone automatyczne scalenie nie jest scaleniem. Scalony PR ma stan scalonego, a jego bazą jest główna gałąź, nie gałąź nadrzędnego PR. Włączaj `--auto` (scalanie po osiągnięciu gotowości w Origin lub automatyczne scalanie w GitHubie) tylko dla PR, którego werdykt obejmuje jego bieżący ostatni commit, ponieważ scala on dowolny ostatni commit, który osiągnie gotowość. Po scaleniu zmień bazę PR, który opierał się na scalonej gałęzi, na główną gałąź (`origin pr edit <pr> --base <trunk>` lub `gh pr edit <pr> --base <trunk>`), przenieś jego zmiany na wynik scalenia i wypchnij je z `--force-with-lease`. Werdykt dotyczy zestawu zmian, a nie jego commitów, więc o zachowaniu ważności werdyktu decyduje reguła patch-id z kroku 3. Scal go, gdy przejdzie kontrole, a jego werdykt pozostanie ważny.
5. **Nie ingeruj w stos podczas scalania.** Przeniesienie następnego PR z kroku 4 jest jedyną zmianą gałęzi lub bazy, ponieważ scalenie obejmuje to, co gałąź i baza zawierają w danym momencie, niezależnie od werdyktu. W GitHubie obserwuj serię za pomocą `scripts/watch-pr/watch-pr --queued-stack` w ramach `/loop`, aż zgłosi `COMPLETE` na górnej granicy. Przekaż numery PR z serii, od dołu do góry, w `--stack-prs` i przekazuj tę samą listę przy każdym ponownym uruchomieniu procesu monitorującego. W Origin odczytuj ponownie bieżący PR za pomocą `origin pr view <pr> --checks` za każdym razem, gdy `origin pr checks <pr> --watch` zakończy działanie, aż PR na górnej granicy będzie scalony. Zmiana bazy na główną gałąź po scaleniu nadrzędnego PR jest oczekiwana, a nie uszkodzeniem do naprawy. Jeśli scalanie utknie, ustal dlaczego, zanim cokolwiek zmienisz.
6. **Zatrzymaj się na górnej granicy.** Rozszerzenie serii wymaga nowych werdyktów, więc oznacza nowe przejście od kroku 1.

**Odpowiedź:** zweryfikowana seria i jej górna granica, werdykt każdego PR i jego autor, co scalono i jak to potwierdzono oraz czego wymaga następna luka.

@@pl-after
Zobacz też: [Pilnowanie PR](site:playbooks/babysit), [Autopilot dla stosu zmian](site:playbooks/autopilot-stack), [Udowodnij, że działa](site:principles/prove-it-works).

@@en-after
See also: [Babysit](site:playbooks/babysit), [Autopilot-stack](site:playbooks/autopilot-stack), [Prove It Works](site:principles/prove-it-works).

