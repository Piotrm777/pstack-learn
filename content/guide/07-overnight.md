@@pl-guide
**Po co jest.** Określa warunki, w których można zostawić agenta z długim zadaniem, oraz sposób sprawdzenia jego pracy po powrocie.

**Kiedy użyć.** Gdy agent sprawdził się już w podobnej pracy i chcesz zlecić mu jedno długie zadanie, kolejkę PR lub kilka równoległych projektów.

**Co daje w praktyce.** Agent pracuje w odizolowanym środowisku, zachowuje tylko zmiany potwierdzone weryfikacją i zapisuje każdą decyzję. Rano przeglądasz dziennik decyzji zamiast odtwarzać całą noc pracy.

@@en-guide
**Purpose.** Defines the conditions for leaving an agent with a long task and explains how to review its work when you return.

**When to use.** When an agent has already proved itself on similar work and you want to give it one long task, a queue of PRs, or several parallel projects.

**In practice.** The agent works in an isolated environment, keeps only changes confirmed by verification, and records every decision. In the morning, you review the decision log instead of reconstructing the whole night.

@@diagram-1
<FlowDiagram name="overnight" />

@@pl
To tutaj przynosi korzyści wszystko, co opisano wcześniej. Agentowi, któremu możesz zaufać, że zweryfikuje własną pracę, możesz samodzielnie powierzyć trudne zadanie. Bezpieczeństwo nie wynika z nadziei. Zapewniają je warunek zakończenia, który da się sprawdzić, odizolowany worktree lub agent w chmurze oraz dziennik decyzji, który rano kontrolujesz.

![Kobieta macha na dobranoc od drzwi, a roboty utrzymują fabrykę w ruchu; jeden z nich aktualizuje tablicę DECISION LOG pod napisem BUILD LOOP ACTIVE.](./images/overnight.jpg)

### Zaufanie przed uruchomieniem pętli

Pętla, której nie ufasz, jedynie szybciej produkuje niesprawdzoną pracę, a bałagan narasta z każdą iteracją. Zanim zostawisz ją uruchomioną, sprawdź, czy zasłużyła na zaufanie:

- Wykonałeś to zadanie raz ręcznie lub obserwowałeś, jak robi to agent, więc wiesz, jak wygląda dobry wynik.
- Agent ma narzędzia i sygnały, których użyłbyś sam: skill weryfikacyjny, profiler, logi.
- Każdy etap udowadnia poprawność swojej pracy i może zatrzymać cały proces, gdy praca nie spełnia wymagań.
- Przeczytałeś kilka transkrypcji i zamieniłeś powtarzające się niepowodzenia w narzędzia, skille lub kontrole.

Uczyń pętlę autonomiczną dopiero wtedy, gdy spełnione są wszystkie cztery warunki. Do tego czasu uruchamiaj ją pod swoim nadzorem.

### Ustalenia na czas nocnej pracy

Dobre przekazanie pracy zawiera cel, warunek zakończenia, uprawnienia i możliwość wyjścia awaryjnego. Nie musi być długie:

[[copy-code-1]]

Zobaczmy, co daje każda linia:

- „im going to bed” nadpisuje ustawienia na czas sesji. Agent przestaje pytać i kontynuuje pracę.
- „done means...” zamienia cel w kontrole, które można przeprowadzić w każdej iteracji.
- „fresh worktree off `<base>`” zapobiega kolizjom z czymkolwiek innym, co masz otwarte.
- „don't ask me before committing” z góry udziela zgody, na którą agent w przeciwnym razie by czekał.
- `/loop` to wbudowany w Cursor mechanizm wybudzania, a nie skill pstack. [Playbook Autonomous run](../../skills/poteto-mode/playbooks/autonomous-run.md) używa go do ponownego sprawdzania warunku zakończenia po zdarzeniach lub w regularnych odstępach czasu.
- Wyjście awaryjne pozwala agentowi zatrzymać się w prawdziwie ślepym zaułku i opisać przyczynę, co jest lepsze niż osiem godzin twórczego reinterpretowania celu.

