@@pl-guide
**Po co jest ten playbook.** Odzyskuje miejsce na dysku, usuwając nieużywane worktree Git, symulatory i pamięci podręczne. Chroni przy tym pracę, która nadal trwa lub nie została zapisana w commitach.

**Kiedy go użyć.** Gdy po wielu równoległych zadaniach zostało dużo katalogów roboczych albo zaczyna brakować miejsca na dysku.

**Co daje w praktyce.** Agent najpierw sporządza spis i porównuje go z przypiętymi oraz aktywnymi rozmowami. Przed usunięciem zmian niezapisanych w commitach pokazuje diff i czeka na decyzję. Na końcu podaje, ile miejsca odzyskał.

@@en-guide
**Purpose.** Reclaims disk space by removing unused Git worktrees, simulators, and caches. It protects work that is still in progress or has not been committed.

**When to use it.** When many parallel tasks have left behind working directories, or disk space is running low.

**What it gives you.** The agent first takes an inventory and compares it with pinned and active chats. Before deleting uncommitted changes, it shows the diff and waits for a decision. At the end, it reports how much space it reclaimed.

@@pl
### Worktree and simulator cleanup

1. Zapisz stan początkowy i przeprowadź audyt. Zapisz wynik `df -h /`, a następnie uruchom `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]` (principle-build-the-lever). Bez `-b` skrypt sprawdza stan `MERGED` względem `origin/HEAD`, więc przekaż `-b origin/<branch>`, gdy PR są kierowane do innej gałęzi. Skrypt odczytuje ścieżki z `git worktree list`, nigdy nie są one wpisywane ręcznie, ponieważ ręcznie wpisane `myrepo-worktrees/x` pomija worktree (osobny katalog roboczy Git) znajdujący się w `.cursor/worktrees/myrepo/x` (principle-encode-lessons-in-structure). Klasyfikuje każdy worktree według rozmiaru, wieku, stanu scalenia, pracy niezapisanej w commitach, stanu PR i najnowszego czatu, który z niego korzystał, a następnie sugeruje kategorię. Przeszukiwanie transkrypcji jest wolne, więc uruchom je w tle.
2. Kategoria jest wskazówką, a nie pozwoleniem. Rzeczywistym źródłem informacji są przypięte i aktywne czaty (principle-prove-it-works). Uzyskaj ten zestaw od użytkownika lub z paska bocznego i porównaj z nim każdego kandydata. Zdarzyło się, że narzędzie oznaczyło jako `safe` worktree przypięty przez użytkownika, więc pierwszeństwo ma zestaw przypiętych czatów.
3. Przed usunięciem zweryfikuj użycie. Dla każdego wiersza `verify-recent-chat` lub wszystkiego, co budzi wątpliwości, rozdziel między subagenty czytanie transkrypcji, aby zgłosiły, czy czat jest przypięty lub trwa i których worktree dotyczy (principle-guard-the-context-window, transkrypcje są obszerne). Przypięty czat tworzy przez subagenty działające w tle drzewa dla porównań w arena i odtwarzania błędów w sąsiednich worktree, a te są używane nawet wtedy, gdy ich nazwy nigdy nie pojawiają się na pasku bocznym. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
4. Wstrzymaj się przed nieodwracalną utratą danych. `wip:N` oznacza N śledzonych edycji niezapisanych w commitach. Najpierw pokaż diff i uzyskaj decyzję, ponieważ usunięty czysty worktree można odzyskać z jego gałęzi, ale praca niezapisana w commitach przepada. `scratch:N` oznacza nieśledzone pliki jednorazowe, które można bezpiecznie usunąć, ale wymień te pliki. Zgodnie z sekcją Autonomy usuwanie czystych, scalonych i nieużywanych worktree odbywa się bez zatrzymania. Przy `wip` i używanych worktree wstrzymaj się.
5. Usuń potwierdzony zestaw. Dla każdej ścieżki wykonaj `git worktree remove --force <path>`. Jeśli katalog pozostanie z powodu ignorowanych artefaktów budowania, usuń go przez `rm -rf`, a następnie wykonaj `git worktree prune`. Referencje gałęzi pozostają, więc żadne commity nie zostaną utracone. Potwierdź wynik przez `df -h /` i ponownie wyświetl listę.
6. Symulatory i inne sposoby odzyskiwania miejsca. Symulatory zwykle dają kolejny największy zysk. Użyj `xcrun simctl --set testing delete all` (klony XCTestDevices), `xcrun simctl delete unavailable` oraz `xcrun simctl runtime list`, a następnie `runtime delete <id>` dla starych środowisk uruchomieniowych. W razie potrzeby więcej miejsc: `DerivedData` i `iOS DeviceSupport` z Xcode, `~/Library/Application Support/Cursor` (`state.vscdb.backup` oraz `snapshots/roots/<root>`, gdzie `<root>` nazwany od folderu otwartego jako obszar roboczy nadmiernie rośnie), pamięci podręczne pakietów (pnpm, uv, brew, yarn). Czyść tylko te pamięci podręczne, co do których użytkownik nie powiedział, że należy je zachować.

To jedyny playbook, który usuwa dane użytkownika bez code review, które mogłoby wychwycić pomyłkę, dlatego powyższe kontrole zastępują przegląd.

**Odpowiedź:** wynik `df -h /` przed i po wraz z odzyskanym miejscem, usunięte worktree oraz jednolinijkowe uzasadnienie dla każdego zachowanego (który czat go używa albo jaka praca nie została zapisana w commitach).

@@pl-after
Zobacz też: [Zbuduj narzędzie](site:principles/build-the-lever), [Udowodnij, że działa](site:principles/prove-it-works), [Zapisuj wnioski w strukturze](site:principles/encode-lessons-in-structure).

@@en-after
See also: [Build the Lever](site:principles/build-the-lever), [Prove It Works](site:principles/prove-it-works), [Encode Lessons in Structure](site:principles/encode-lessons-in-structure).

