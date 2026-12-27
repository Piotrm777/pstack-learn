@@pl-guide
**Po co jest.** Pokazuje, jak opisać typowe zadania programistyczne i jak oczyścić kod, tekst oraz komentarze przed przeglądem.

**Kiedy użyć.** Przy naprawie błędu, dodawaniu funkcji, refaktoryzacji, poprawie wydajności i przed każdym commitem.

**Co daje w praktyce.** W prompcie podajesz obserwacje i ograniczenia, a playbook dodaje wymagane kontrole. Do przeglądu trafia diff bez zbędnych komentarzy, nieuzasadnionych zabezpieczeń i zmian niezwiązanych z zadaniem.

@@en-guide
**Purpose.** Shows how to describe common coding tasks and how to clean up code, prose, and comments before review.

**When to use.** When fixing a bug, adding a feature, refactoring, improving performance, and before every commit.

**In practice.** Your prompt states observations and constraints, and the playbook adds the required checks. Reviewers receive a diff without unnecessary comments, unsupported guards, or unrelated changes.

@@pl
Playbooki do budowania kodu łączy jedna dyscyplina. Powiedz, co zaobserwowałeś, i pozwól playbookowi wymagać dowodów. Ta strona pokazuje, co umieścić w prompcie dla każdego typowego zadania budowania kodu, a następnie opisuje nawyk porządkowania, dzięki któremu diffy pozostają łatwe do przeglądu.

### W prompcie dla każdego playbooka podaj to, co wiesz

Prompt dotyczący błędu opisuje objaw i prosi najpierw o odtworzenie błędu:

[[copy-code-1]]

Prompt dotyczący nowej funkcji opisuje zachowanie i to, co nie może się zmienić:

[[copy-code-2]]

Prompt dotyczący refaktoryzacji utrwala zachowanie przed zmianą struktury:

[[copy-code-3]]

Prompt dotyczący wydajności podaje pomiar, a nie wrażenie:

[[copy-code-4]]

Każdy z nich trafia do swojego playbooka ([Bug fix](../../skills/poteto-mode/playbooks/bug-fix.md), [Feature](../../skills/poteto-mode/playbooks/feature.md), [Refactoring](../../skills/poteto-mode/playbooks/refactoring.md), [Perf issue](../../skills/poteto-mode/playbooks/perf-issue.md)), a playbook dostarcza kroki, których nie wpisałeś: odtwórz błąd przed naprawą, określ strukturę danych przed implementacją, utrwal zachowanie przed przebudową, profiluj przed optymalizacją.

Do systematycznej poprawy jednej liczby służy [playbook Hillclimb](../../skills/poteto-mode/playbooks/hillclimb.md). Podaj mu metrykę, cel i minimalną liczbę prób, a będzie sprawdzał po jednej hipotezie przy niezmiennym harnessie pomiarowym. Zachowuje poprawę i wycofuje wszystko inne.