Ponieważ przejrzysz tę pracę po swojej nieobecności, `/poteto-mode` kieruje ją przez [`/figure-it-out`](../../skills/figure-it-out/SKILL.md), który projektuje etapy pracy przed napisaniem jakiegokolwiek kodu i włącza dziennik decyzji.

Aby celowo zatrzymać pracę, powiedz agentowi, żeby ją wstrzymał, albo że zaraz przejdziesz w tryb offline lub uruchomisz ponownie Cursor. [Playbook Pause safely](../../skills/poteto-mode/playbooks/pause-safely.md) kończy bieżący krok lub wycofuje się z niego, zapisuje commitem punkt kontrolny pracy w toku i pisze notatkę do wznowienia. Nowy czat podejmuje pracę od tej notatki przez playbook Session pickup. Powiedzenie „keep going” nigdy nie powoduje wstrzymania.

### Co pętla robi przez całą noc

<FlowDiagram name="overnight" />

Jedna zmiana, jedna kontrola, jeden wiersz dziennika w każdej iteracji. Zmiany, które nie pomogły, są odrzucane, a nie pozostawiane. Brak postępów oznacza zmianę podejścia, a nie zatrzymanie, i warunek zakończenia nigdy nie jest po cichu łagodzony, aby ogłosić sukces.

### Poranny audyt

