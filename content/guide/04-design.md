@@pl-guide
**Po co jest.** Pomaga wybrać projekt rozwiązania przed utrwaleniem go w kodzie, porównując kilka wariantów i sprawdzając je na prototypach.

**Kiedy użyć.** Gdy zmiana przekracza granice funkcji, przenosi odpowiedzialność między modułami, obejmuje kilka PR lub gdy trudno będzie ją cofnąć.

**Co daje w praktyce.** Dobierasz zakres projektowania do wielkości zadania. Większość małych zmian nie wymaga dodatkowego projektowania, a większe otrzymują porównanie wariantów, krytyczny przegląd i plan dopiero po ustaleniu projektu.

@@en-guide
**Purpose.** Helps choose a design before it becomes fixed in code, by comparing several options and testing them with prototypes.

**When to use.** When a change crosses function boundaries, moves ownership, spans several PRs, or would be hard to reverse.

**In practice.** You match the amount of design work to the task. Most small changes need no extra design, while larger ones get a comparison of options, a critical review, and a plan written only after the design settles.

@@diagram-1
<FlowDiagram name="arena" />

@@pl
Jedna próba rozwiązania trudnego problemu projektowego utrwala pierwszy kształt, o którym pomyślał model. `/architect` ustala typy i granice przed implementacją. `/arena` wykonuje kilka prób według tych samych instrukcji i łączy najlepsze części. `/interrogate` zleca innym modelom próby zepsucia wyniku. Gdy zadaniem jest pokrycie zakresu, a nie synteza projektu, `/swarm` rozdziela pracę na części lub uruchamia wyścigi i łączy ich wyniki.

Dwa najczęstsze błędy projektowe to przyjęcie pierwszego projektu agenta i dopracowywanie planu, którego nie sprawdził żaden kod. Ta strona rozwiązuje oba. Planujesz za pomocą kodu. Prototypy odpowiadają na otwarte pytania, README lub samouczek wyznacza cel, a pisemny plan powstaje na końcu.

![Trzy roboty przy osobnych stołach kreślą konkurencyjne modele mostu pod panelami /architect, /arena i /interrogate, a robot sędzia z podkładką do pisania przygląda się im sceptycznie.](./images/design.jpg)

### Ustal kształt przez `/architect`

[[copy-code-1]]

[`/architect`](../../skills/architect/SKILL.md) najpierw śledzi każdy system, którego dotyczy zmiana. Następnie szkicuje dwa różne kształty, każdy z typami, sygnaturami i granicami modułów, i wybiera ten, w którym każdy element stanu ma jednego właściciela, każde zadanie ma jeden sposób wykonania, a kod wywołujący musi wiedzieć najmniej. Przy dużym lub spornym projekcie uruchamia `/arena` zamiast samodzielnie szkicować. Jeśli chcesz zobaczyć projekt przed powstaniem jakiegokolwiek kodu, napisz to w prompcie.

Projekt nie jest nienaruszalny po rozpoczęciu pisania kodu. Jeśli to samo obejście stale powraca, `/architect` projektuje rozwiązanie od nowa zamiast je łatać.

### Rozpocznij pracę równoległą przez `/arena`

[[copy-code-2]]

[`/arena`](../../skills/arena/SKILL.md) to ogólne narzędzie działające pod spodem. N subagentów równolegle podejmuje próbę wykonania tych samych instrukcji projektowych lub programistycznych, każdy zapisując wyniki we własnym worktree lub katalogu. Sędzia tylko do odczytu, korzystający z modelu innego dostawcy, ocenia każdego kandydata według kryteriów. Gdy nie można uruchomić modelu innego dostawcy, koordynator pomija sędziego i sam wybiera podstawę. Koordynator czyta każdego kandydata od początku do końca, wybiera podstawę, przenosi do niej najlepsze pomysły przegranych i weryfikuje wynik.

<FlowDiagram name="arena" />

Zespół pochodzi z konfiguracji [`/setup-pstack`](../../skills/setup-pstack/SKILL.md) i możesz go dostosować do konkretnego zadania. Poproś o więcej kandydatów, gdy decyzja jest ważna, a o mniej, gdy nie jest:

[[copy-code-4]]

### Pokryj części zadania i wyścigi przez `/swarm`

[[copy-code-5]]

[`/swarm`](../../skills/swarm/SKILL.md) rozdziela N wykonawców między niezależne części, macierze pokrycia, ścieżki serii testów, obszary rozpoznania lub zadeklarowane warianty wyścigu. Każdy wykonawca otrzymuje własny zakres i kontrolę, a następnie zgłasza `PASS`, `ISSUES` lub `BLOCKED`. Agent nadrzędny czeka na wykonawców i zwraca jeden zwięzły raport z informacją o wszelkich lukach lub wykonawcach, którzy odpadli.

Używaj go, gdy praca równoległa zwiększa pokrycie lub pozwala niezależnym kontrolom rywalizować ze sobą. `/arena` daje każdemu wykonawcy te same instrukcje projektowe lub programistyczne, a następnie wybiera podstawę i przenosi do niej najlepsze części. `/swarm` pokrywa części zadania lub przeprowadza wyścig według z góry określonej reguły wyboru. Nie stosuje procedury wybierania podstawy i przenoszenia do niej elementów.

### Spróbuj zepsuć rozwiązanie przez `/interrogate`

[[copy-code-6]]