Oba playbooki dotyczące wydajności sprawdzają swoje liczby przez [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md). Perf issue sprawdza pomiar bazowy i każdą kolejną liczbę, a Hillclimb sprawdza swój harness przed jego zamrożeniem. Rozdział [Weryfikacja i dostarczanie zmian](./06-verify-and-ship.md#vet-a-measured-number-with-benchmark-checklist) pokazuje, kiedy wpisać to polecenie samodzielnie.

Czasami chcesz poznać przyczynę przed jakąkolwiek naprawą. Przy objawie występującym na żywo, takim jak wyciek, zużycie procesora w stanie bezczynności lub zakłócenie wizualne, [playbook Runtime forensics](../../skills/poteto-mode/playbooks/runtime-forensics.md) dodaje instrumentację do działającego procesu. Przy już zapisanym profilu [playbook Trace forensics](../../skills/poteto-mode/playbooks/trace-forensics.md) czyta zapisany materiał i przypisuje najbardziej obciążającą ramkę do kodu źródłowego. Oba zwracają diagnozę, a nie poprawkę:

[[copy-code-5]]

### Najpierw napisz test zakończony niepowodzeniem przez `/tdd`

Gdy błąd można tanio przetestować lokalnie, cały prompt może składać się z dwóch słów:

[[copy-code-6]]

W danym kontekście to wystarczy. [`/tdd`](../../skills/tdd/SKILL.md) pisze najmniejszy test, który kończy się niepowodzeniem z zamierzonego powodu, następnie poprawkę, a potem ponownie uruchamia test. Jeśli test wymagałby rozbudowanej konfiguracji harnessa lub kruchych atrap, skill informuje o tym i zamiast tego używa najbliższej kontroli, którą da się uruchomić. Nie wymuszaj testu tam, gdzie prawdziwe polecenie jest mocniejszym dowodem.

### Wczytaj reguły TypeScript po nazwie

[`typescript-best-practices`](../../skills/typescript-best-practices/SKILL.md) zamienia zasady systemu typów w konkretne reguły: unie rozróżnialne, `unknown` na granicach, uwzględnianie wszystkich wariantów, typy wyprowadzone ze schematów. Nie wczytuje się samodzielnie, więc wpisz `/typescript-best-practices`, gdy zadanie dotyczy plików `.ts` lub `.tsx`.

### Posprzątaj przed commitem

[Playbook Opening a PR](../../skills/poteto-mode/playbooks/opening-a-pr.md) uruchamia `/deslop` na diffie przed każdym commitem, a poteto-mode stosuje [`/unslop`](../../skills/unslop/SKILL.md) do opisu PR i treści opisów commitów. `/deslop` znajduje się we wtyczce `cursor-team-kit`, a nie w pstack. Jeśli go nie masz, poproś o ten sam rezultat prostymi słowami: usuń komentarze opisujące oczywiste działania, nieuzasadnione warunki zabezpieczające, martwe ścieżki zgodności i niepowiązane edycje.

W przypadku tekstu `/unslop` przyjmuje wskazanie tego, co poprawić, oraz wszelkie dodatkowe reguły:

[[copy-code-7]]

Wypracujesz własne skróty. Skill dobrze odczytuje intencję ze zwięzłych promptów takich jak `unslop that, tighten it`.

### Usuń komentarze przez `/no-comments`

Komentarze wymagają osobnego przeglądu, i to nie przez agenta, który je napisał. Autor broni swoich komentarzy tak, jak ty broniłbyś swoich. Dlatego przed przeglądem przekaż je komuś, kto spojrzy na nie świeżym okiem:

[[copy-code-8]]

[`/no-comments`](../../skills/no-comments/SKILL.md) uruchamia [Comment Sicko](../../agents/comment-sicko.md), recenzenta tylko do odczytu z krótką listą komentarzy do zachowania: nagłówki licencyjne, komentarze dokumentacyjne publicznego API, odnośniki wyjaśniające to, czego nie może wyjaśnić kod, oraz zachowanie wymuszone przez zewnętrzną zależność, której nie możesz zmienić. Wszystko inne znika. Zaskoczenie we własnym kodzie nie otrzymuje takiego wyjątku. Komentarz wraca jako oznaczenie potrzeby refaktoryzacji, a `/no-comments` naprawia zaakceptowane oznaczenia, usuwając ich przyczynę źródłową. Gdy komentarz deklaruje ograniczenie, na przykład „do not remove”, skill proponuje zapisanie tego twierdzenia jako typu, testu lub reguły lintera. W obu przypadkach komentarz zostaje usunięty.

Warto pamiętać o podziale pracy. `/deslop` usuwa fuszerkę z kodu, `/unslop` usuwa ją z tekstu, a `/no-comments` przekazuje komentarze recenzentowi, który ich nie napisał.

**Pułapka:** porządki nie są opcjonalnym upiększaniem. Diff z komentarzami opisującymi oczywiste działania i zbędnym kodem defensywnym wygląda dla recenzentów na niedokończony, a w dodatkowym kodzie kryje się następny błąd. Jeśli diff wydaje się rozdęty, napisz `deslop it` przed commitem, a nie dopiero po uwadze z przeglądu.

Dalej: [Weryfikacja i dostarczanie zmian](./06-verify-and-ship.md).
