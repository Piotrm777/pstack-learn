@@pl-guide
**Po co jest.** Przedstawia cel pstack, sposób instalacji i katalog wszystkich playbooków, skilli oraz zasad.

**Kiedy użyć.** Przy pierwszej instalacji lub wtedy, gdy chcesz sprawdzić, do czego służy konkretny skill albo playbook.

**Co daje w praktyce.** Po dwóch krokach możesz rozpocząć pracę: skonfiguruj modele przez `/setup-pstack`, a następnie zaczynaj zadania od `/poteto-mode`.

@@en-guide
**Purpose.** Introduces the purpose of pstack, explains installation, and catalogs all playbooks, skills, and principles.

**When to use.** When installing pstack for the first time, or when checking what a particular skill or playbook does.

**In practice.** You can start in two steps: configure your models with `/setup-pstack`, then begin tasks with `/poteto-mode`.

@@pl
jestem [poteto](https://x.com/poteto). nie jestem prezesem ani dyrektorem generalnym, ale pracowałem z milionami linii kodu w Meta, Netflix i Cursor. należę też do głównego zespołu react, w którym pomagam tworzyć i utrzymywać react compiler.

coraz więcej osób uważa, że ai pisze zbyt dużo byle jakiego kodu. zgadzam się. nie chcę dostarczać oprogramowania jak zespół dwudziestu producentów fuszerki. wydajność bez jakości nie jest celem, do którego dążę. jeśli chcesz działać szybko, najpierw zagłęb się w problem.

**pstack jest moją odpowiedzią.** to te same skille, których używam codziennie, aby dostarczać wysokiej jakości kod w Cursor. zmieniają cursor w prawdziwy zespół inżynierski. celem nie jest maksymalizacja liczby linii kodu, wręcz przeciwnie. pstack pomaga pisać mniej kodu, ale lepszej jakości.

**pstack daje ci pracę równoległą bez obaw.** kiedy możesz dogłębnie pracować z jednym agentem i ufać, że napisze dobry kod, który da się zweryfikować, możesz naprawdę pewnie prowadzić prace równolegle. uruchom wielu agentów z `poteto-mode` i zaufaj, że zastosują w swojej pracy rygorystyczne zasady inżynierii.

**cursor łączy to, co najlepsze.** każdy najnowocześniejszy model ma swoje mocne i słabe strony. z pstack używaj dowolnego modelu. wiele moich skilli korzysta z procesów pracy z udziałem kilku modeli, aby wykorzystać unikalne zalety każdego z nich.

zrób fork. ulepszaj. dostosuj do siebie. zapraszam do przesyłania PR!

### instalacja

[[copy-code-1]]

w claude code:

[[copy-code-2]]

claude code pozostawia automatyczne aktualizacje wyłączone dla zewnętrznych katalogów wtyczek, więc pstack pozostaje w zainstalowanej wersji. aby je włączyć, uruchom `/plugin`, otwórz kartę **marketplaces**, wybierz `cursor-plugins` i kliknij **enable auto-update**. aby jednorazowo zaktualizować ręcznie, uruchom `claude plugin update pstack@cursor-plugins`.

claude code dodaje przedrostek do poleceń i agentów wtyczki, więc `/poteto-mode` to `/pstack:poteto-mode`. [adapter claude code](./docs/harness/claude-code.md) przypisuje odpowiedniki wszystkim pozostałym nazwom z cursora. w claude code `/pstack:setup-pstack` zapisuje wybrane modele w `~/.claude/rules/pstack-models.md`, a krok wymagający funkcji dostępnej tylko w cursorze, takiej jak bugbot lub automatyzacje, jest pomijany z jednozdaniową informacją.

claude code instaluje wygenerowaną kopię pstack, łącznie z tym plikiem readme i przewodnikiem, `harness/pstack/`](https://github.com/cursor/plugins/tree/main/harness/pstack) w katalogu głównym repozytorium. po zmianie pstack uruchom `node scripts/generate-pstack-harness-trees.mjs` z katalogu głównego repozytorium i zatwierdź wynik commitem. ci kończy się niepowodzeniem, dopóki wygenerowana kopia jest nieaktualna.

### pierwsze kroki

dwa kroki:

1. uruchom [`/setup-pstack`](./skills/setup-pstack/SKILL.md), wybierz budżet rozumowania i modele, których chcesz używać.
2. używaj [`/poteto-mode`](./skills/poteto-mode/SKILL.md) zawsze, gdy robisz coś, co wymaga rzetelności.

jesteś tu pierwszy raz? [przewodnik po pstack](./docs/guide/README.md) przeprowadzi cię przez pierwsze prawdziwe zadanie, od konfiguracji i pisania promptów po weryfikację i pracę przez noc. utknąłeś lub nie wiesz, który skill pasuje? zapytaj [`/poteto-help`](./skills/poteto-help/SKILL.md).

to wszystko. pozostałe skille przydają się w określonych sytuacjach, a skill trybu używa ich za ciebie w razie potrzeby. w ustawieniach domyślnych delegowane zadania dotyczące kodu (nowa funkcja, refaktoryzacja, naprawa błędu, wydajność, stopniowa poprawa wyników), teksty i ocena trafiają do opus 5.5 na poziomie xhigh, a żadna rola nie działa powyżej xhigh. poza zespołem przeglądu fable 5.2 działa tylko wtedy, gdy go wskażesz lub po niepowodzeniu dwóch uruchomień opus 5.5 z tymi samymi instrukcjami. domyślny zespół to fable 5.2 / opus 5.5 / gemini 4 neon. [`/setup-pstack`](./skills/setup-pstack/SKILL.md) pozwala zmienić każde z tych ustawień.

### używanie

używaj [`/poteto-mode`](./skills/poteto-mode/SKILL.md) na początku zadania. czyta twoje polecenie, wybiera jeden z playbooków i uruchamia pozostałe skille, gdy wymagają tego kolejne kroki.

wybierz `/poteto-mode` z menu `/`, zanim wpiszesz zadanie, aby cursor dołączył skill do wiadomości.

#### po prostu używaj [`/poteto-mode`](./skills/poteto-mode/SKILL.md)

ten skill to główne uproszczenie. używam go zawsze, gdy potrzebuję, aby agent wykonał rzetelną pracę inżynierską. zawiera dwadzieścia dwa playbooki:

[[copy-code-3]]

[[copy-code-4]]

<details>
<summary>dwadzieścia dwa playbooki</summary>

| playbook | zastosowanie |
|---|---|
| [investigation](./skills/poteto-mode/playbooks/investigation.md) | pytanie bez wprowadzania zmian. jak działa x, dlaczego y zbudowano w ten sposób, czy mamy pewność. |
| [bug fix](./skills/poteto-mode/playbooks/bug-fix.md) | odtwórz błąd, znajdź jego przyczynę źródłową i napraw go na podstawie dowodów z działania programu. |
| [perf](./skills/poteto-mode/playbooks/perf-issue.md) | prześledź zmierzone spowolnienie i popraw wydajność względem pomiaru bazowego. |
| [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md) | systematyczna, naukowa poprawa jednej metryki w kierunku celu, przez kolejne hipotezy z pomiarem przed zmianą i po niej oraz jeden commit na każdą zaakceptowaną poprawę. |
| [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md) | zdiagnozuj objaw występujący podczas działania programu (wyciek, zużycie procesora w stanie bezczynności, zakłócenie) na podstawie instrumentacji. |
| [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md) | zdiagnozuj zapisany materiał z profilowania (cpuprofile, ślad wykonania, spindump, migawka sterty). |
| [feature](./skills/poteto-mode/playbooks/feature.md) | nowe lub zmienione zachowanie, budowane na podstawie określonej struktury danych. |
| [refactoring](./skills/poteto-mode/playbooks/refactoring.md) | zmiana struktury lub kształtu kodu zachowująca jego zachowanie. |
| [prototype](./skills/poteto-mode/playbooks/prototype.md) | jednorazowy szkic pozwalający tanio podjąć decyzję projektową lub dotyczącą zachowania albo rozstrzygnąć wybór między wariantami przez obserwację. |
| [visual parity](./skills/poteto-mode/playbooks/visual-parity.md) | zgodność interfejsu dwóch implementacji co do piksela. |
| [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md) | pisanie lub edytowanie SKILL.md. |
| [eval](./skills/poteto-mode/playbooks/eval.md) | sprawdź w ślepej próbie, jak zmiana skilla lub promptu wpływa na zachowanie agenta. |
| [babysit](./skills/poteto-mode/playbooks/babysit.md) | doprowadź PR lub stos zmian do gotowości do scalenia: konflikty, wątki przeglądu, ci. |
| [shipping](./skills/poteto-mode/playbooks/shipping.md) | niezależnie zweryfikuj stos zmian, który przeszedł kontrole, a następnie scal ciągłą serię zweryfikowanych zmian od dołu, domyślnie przez github lub przez origin, jeśli jest dostępny. |
| [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md) | doprowadź długie zadanie do końca bez zatrzymywania się. |
| [autopilot-full](./skills/poteto-mode/playbooks/autopilot-full.md) | doprowadź niezależne PR do scalenia, z jednym właścicielem każdego PR. grupa agentów weryfikuje każdy gotowy commit, a każda późniejsza zmiana poprawki przechodzi nową kontrolę. |
| [autopilot-stack](./skills/poteto-mode/playbooks/autopilot-stack.md) | autopilot-full bez scalania. zbuduj i zweryfikuj PR, aby operator je przejrzał i scalił; układaj PR tylko na tym PR, na którym się opiera. |
| [session pickup](./skills/poteto-mode/playbooks/session-pickup.md) | wznów lub przejmij rozpoczętą pracę poprzedniego agenta. |
| [pause safely](./skills/poteto-mode/playbooks/pause-safely.md) | w uporządkowany sposób wstrzymaj rozpoczętą pracę, aby można ją było później wznowić. |
| [multi-phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md) | praca obejmująca wiele etapów lub stos PR. |
| [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md) | odzyskaj miejsce na dysku, usuwając scalone lub porzucone worktree i nieaktualne symulatory ios, z zachowaniem zabezpieczeń. |
| [opening a pr](./skills/poteto-mode/playbooks/opening-a-pr.md) | otwórz gotowy PR z małych, uporządkowanych commitów, z tytułem zgodnym z conventional commits i treścią w formie zwięzłej informacji. wywoływany na końcu każdego innego playbooka. |

</details>

po wywołaniu:

1. dopasowuje zadanie do [playbooka](./skills/poteto-mode/playbooks/) i otwiera listę zadań, której pierwsze pozycje to dosłownie skopiowane kroki tego playbooka.
2. kieruje pracę do pozostałych skilli w miarę wykonywania kroków.
3. pisze staranne odpowiedzi dostosowane do potrzeb użytkownika i osoby utrzymującej kod.

pełne reguły i playbooki znajdują się w [`skills/poteto-mode/SKILL.md`](./skills/poteto-mode/SKILL.md).

aby [`/poteto-mode`](./skills/poteto-mode/SKILL.md) pozostał aktywny w kolejnych turach, wybierz go z menu `/` i naciśnij option+enter (mac) lub alt+enter (windows) zamiast enter. dzięki temu stanie się [trybem niestandardowym](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode), który cursor udostępnia w oknie agentów i w cli. pozostaje w kontekście w każdej turze, dopóki nie wyjdziesz z tego trybu. zwykłe naciśnięcie enter dołącza go tylko do jednej wiadomości.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) bardzo dobrze współpracuje z poleceniem `/loop` w cursorze. możesz zlecić cursorowi wielogodzinną pracę bez utraty rzetelności.