[`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) umożliwia przegląd wykonanej pracy. Każdy wiersz zapisuje czas, etap, decyzję, powód, wskazanie dowodu i wynik w pliku TSV `decisions.tsv` (lub `.audit/<task-slug>.tsv`, gdy kilka uruchomień współdzieli katalog). Domyślnie pozostaje lokalny. Zapisz go commitem, gdy praca jest na tyle ambitna, że recenzent potrzebuje tych zapisów, aby zaufać wynikowi.

Po powrocie poproś o przedstawienie pracy w formie do przeglądu:

[[copy-code-3]]

Zanim skill zwróci podsumowanie, uruchamia recenzenta na modelu z innej rodziny, aby przeczytał zapisy i transkrypcję, a odpowiedź kończy się sekcją Attention wymieniającą to, co zasługuje na twoją uwagę. Najpierw przeczytaj tę sekcję, a potem wiersze dziennika, które wskazuje. Kontrolujesz decyzje, a nie czytasz ponownie zapisu całej nocy.

Jeśli zamiast audytu chcesz szybko poznać stan, uruchom [`/ketchup`](../../skills/ketchup/SKILL.md) w czacie, który wykonywał pracę. Tylko czyta i prostymi słowami mówi, co zmieniło się od twojej ostatniej wiadomości, dołączając zrzuty ekranu i małe diagramy powstałe podczas pracy. Następnie wymienia każdą decyzję czekającą na ciebie, na przykład scalenie, zatwierdzenie lub wybór między opcjami, wraz ze swoją propozycją, dowodami i ryzykiem, abyś mógł zdecydować na podstawie samej odpowiedzi.

### Gdy noc obejmuje kolejkę, a nie jedno zadanie

Powyższe ustalenia prowadzą jedno zadanie do jednego warunku zakończenia. Niektóre noce obejmują więcej: kolejkę niezależnych zmian lub cały program prac. Dwa playbooki i jeden skill pozwalają wykorzystać to samo zaufanie na większą skalę.

[Autopilot-full](../../skills/poteto-mode/playbooks/autopilot-full.md) doprowadza kolejkę niezależnych PR do scalenia. Każdy PR otrzymuje jednego agenta właściciela, który prowadzi go od zbudowania do scalenia, i żaden właściciel nie scala na podstawie własnego werdyktu. Grupa nowych weryfikatorów sprawdza gotowy kod właściciela. Późniejsza przebudowa historii lub drobna poprawka otrzymuje jednego nowego weryfikatora, a tylko nowe zachowanie lub duży nowy diff ponownie wywołuje całą grupę. Scalenie dopuszcza tylko pozytywny werdykt dotyczący scalanej poprawki:

[[copy-code-4]]

[Autopilot-stack](../../skills/poteto-mode/playbooks/autopilot-stack.md) to Autopilot-full bez scalania. Rano zastajesz zweryfikowane PR, każdy ze swoim werdyktem, i sam je przeglądasz oraz scalasz. PR układa się tylko na PR, na którym się opiera. Wybierz go zamiast Autopilot-full, gdy chcesz sam zobaczyć pracę, zanim cokolwiek zostanie scalone:

[[copy-code-5]]

Cały program prac, na przykład migracja wielu pakietów, nie ma własnego playbooka. `/poteto-mode` kieruje dużą pracę lub pracę obejmującą wiele obszarów do [`/figure-it-out`](../../skills/figure-it-out/SKILL.md), który projektuje dla niej jeden rzetelny przebieg:

[[copy-code-6]]

### Prowadź wiele projektów równolegle

[Projekt w Cursorze](https://cursor.com/blog/projects) daje jednemu agentowi koordynującemu trwały wątek. Koordynator nie pisze kodu. Kieruje subagentami, które domyślnie działają w chmurze, więc praca trwa po zamknięciu laptopa. Zaczynaj prompty do koordynatora od `/poteto-mode`, a uruchamiani przez niego subagenci będą postępować zgodnie z playbookami. Każdy uruchomiony przez niego agent najpierw czyta [`worker.md`](../../skills/poteto-mode/worker.md), więc wykonawcy trzymają się wymagań z instrukcji początkowych, podejmują odwracalne decyzje zamiast pytać ciebie i otwierają PR gotowe do przeglądu.

Pomaga kilka nawyków:

- Daj każdemu zakresowi pracy własny projekt, na przykład nowej funkcji, migracji, poprawie wydajności lub porządkowaniu długu technicznego. Kilka może działać równolegle.
- Przeciągnij powiązane czaty do projektu, także zakończone. Staną się kontekstem dla każdego agenta w tym projekcie.
- Przydziel każdemu PR grupę weryfikatorów przed scaleniem i pozwól Autopilot-stack lub Autopilot-full obsłużyć kolejkę.
- Poproś koordynatora o plan poparty danymi i każ mu odpowiadać na otwarte pytania prototypami, zanim zapyta ciebie.

Jeden prompt może obejmować cały projekt, od rozpoznania do wykonania:

[[copy-code-7]]

### Pozwól pętlom uruchamiać się samodzielnie

Każda z powyższych pętli nadal czeka, aż ją uruchomisz. Automatyzacja uruchamiana według harmonogramu lub przez zdarzenie eliminuje ten krok. Utrzymanie oprogramowania dzieli się na etapy, które dobrze do tego pasują: klasyfikacja zgłoszenia, odtworzenie błędu, naprawa i weryfikacja poprawki. Dwie reguły utrzymują wiarygodność takiego procesu:

- Każdy etap może zatrzymać cały proces. Klasyfikacja może uznać zgłoszenie za oczekiwane zachowanie, próba odtworzenia może się nie udać, a agent naprawiający może uznać zmianę za zbyt ryzykowną. Każdy z tych wyników jest przydatny, ponieważ zapobiega przejściu błędnej pracy do następnego etapu, gdzie jej cofnięcie kosztuje więcej.
- Każdy etap przekazuje dowody. Odtworzenie błędu dołącza zrzuty ekranu i film z błędnego stanu, a naprawa dołącza dowody sprzed zmiany i po niej. Człowiek może wtedy sprawdzić, czy agent naprawił właściwą rzecz, zanim przeczyta choćby jedną linię kodu.

pstack zawiera taki proces jako nieaktywny [pakiet automatyzacji](../../automations/benny/README.md) dla zgłoszeń problemów ze Slacka. Jedna automatyzacja klasyfikuje każde zgłoszenie. Druga odtwarza potwierdzone błędy i może przygotować małą roboczą poprawkę. Aby go skonfigurować, wskaż agentowi jego plik [`FOR_AGENTS.md`](../../automations/benny/FOR_AGENTS.md) i podaj docelowe repozytorium.

**Pułapka:** czas trwania nie jest warunkiem zakończenia. „pracuj nad tym przez 4 godziny” nie daje agentowi niczego do sprawdzenia, a rano zobaczysz cztery godziny ruchu zamiast wyniku. Podaj `/loop` warunek, który może być spełniony lub niespełniony.

Dalej: [Kierowanie agentem za pomocą nazw zasad](./08-principles.md).