[`/interrogate`](../../skills/interrogate/SKILL.md) przekazuje zmianę i jej zamierzenie przeciwnikom działającym na skonfigurowanych modelach, a każdy z nich próbuje ją zepsuć, uruchamiając prawdziwy kod. Przeciwnicy znajdują różne błędy. Ustalenie pozostaje tylko wtedy, gdy ponowne uruchomienie jego polecenia pokazuje błąd naruszający zamierzenie. Raport wymienia każde zweryfikowane ustalenie wraz z przeciwnikami, którzy je znaleźli, następnie to, co każdy przeciwnik odrzucił i dlaczego, i nie wprowadza żadnych zmian.

Przeczytaj też listę odrzuconych ustaleń. Możesz zmienić werdykt.

### Twórz prototypy zamiast dyskutować

Nigdy nie przyjmuj pierwszego projektu. Poproś o kilka i wybierz na podstawie dowodów, które możesz zobaczyć:

[[copy-code-7]]

[Playbook Prototype](../../skills/poteto-mode/playbooks/prototype.md) buduje jednorazowe szkice w katalogu tymczasowym, udostępnia warianty przez jeden przełącznik, uruchamia każdy z nich i zapisuje zrzuty ekranu lub pomiary czasu. Działa też dla zachowania i algorytmów, nie tylko dla UI. Prototypy to planowanie za pomocą kodu. Pozwalają agentowi odpowiedzieć na własne otwarte pytania przez uruchomienie czegoś zamiast pytania ciebie i zostawiają miejsce na opcję, o której byś nie pomyślał.

Ten sam pomysł można rozszerzyć na prawdziwy projekt. Połącz `/architect` z prototypami i zachowaj etap przeglądu:

[[copy-code-8]]

Nie marnuj pracy przeciwników na abstrakcyjny plan. `/interrogate` odrzuca każde ustalenie, którego nie potwierdza uruchomienie, więc plan bez kodu daje im niewiele do zepsucia. Pozwól prototypom rozstrzygnąć pytania, a potem przejrzyj to, co zbudowano.

### Dla współdzielonego kodu najpierw napisz README

W przypadku pakietu lub API, z którego będzie korzystał inny kod, zacznij od dokumentu, który przeczytałby użytkownik:

[[copy-code-9]]

Napisanie najpierw samouczka wymusza spojrzenie z perspektywy kodu wywołującego. Opisujesz API hipotetycznemu użytkownikowi i od tego dochodzisz do implementacji. Dokument staje się też konkretnym celem, względem którego agent sprawdza własną pracę. Wskaż [`/technical-writing`](../../skills/technical-writing/SKILL.md), gdy sam dokument jest ważny, aby samouczek pozostał samouczkiem, a nie zamienił się jednocześnie w dokumentację referencyjną i wyjaśnienie.

### Planuj po ustaleniu projektu

pstack celowo nie ma skilla do planowania. Jeśli jednak chcesz pisemny plan, poproś o niego, gdy projekt będzie ustalony:

[[copy-code-10]]

[Playbook Multi-phase plan](../../skills/poteto-mode/playbooks/multi-phase-plan.md) rozstrzyga pozostałe otwarte pytania za pomocą prototypu, a następnie pisze jedną sekcję dla każdego PR, z których każda kończy się dowodem działania zmiany. Sam zestaw testów zakończony powodzeniem nie jest takim dowodem. Wynikiem jest plan. Playbook go nie implementuje, a wykonanie rozpoczyna się dopiero wtedy, gdy dasz zgodę.

Przy migracji podaj wymagania w prompcie:

[[copy-code-11]]

„bugs included” zapobiega cichemu naprawianiu rzeczy podczas migracji, przez co nie dałoby się porównać starych i nowych wyników. W projekcie trwającym wiele dni możesz na jakiś czas zapisać plan w repozytorium przez commit, aby inni agenci widzieli pracę w toku. Usuń go po dostarczeniu pracy.

### Ile projektowania wymaga dane zadanie?

Możesz się zastanawiać, czy każda zmiana tego wymaga. Nie. Większość zmian nie wymaga niczego z tego. Przybliżona skala:

- Mała, ukończona zmiana, co do której nie masz pewności, wymaga tylko `/interrogate`.
- Zmiana przekraczająca granice funkcji lub przenosząca odpowiedzialność zasługuje na `/architect`, który korzysta z `/arena`, gdy projekt jest duży lub sporny.
- Samodzielna decyzja, przy której pomogłyby niezależne próby, na przykład nazewnictwo, formaty lub algorytm, trafia bezpośrednio do `/arena`.
- Macierz pokrycia, zestaw równoległych kontroli lub wyścig z określonymi wariantami to `/swarm`.
- Otwarte pytanie, na które możesz odpowiedzieć, uruchamiając coś, na przykład dotyczące układu, czasu działania lub podejścia, wymaga prototypu, a nie dyskusji.
- Sporny projekt, którego cofnięcie jest kosztowne, wymaga `/architect`, a przed dostarczeniem `/interrogate`.
- Praca obejmująca kilka PR otrzymuje plan napisany po ustaleniu projektu.

`/poteto-mode` już stosuje tę skalę. Praca przekraczająca granice sama uruchamia `/architect`, więc wywołujesz te skille bezpośrednio głównie wtedy, gdy chcesz dokładniejszej lub mniej dokładnej kontroli niż domyślna.

Dalej: [Budowanie i porządkowanie zmiany](./05-build-and-clean.md).