### skille

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) uruchamia większość z nich za ciebie, gdy wymaga tego dany krok (`why`, `architect`, `arena`, `swarm`, `interrogate`, `unslop`, `no-comments`, `technical-writing`, `tdd` oraz zasady). poniższa tabela przydaje się, gdy chcesz wywołać któryś bezpośrednio:

[[copy-code-5]]

[[copy-code-6]]

<details>
<summary>wszystkie skille</summary>

| skill | używaj, gdy |
|---|---|
| [`/poteto-mode`](./skills/poteto-mode/SKILL.md) | domyślny punkt wejścia dla każdego nietrywialnego zadania. |
| [`/poteto-help`](./skills/poteto-help/SKILL.md) | zaczynasz z pstack lub nie wiesz, który skill, playbook albo zasada pasuje. ustala, co próbujesz zrobić, odpowiada na tę część i daje ci prompt do wpisania. działa tylko wtedy, gdy wpiszesz `/poteto-help`. |
| [`/in-your-own-words`](./skills/in-your-own-words/SKILL.md) | chcesz, aby agent przed rozpoczęciem powtórzył twój cel i opis problemu. działa tylko wtedy, gdy wpiszesz `/in-your-own-words`. |
| [`/sharpen`](./skills/sharpen/SKILL.md) | chcesz przed wysłaniem pogłębić prompt, a nie go rozbudować: co zrobiłby wybitny profesjonalista, o co nie poprosiłeś, od jakich materiałów źródłowych by zaczął, jakich metod i narzędzi by użył oraz jaka zewnętrzna kontrola potwierdziłaby poprawność wyniku. zwraca przepisany prompt, który prosi agenta o przygotowanie prototypu dla każdego wyboru, który można rozstrzygnąć eksperymentem, a wybory dotyczące produktu i preferencji pozostawia tobie. nie wykonuje zadania. działa tylko wtedy, gdy wpiszesz `/sharpen`. |
| [`/reframe`](./skills/reframe/SKILL.md) | nie potrafisz nazwać tego, co budujesz, więc nie możesz jasno poprosić o to agenta. zaczyna od twoich plików i twoich własnych słów. jeśli mogą opisywać więcej niż jeden problem, wymienia dwa lub trzy możliwe, podaje oznakę odróżniającą każdy z nich i wybiera najbardziej prawdopodobny. następnie podaje od 8 do 12 specjalistycznych terminów uporządkowanych według tego, jak bardzo zmieniłyby to, co budujesz; każdy wiąże z częścią twojego opisu, którą nazywa, oraz z prawdziwym projektem, którego odnośnik sprawdził. zapożycza terminy z 2 lub 3 sąsiednich dziedzin, które rozwiązały ten sam problem pod innymi nazwami, wskazuje, gdzie każda analogia przestaje działać, a potem przepisuje twój opis z użyciem nowych słów. działa tylko wtedy, gdy wpiszesz `/reframe`. |
| [`/how`](./skills/how/SKILL.md) | chcesz poznać krok po kroku działanie podsystemu. |
| [`/why`](./skills/why/SKILL.md) | chcesz wiedzieć, dlaczego coś zbudowano w ten sposób. odpowiada na podstawie zapisanej historii, a nie kodu: commitów i dyskusji w PR, które wprowadziły dane rozwiązanie i każdą późniejszą zmianę, oraz innych źródeł, gdy tych śladów jest mało. cytuje to, co napisali autorzy, oznacza własne wnioski i mówi, na co zapisana historia nie odpowiada. |
| [`/recall`](./skills/recall/SKILL.md) | zaczynasz lub wznawiasz pracę i chcesz odtworzyć ostatni kontekst danego tematu z własnej historii czatów i wspólnych zapisów, w postaci zwięzłej informacji o bieżącym stanie. |
| [`/ketchup`](./skills/ketchup/SKILL.md) | chcesz wiedzieć, co zmieniło się w tym czacie od twojej ostatniej wiadomości, prostymi słowami i za pomocą małych elementów wizualnych, z wymienieniem każdej sprawy czekającej na ciebie w sposób pozwalający podjąć decyzję na podstawie samej odpowiedzi, nawet jeśli przez to odpowiedź będzie długa. |
| [`/ketchup-video`](./skills/ketchup-video/SKILL.md) | chcesz otrzymać podsumowanie z `/ketchup` jako krótki film ze slajdami i napisami, a pod nim tekstową listę decyzji czekających na ciebie. |
| [`/blast-radius`](./skills/blast-radius/SKILL.md) | masz zmianę, która wygląda na małą, i chcesz wiedzieć, co jeszcze może zepsuć; jeden fakt, dzięki któremu zmiana jest bezpieczna, ma zostać udowodniony przez uruchomienie kodu, a nie tylko zadeklarowany. |
| [`/architect`](./skills/architect/SKILL.md) | zamierzasz napisać kod przekraczający granicę funkcji i chcesz najpierw ustalić sposób użycia przez kod wywołujący, typy i kształt modułu. |
| [`/arena`](./skills/arena/SKILL.md) | chcesz N równoległych prób wykonania tego samego zadania, a następnie połączyć najlepsze części każdej z nich. |
| [`/swarm`](./skills/swarm/SKILL.md) | chcesz N równoległych wykonawców pracujących nad różnymi częściami lub konkurujących ze sobą, a następnie jeden zbiorczy raport. |
| [`/interrogate`](./skills/interrogate/SKILL.md) | masz diff i chcesz, aby różne modele próbowały go zepsuć, zachowując tylko ustalenia potwierdzone uruchomieniem. |
| [`/automate-me`](./skills/automate-me/SKILL.md) | chcesz własny skill `-mode`, opracowany na podstawie tego, jak faktycznie pracowałeś. |
| [`/make-bot-ui`](./skills/make-bot-ui/SKILL.md) | chcesz stronę lub panel, którego przyciski wybudzają Grok Bot przez webhook, łącznie z przekazaniem klucza nadawcy i konfiguracją Tailscale. |
| [`/setup-pstack`](./skills/setup-pstack/SKILL.md) | chcesz wybrać modele używane przez pstack dla poszczególnych ról. wykrywa twoje modele i zapisuje regułę konfiguracji. |
| [`/reflect`](./skills/reflect/SKILL.md) | zakończono długie zadanie i chcesz zapisać wypracowany sposób działania jako zmianę w skillu. |
| [`/correct`](./skills/correct/SKILL.md) | stale poprawiasz agentów za te same błędy. przeszukuje historię w poszukiwaniu klas błędów, naprawia każdą na najwyższym skutecznym poziomie (architektura, następnie typy, linter i ci, potem testy, a dokumentacja na końcu) i prowadzi tabelę przypisującą każdej regule mechanizm, który ją egzekwuje. |
| [`/show-me-your-work`](./skills/show-me-your-work/SKILL.md) | chcesz mieć zapis decyzji, który można przejrzeć. zapisuje decyzje w pliku tsv, który możesz zapisać commitem. |
| [`/create-verification-skill`](./skills/create-verification-skill/SKILL.md) | twój projekt nie ma skryptowego sposobu udowodnienia zachowania aplikacji. generuje lokalny dla projektu skill weryfikacyjny z mapą funkcji, dla dowolnego języka lub platformy. |
| [`/maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md) | mapa funkcji twojego skilla weryfikacyjnego odbiega od aplikacji. przegląd kodu źródłowego + jeden przebieg na żywo, najwyżej jeden PR z udowodnionymi poprawkami. |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | testy nie docierają do przypadku, który psuje obsługę wyścigów, ponowień, automatu stanów, parsera lub niebezpiecznego kodu. weryfikuje jedną właściwość odpowiednim narzędziem i generuje lokalny dla projektu skill, który sprawdza ją ponownie przy każdej zmianie. |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | kod objęty weryfikacją formalną zmienił się od ostatniego sprawdzenia. aktualizuje model, harness lub właściwości, aby odpowiadały kodowi, uruchamia ponownie weryfikację i mówi, czy każde niepowodzenie wynika z rozbieżności w weryfikacji, czy z błędu w kodzie. |
| [`/statechart`](./skills/statechart/SKILL.md) | osoba odpowiedzialna za zachowanie lub dowód musi je zobaczyć, a nie czytać specyfikację. sprawdza model tla+ lub dowód lean 4, rysuje go w mermaid, oznacza każde naruszenie reguły lub nieudowodnioną lukę i podaje najkrótszą drogę do każdego z nich. |
| [`/unslop`](./skills/unslop/SKILL.md) | porządkujesz tekst. usuwa cechy charakterystyczne dla tekstu pisanego przez AI. |
| [`/bro`](./skills/bro/SKILL.md) | chcesz, aby ostatnia wiadomość została powtórzona prostym ludzkim językiem, bez żargonu. |
| [`/technical-writing`](./skills/technical-writing/SKILL.md) | wielowarstwowy standard dokumentacji (Diátaxis + styl Google dla programistów + STE + Global English) dla dokumentacji, RFC, plików readme, opisów PR i opisów commitów. |
| [`/no-prose`](./skills/no-prose/SKILL.md) | chcesz ograniczyć nadmiar tekstu markdown przeznaczonego dla agentów. inwentaryzuje dokumentację, reguły i skille, zastępuje wymagania, które da się egzekwować, kodem, typami, regułami lintera lub testami, usuwa martwy tekst i odrzuca pozostały tekst, który nie przejdzie ślepego testu usunięcia. |
| [`/teach`](./skills/teach/SKILL.md) | chcesz naprawdę zrozumieć zmianę lub podsystem, a nie tylko otrzymać podsumowanie. uruchamia how + why i łączy wyniki w jedno proste wyjaśnienie, budowane diagram po diagramie. |
| [`/tdd`](./skills/tdd/SKILL.md) | naprawiasz błąd i istnieje tani sposób lokalnego testowania. najpierw napisz test zakończony niepowodzeniem, potem poprawkę. |
| [`/benchmark-checklist`](./skills/benchmark-checklist/SKILL.md) | przeprowadziłeś benchmark lub zmierzyłeś przyspieszenie albo pogorszenie wyników. sprawdza liczbę (czynnik ograniczający, dostrajanie, błędy, powtórzone uruchomienia, znaczenie dla całego procesu), zanim ją zaraportujesz lub podejmiesz na jej podstawie działanie. |
| [`/no-comments`](./skills/no-comments/SKILL.md) | usuń komentarze przed przeglądem; uruchamia Comment Sicko, naprawia zaakceptowane ustalenia i proponuje sposoby zapisania deklarowanych ograniczeń w kodzie. |
| [`/typescript-best-practices`](./skills/typescript-best-practices/SKILL.md) | czytasz lub edytujesz typescript. pokazuje zasadę dyscypliny systemu typów na poziomie składni. |
| [`/figure-it-out`](./skills/figure-it-out/SKILL.md) | żaden dołączony playbook nie pasuje. projektuje rzetelny playbook dla danego zadania, którego wykonanie można skontrolować. |

</details>

#### przykłady

najczęściej wpisuję [`/poteto-mode`](./skills/poteto-mode/SKILL.md) na początku zadania i pozwalam mu wybrać playbook. pozostałe skille uruchamiają się, gdy wymagają tego kroki. kilka wywołuję bezpośrednio.

<details>
<summary>wszystkie przykłady</summary>

[[copy-code-7]]

</details>

### subagenci `poteto-agent` i Comment Sicko

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) działa w czacie, który go otrzymuje. ten czat odpowiada za playbook, listę zadań i uruchamianie każdego subagenta.

pstack zawiera też [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md) jako wspólną definicję agentów, którym deleguje się pracę podczas zadania. przed rozpoczęciem jakiejkolwiek pracy czyta w całości `poteto-mode`, łącznie z zawartym w nim indeksem zasad. zastąpienie go agentem `generalPurpose` pomija to czytanie i prowadzi do odstępstw od zasad. nie uruchamiaj `poteto-agent`, aby sam wykonywał playbook.

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) i [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md) korzystają z tej samej wspólnej definicji.

pstack zawiera też [Comment Sicko](./agents/comment-sicko.md), recenzenta komentarzy działającego tylko do odczytu, dostępnego jako `subagent_type: "comment-sicko"`. zwykle wywołuj go przez [`/no-comments`](./skills/no-comments/SKILL.md), a nie bezpośrednio.

### zasady

dwadzieścia cztery krótkie skille, po jednej zasadzie w każdym. `poteto-mode` zawiera ich indeks i czyta go na początku zadania. osobne pliki istnieją po to, aby inne skille mogły odwoływać się do zasady po nazwie, a indeks mógł wskazywać pełną regułę każdej z nich.

<details>
<summary>wszystkie dwadzieścia cztery zasady</summary>

| zasada | grupa | reguła |
|---|---|---|
| [laziness-protocol](./skills/principle-laziness-protocol/SKILL.md) | podstawowe | Preferuj usuwanie i najmniejszą zmianę rozwiązującą problem. |
| [foundational-thinking](./skills/principle-foundational-thinking/SKILL.md) | podstawowe | Stosuj przed napisaniem logiki: wybieraj podstawowe typy i struktury danych, ustalaj kolejność tworzenia szkieletu i funkcji, pytaj, co współdzielą równolegle działające podmioty. Dobierz właściwe struktury danych, aby dalszy kod stał się oczywisty. |
| [redesign-from-first-principles](./skills/principle-redesign-from-first-principles/SKILL.md) | podstawowe | Zaprojektuj całość tak, jakby wymaganie było podstawowym założeniem od pierwszego dnia, zamiast doklejać je do istniejącego rozwiązania. |
| [attack-the-premise](./skills/principle-attack-the-premise/SKILL.md) | podstawowe | Stosuj, gdy dwie lub więcej poprawek opartych na tym samym założeniu nie przeszło tej samej kontroli. Zapisz założenie i przetestuj je bezpośrednio, zanim napiszesz kolejną poprawkę, która się na nim opiera. |
| [subtract-before-you-add](./skills/principle-subtract-before-you-add/SKILL.md) | podstawowe | Najpierw usuń zbędny balast, nadmiarowe mechanizmy walidacji i odwołania do zaślepek, potem buduj na prostszej podstawie. |
| [minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md) | podstawowe | Policz warstwy między pytaniem a odpowiedzią oraz ukryty stan, który czytelnik musi pamiętać; usuń opakowania mające tylko jedno wywołanie i ogranicz zakres danych modyfikowalnych. |
| [outcome-oriented-execution](./skills/principle-outcome-oriented-execution/SKILL.md) | podstawowe | Stosuj podczas planowanego przepisywania kodu i migracji z wyraźnymi granicami etapów. Doprowadź system do docelowej architektury; nie utrzymuj płynnych stanów pośrednich za pomocą tymczasowego kodu zapewniającego zgodność. |
| [experience-first](./skills/principle-experience-first/SKILL.md) | podstawowe | Wybieraj to, co zachwyci użytkownika, zamiast wygody implementacji; dostarczaj mniej dopracowanych funkcji zamiast większej liczby niedopracowanych. |
| [exhaust-the-design-space](./skills/principle-exhaust-the-design-space/SKILL.md) | podstawowe | Zbuduj 2–3 konkurencyjne prototypy i porównaj je obok siebie przed wyborem rozwiązania. |
| [build-the-lever](./skills/principle-build-the-lever/SKILL.md) | podstawowe | Stosuj do każdej nietrywialnej pracy, nie tylko do pracy masowej: edycji, migracji, analiz, kontroli. Zbuduj narzędzie, które wykona pracę lub udowodni jej poprawność (codemod, skrypt, generator albo skill, według którego postępują subagenci), zamiast pracować ręcznie. Narzędzie jest artefaktem, który recenzent może uruchomić ponownie. |
| [model-the-domain](./skills/principle-model-the-domain/SKILL.md) | architektura | Zapisz domenę w strukturze zamiast w rozproszonych instrukcjach warunkowych. |
| [boundary-discipline](./skills/principle-boundary-discipline/SKILL.md) | architektura | Skup warunki zabezpieczające na granicach systemu (CLI, konfiguracja, sieć, zewnętrzne API); ufaj wewnętrznym typom i utrzymuj logikę biznesową w czystych funkcjach. |
| [type-system-discipline](./skills/principle-type-system-discipline/SKILL.md) | architektura | Spraw, by niedozwolonych stanów nie dało się wyrazić, wyróżniaj znacznikami typy proste o określonym znaczeniu, parsuj dane zewnętrzne na granicach, uwzględniaj wszystkie warianty i wyprowadzaj typy z nadrzędnych schematów. |
| [make-operations-idempotent](./skills/principle-make-operations-idempotent/SKILL.md) | architektura | Doprowadzaj do tego samego stanu końcowego niezależnie od częściowo wykonanych wcześniejszych uruchomień. |
| [migrate-callers-then-delete-legacy-apis](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | architektura | Przenieś wywołania i usuń stare API w tej samej serii zmian, zamiast zachowywać warstwy zgodności. |
| [separate-before-serializing-shared-state](./skills/principle-separate-before-serializing-shared-state/SKILL.md) | architektura | Najpierw wyeliminuj współdzielenie; szereguj operacje strukturalnie tylko wtedy, gdy jeden współdzielony zapisujący jest rzeczywistym niezmiennikiem. |
| [prove-it-works](./skills/principle-prove-it-works/SKILL.md) | weryfikacja | Stosuj po zakończeniu zadania, zanim ogłosisz je za ukończone. Weryfikuj na rzeczywistym artefakcie (uruchom funkcję, odczytaj faktyczną wartość, sprawdź diff), a nie na zamienniku, deklaracji wykonawcy ani stwierdzeniu „kod się kompiluje”. |
| [fix-root-causes](./skills/principle-fix-root-causes/SKILL.md) | weryfikacja | Prześledź każdy objaw wstecz do pierwszego miejsca, w którym system zadziałał nieprawidłowo, i tam go napraw. Warunek zabezpieczający jest poprawką tylko wtedy, gdy stan, który obsługuje, jest prawidłowy. |
| [sequence-verifiable-units](./skills/principle-sequence-verifiable-units/SKILL.md) | weryfikacja | Stosuj do pracy wieloetapowej (masowe zmiany, migracje, serie podobnych edycji) oraz do układania commitów i PR w stosy. Podziel pracę na małe części, z których każda kończy się stanem możliwym do zweryfikowania, sprawdzaj każdą przed rozpoczęciem następnej i ustal kolejność dostarczania tak, aby sama sekwencja potwierdzała poprawność przed recenzentem. |
| [test-behavior-not-implementation](./skills/principle-test-behavior-not-implementation/SKILL.md) | weryfikacja | Stosuj, gdy piszesz, zmieniasz lub zachowujesz test. Sprawdzaj to, co mogą zaobserwować użytkownicy kodu, aby test kończył się niepowodzeniem, gdy to zachowanie przestaje działać, i nadal przechodził, gdy zmienia się tylko wnętrze kodu. |
| [explain-the-number](./skills/principle-explain-the-number/SKILL.md) | weryfikacja | Stosuj, zanim zaufasz zmierzonej liczbie, zaraportujesz ją lub podejmiesz na jej podstawie działanie: przyspieszenie, pogorszenie wyników, przepustowość, opóźnienie lub wynik ewaluacji. Znajdź czynnik, który ją ogranicza, i wyklucz, że pomiar dotyczył czegoś innego niż praca, którą zamierzałeś zmierzyć. |
| [guard-the-context-window](./skills/principle-guard-the-context-window/SKILL.md) | delegowanie | Przekazuj dużą ilość materiału subagentom; w głównym wątku zachowuj podsumowania, a nie surowe dane. |
| [never-block-on-the-human](./skills/principle-never-block-on-the-human/SKILL.md) | delegowanie | Działaj, przedstaw wynik i pozwól człowiekowi skorygować kierunek po fakcie; potwierdzenia wymagaj tylko dla działań nieodwracalnych. |
| [encode-lessons-in-structure](./skills/principle-encode-lessons-in-structure/SKILL.md) | meta | Zapisz regułę jako regułę lintera, flagę metadanych, kontrolę podczas działania programu lub skrypt, zamiast dodawać kolejny tekst. |

</details>

### czego tu nie ma

`poteto-mode` odwołuje się do kilku rzeczy, których nie zawiera:

- `/deslop` i skill `deslop` znajdują się we wtyczce `cursor-team-kit`.
- `control-cli` (dla CLI i TUI) oraz `control-ui` (dla przeglądarki, Electron i aplikacji webowych) również znajdują się w `cursor-team-kit`.
- `/create-skill` jest wbudowany w cursor. cursor ma też wbudowane `/autopilot`, które obserwuje PR. w `poteto-mode` zapytania o stan PR trafiają zamiast tego do [playbooka babysit](./skills/poteto-mode/playbooks/babysit.md).

zainstaluj `cursor-team-kit` obok pstack, jeśli chcesz mieć pełny zestaw.

### dlaczego nie ma skilli do planowania?

cursor ma już świetny tryb planowania, który bardzo dobrze współpracuje z pstack. osobiście jednak nie wierzę w planowanie. najlepszą specyfikacją jest kod. jeśli jednak chcesz przygotować plan, [`/poteto-mode`](./skills/poteto-mode/SKILL.md) to umożliwia, ale nie jest to domyślne działanie.

### dostosuj do siebie

`poteto-mode` to mój styl. możesz nie chcieć dokładnie takiego.

wpisz [`/automate-me`](./skills/automate-me/SKILL.md). przeszukuje twoje ostatnie transkrypcje, tworzy szkic skilla `<your-name>-mode` na podstawie tego, jak faktycznie pracowałeś, i pod spodem kieruje pracę przez pstack. zachowujesz pstack jako podstawę i otrzymujesz własny skill kierujący pracą obok `poteto-mode`.

modele też można konfigurować. wpisz [`/setup-pstack`](./skills/setup-pstack/SKILL.md). wykrywa modele, do których masz dostęp, i zapisuje małą, zawsze stosowaną regułę przypisującą model każdej roli (kod, ocena, zespoły przeglądu). każdy skill ją czyta i korzysta z rozsądnych ustawień domyślnych, gdy reguły nie ma, więc nadpisujesz tylko to, co chcesz.

gdy zmienia się ustawienie domyślne, reguła zapisana przed tą zmianą nadal przypina stare ustawienie, dopóki ponownie nie uruchomisz `/setup-pstack`. to uruchomienie zastępuje rozpoznane stare ustawienia domyślne i zachowuje każdą inną rolę, której model różni się od domyślnego. aby usunąć przypięcie, którego nie rozpoznaje, najpierw usuń linię tej roli lub cały plik.

### automatyzacje

pstack zawiera też nieaktywny [pakiet automatyzacji benny](./automations/benny/). benny klasyfikuje zgłoszenia problemów ze slacka, a następnie odtwarza i naprawia potwierdzone błędy, zbierając rzeczywiste dowody z interfejsu użytkownika. jego pliki nie są zarejestrowane jako skille wywoływane poleceniem z ukośnikiem.

aby go skonfigurować, wskaż cursorowi [`FOR_AGENTS.md`](./automations/benny/FOR_AGENTS.md). konfiguracja kopiuje pakiet do docelowego repozytorium, do `.cursor/automations/benny/`, włącza tam pstack dla wspólnych skilli i przechowuje konfigurację użytkownika poza skopiowanym pakietem. benny działa na automatyzacjach cursora, więc jest dostępny tylko w cursorze.

### licencja

MIT
