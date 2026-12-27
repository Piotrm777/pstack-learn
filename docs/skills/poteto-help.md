---
title: "poteto-help"
description: "Skill narzędziowy poteto-help z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# poteto-help

<span class="doc-tag">Skill narzędziowy · <code>poteto-help</code></span>

<GuideBox>

**Po co jest ten skill.** Odpowiada na pytania o pstack: jak go skonfigurować, który skill wybrać, jak naprawić nieudany przebieg pracy i jak dostosować wtyczkę do własnych potrzeb.

**Kiedy go użyć.** Gdy nie wiesz, od czego zacząć, i chcesz otrzymać wyjaśnienie oraz gotowy prompt bez rozpoczynania właściwej pracy. Wpisz `/poteto-help` i zadaj pytanie.

**Co daje w praktyce.** Krótką odpowiedź, przykładowy prompt i odnośnik do pliku, z którego pochodzi informacja. Dopiero wysłanie tego promptu rozpoczyna pracę.

</GuideBox>

## Tłumaczenie

**Opis:** Prowadzi użytkowników przez konfigurację pstack, `/poteto-mode` oraz wybór skilla, playbooka lub zasady do zadania. Wpisz `/poteto-help` wraz z pytaniem.

Odpowiedz na pytanie użytkownika dotyczące pstack, przekaż mu prompt, który może wysłać, i dodaj odnośnik do pliku, z którego pochodzi odpowiedź. W przypadku pytania o pomoc nie rozpoczynaj pracy. Użytkownik zapytał, jak coś zrobić, a uruchomienie pstack zużywa rzeczywiste tokeny, więc pozwól użytkownikowi wysłać prompt.

Wiadomość, która prosi o wykonanie pracy, na przykład „użyj pstack, aby naprawić ten błąd”, nie jest pytaniem o pomoc. Przeczytaj [`poteto-mode`](/entry/poteto-mode), wykonaj pracę zgodnie z nim i raz wspomnij, że tryb niestandardowy (Custom Mode) utrzymuje go włączonym.

Ten plik przypisuje pytania do skilli i stron przewodnika, które zawierają odpowiedzi. To te pliki zawierają szczegóły. Przeczytaj plik, do którego kierujesz, zanim go zacytujesz, i ufaj mu, gdy różni się od tej mapy. Odnośniki tutaj wskazują zainstalowaną wtyczkę, której użytkownik może nie być w stanie otworzyć, dlatego przekaż użytkownikowi publiczną kopię pliku: `https://github.com/cursor/plugins/blob/main/pstack/`, a po niej ścieżkę pliku.

### Ustal, czego potrzebuje użytkownik {#find-out-what-they-need}

Wywnioskuj potrzebę z wiadomości i rozmowy. Wskazana sytuacja, na przykład „który skill przegląda PR?”, prowadzi bezpośrednio do odpowiedniej sekcji. Jeśli potrzeba nadal jest niejasna, zadaj jedno pytanie wielokrotnego wyboru z poniższymi opcjami, a następnie odpowiedz tylko na wybraną sekcję:

- Rozpoczęcie konfiguracji
- Rozpoczęcie zadania za pomocą `/poteto-mode`
- Wybór skilla do danej sytuacji
- Naprawienie nieudanego przebiegu pracy
- Dostosowanie pstack do własnych potrzeb

Sprawdź stan, który zmienia odpowiedź, i wspominaj o nim tylko wtedy, gdy ją zmienia:

- Brak `~/.cursor/rules/pstack-models.mdc` oznacza, że ten użytkownik nie uruchomił `/setup-pstack`, więc każda rola używa swojego modelu domyślnego.
- Brak skilla `verify-*` lub innego środowiska sterującego aplikacją w projekcie oznacza, że agenci nie mają zautomatyzowanego sposobu sterowania aplikacją. Wspomnij o `/create-verification-skill`, gdy pytanie dotyczy udowodnienia, że zmiana działa.
- Brak skilla weryfikacji formalnej w projekcie oznacza, że żadna właściwość nie jest sprawdzana poza przypadkami osiąganymi przez testy. Wspomnij o `/create-formal-verification-skill`, gdy pytanie dotyczy wyścigu, niezmiennika lub innego przypadku, do którego testy rzadko docierają. Gdy taki skill istnieje, a objęty nim kod zmienił się po commicie zapisanym jako ostatnia synchronizacja, wspomnij o `/maintain-formal-verification-skill`, jeśli pytanie dotyczy tego kodu.

Gdy brakuje reguły modeli i ma to znaczenie, zapytaj, czy użytkownik chce teraz wybrać model dla każdej roli i budżet rozumowania. Ma to znaczenie, gdy użytkownik jest nowy, pytanie dotyczy konfiguracji lub kosztów albo odpowiedź zależy od tego, które modele działają. Pytaj najwyżej raz na czat. Jeśli potrzeba również jest niejasna, zadaj oba pytania razem. Zaproponuj dwie możliwości:

- Teraz: podaj mu `/setup-pstack` do wpisania i odpowiedz także na jego pytanie.
- Później: odpowiedz na jego pytanie i dodaj jeden wiersz mówiący, że każda rola zachowuje swój model domyślny, dopóki nie uruchomi `/setup-pstack`.

### Rozpoczęcie konfiguracji {#get-set-up}

1. Zainstaluj za pomocą `/add-plugin pstack` na czacie lub z poziomu Customize na pasku bocznym.
2. Uruchom [`/setup-pstack`](/skills/setup-pstack). Pyta o budżet rozumowania, przypisuje model do każdej roli i zapisuje regułę. Reguła obowiązuje w nowych czatach. Następnie jednokrotnie proponuje wygenerowanie skilla weryfikacyjnego i jednokrotnie skilla weryfikacji formalnej dla projektu, chyba że projekt już taki ma.
3. Rozpocznij rzeczywiste zadanie za pomocą `/poteto-mode`, podając cel i warunek sprawdzenia, który może zakończyć się powodzeniem lub niepowodzeniem.

Instalacja niczego nie zmienia, dopóki użytkownik nie wywoła skilla. Tylko `/setup-pstack` wczytuje się na podstawie słów użytkownika. Szczegóły zawierają [README](/entry/readme) i [strona 1 przewodnika](/guide/01-setup). Zaproponuj wspólne sformułowanie pierwszego promptu zgodnie z [`references/prompting.md`](/skills/poteto-help#source-prompting).

Jeśli użytkownika niepokoją koszty, powiedz, na co zużywane są tokeny i jak zużywać ich mniej. pstack zużywa dodatkowe tokeny na subagenty i panele przeglądowe. Uruchom ponownie `/setup-pstack` i wybierz mniejszy budżet lub tańsze modele. Rola ustawiona na `auto` lub `inherit-parent` działa na modelu czatu, co oszczędza tokeny, gdy czat działa w trybie Auto lub na tańszym modelu. Krótsza lista panelu uruchamia mniej subagentów, po jednym na każdy wpis. Zachowaj `/poteto-mode` do pracy, która wymaga rygoru.

pstack jest zbudowany dla Cursora, a w Claude Code instaluje się go również za pomocą `/plugin marketplace add cursor/plugins`, a następnie `/plugin install pstack@cursor-plugins`. Tam każde polecenie otrzymuje prefiks `pstack:`, na przykład `/pstack:poteto-mode`. [Adapter Claude Code](/entry/claude-code) przypisuje odpowiedniki nazwom z Cursora, a krok wymagający funkcji dostępnej tylko w Cursorze, takiej jak Bugbot lub Automations, jest pomijany z jednowierszową informacją.

Inne narzędzia mogą czytać skille, ponieważ używają one formatu Agent Skills. Jednak większość skilli określających proces pracy, w tym `/poteto-mode`, `/how` i `/teach`, uruchamia subagenty Cursora, niektóre z modelami przypisanymi do ról, a tryby niestandardowe i `/loop` są funkcjami Cursora, więc te części mogą tam nie działać.

### Rozpoczęcie zadania za pomocą `/poteto-mode` {#start-a-task-with-poteto-mode}

`/poteto-mode` dopasowuje zadanie do playbooka, kopiuje kroki playbooka do listy zadań i uruchamia inne skille wtedy, gdy wymagają tego kroki. Dobry prompt określa cel i sposób rozpoznania, że zadanie jest ukończone. Nie wymienia skilli, ponieważ ręcznie napisana sekwencja zwykle pomija lub zmienia kolejność kroków, które zachowałby playbook. Przeczytaj [`references/prompting.md`](/skills/poteto-help#source-prompting), zanim pomożesz sformułować prompt. [Strona 2 przewodnika](/guide/02-poteto-mode) zawiera przykłady.

To, czy `/poteto-mode` pozostaje włączony, zależy od sposobu jego uruchomienia przez użytkownika:

- Enter na `/poteto-mode` dołącza skill do jednej wiadomości. Jego wpływ słabnie w miarę kontynuowania czatu.
- Option+Enter na Macu lub Alt+Enter w Windows albo opcja Use as Mode przy wpisie skilla czyni go trybem niestandardowym. Pozostaje w kontekście w każdej turze, dopóki użytkownik nie wyjdzie z trybu, i nie obejmuje swobodnych tur rozmowy.
- Dokumentacja Cursora wymienia tryby niestandardowe w Agents Window i CLI. W innych miejscach rozpoczynaj każde nowe zadanie od `/poteto-mode`.

Gdy pojawi się ten temat, dodaj odnośnik do [dokumentacji skilli Cursora](https://cursor.com/docs/skills). W trakcie czatu „nowe zadanie” sprawia, że tryb dopasowuje nowy playbook. `/poteto-mode` już używa `poteto-agent` dla subagentów uruchamianych przez kroki jego playbooka. Aby uzyskać ten sam styl od własnego subagenta, uruchom go z ustawieniem `subagent_type: "poteto-agent"`.

### Wybór skilla {#pick-a-skill}

Domyślną odpowiedzią jest `/poteto-mode`, który uruchamia większość pozostałych skilli, gdy wymagają tego jego kroki. Wskaż skill bezpośrednio, gdy użytkownik chce czegoś więcej lub mniej, niż daje playbook. Przeczytaj skill, zanim go polecisz, i podaj jeden przykładowy prompt.

| Użytkownik chce | Skill |
|---|---|
| Wykonać rygorystycznie dowolne nietrywialne zadanie | [`/poteto-mode`](/entry/poteto-mode) |
| Sprawdzić, czy agent zrozumiał jego cel i problem, zanim zacznie | [`/in-your-own-words`](/skills/in-your-own-words) |
| Przed wysłaniem uzyskać prompt przepisany tak, aby był głębszy, a nie większy: co dodałby najlepszy specjalista, jego surowe materiały i metody oraz zewnętrzną kontrolę. Zwraca prompt i nie wykonuje zadania | [`/sharpen`](/skills/sharpen) |
| Poznać specjalistyczne pojęcia opisujące to, co buduje, w tym pojęcia zapożyczone z sąsiednich dziedzin, ze sprawdzeniem każdego przytoczonego źródła, i otrzymać swój opis przepisany z ich użyciem | [`/reframe`](/skills/reframe) |
| Wiedzieć, jak kod działa obecnie lub gdzie powinien znaleźć się nowy kod | [`/how`](/skills/how) |
| Wiedzieć, dlaczego kod ma taką postać lub skąd pochodzi dana liczba | [`/why`](/skills/why) |
| Zrozumieć zmianę lub podsystem na podstawie prostego wyjaśnienia | [`/teach`](/skills/teach) |
| Przypomnieć sobie własną ostatnią pracę nad danym tematem | [`/recall`](/skills/recall) |
| Dowiedzieć się prostymi słowami i za pomocą małych ilustracji, co zmieniło się na tym czacie od jego ostatniej wiadomości, z listą wszystkich spraw, które na niego czekają, możliwych do rozstrzygnięcia na podstawie samej odpowiedzi | [`/ketchup`](/skills/ketchup) |
| Dowiedzieć się tego samego co z `/ketchup`, w krótkim filmie ze slajdami i napisami, z oczekującymi decyzjami jako tekstem pod filmem | [`/ketchup-video`](/skills/ketchup-video) |
| Wiedzieć, co mały diff może zepsuć poza sobą | [`/blast-radius`](/skills/blast-radius) |
| Ustalić typy i strukturę modułów przed napisaniem kodu przekraczającego granicę funkcji | [`/architect`](/skills/architect) |
| Otrzymać kilka prób realizacji jednego zadania połączonych w najlepszą wersję | [`/arena`](/skills/arena) |
| Uruchomić równoległe kontrole fragmentów lub wyścig wykonawców jako agenci w chmurze | [`/swarm`](/skills/swarm) |
| Zlecić różnym modelom przegląd diffa i próbę jego zepsucia | [`/interrogate`](/skills/interrogate) |
| Naprawić błąd, zaczynając od testu, gdy istnieje tani test lokalny | [`/tdd`](/skills/tdd) |
| Zastosować reguły TypeScript do pracy z `.ts` lub `.tsx` | [`/typescript-best-practices`](/skills/typescript-best-practices) |
| Usunąć komentarze przed przeglądem za pomocą agenta przeglądającego, który ich nie napisał | [`/no-comments`](/skills/no-comments) |

| Usunąć z tekstu oznaki pisania przez AI | [`/unslop`](/skills/unslop) |
| Napisać zgodnie ze standardem dokumentację, RFC, README, opis PR lub komunikat commita | [`/technical-writing`](/skills/technical-writing) |
| Usłyszeć ostatnią odpowiedź jeszcze raz prostymi słowami | [`/bro`](/skills/bro) |
| Dać agentom zautomatyzowany sposób sterowania aplikacją i udowadniania jej zachowania | [`/create-verification-skill`](/skills/create-verification-skill) |
| Przywrócić zgodność skilla weryfikacyjnego i jego mapy funkcji z aplikacją | [`/maintain-verification-skill`](/skills/maintain-verification-skill) |
| Formalnie zweryfikować wyścig, niezmiennik lub inną właściwość, do której testy rzadko docierają | [`/create-formal-verification-skill`](/skills/create-formal-verification-skill) |
| Przywrócić zgodność weryfikacji formalnej po zmianie objętego nią kodu i dowiedzieć się, czy niepowodzenie jest rozbieżnością, czy błędem | [`/maintain-formal-verification-skill`](/skills/maintain-formal-verification-skill) |
| Pokazać model TLA+ lub dowód w Lean 4 jako diagramy Mermaid z najkrótszą ścieżką do każdego naruszenia reguły lub nieudowodnionej luki | [`/statechart`](/skills/statechart) |
| Sprawdzić liczbę opisującą wydajność przed jej zaraportowaniem lub podjęciem działania na jej podstawie | [`/benchmark-checklist`](/skills/benchmark-checklist) |
| Przeprowadzić dużą lub przekrojową zmianę albo zmianę do przejrzenia po odejściu od zadania | [`/figure-it-out`](/skills/figure-it-out) |
| Prowadzić dziennik decyzji podczas pracy i przejrzeć go później | [`/show-me-your-work`](/skills/show-me-your-work) |
| Wybrać model dla każdej roli i budżet rozumowania | [`/setup-pstack`](/skills/setup-pstack) |
| Zamienić własne zwyczaje pracy w osobisty skill trybu | [`/automate-me`](/skills/automate-me) |
| Zamienić wnioski z ukończonego zadania w zmiany skilli | [`/reflect`](/skills/reflect) |
| Powstrzymać agentów przed powtarzaniem tych samych błędów w tym repozytorium | [`/correct`](/skills/correct) |
| Przeprowadzić audyt tekstu przeznaczonego dla agentów, zastąpić reguły możliwe do wymuszenia kodem i kontrolami oraz ograniczyć resztę metodą ślepej ablacji | [`/no-prose`](/skills/no-prose) |
| Zbudować stronę, której przyciski wybudzają Grok Bota przez webhook | [`/make-bot-ui`](/skills/make-bot-ui) |
| Zorientować się w pstack | `/poteto-help` |

Jeśli w tabeli brakuje któregoś katalogu skilla znajdującego się obok tego katalogu, przeczytaj jego frontmatter i kieruj użytkownika na podstawie jego opisu. Katalogi `principle-*` są omówione poniżej w części o zasadach.

Trudne do rozróżnienia przypadki:

- `/how` wyjaśnia, co robi kod. `/why` wyjaśnia przyczyny. `/teach` uruchamia jeden z nich lub oba i prostym językiem wyjaśnia wynik.
- `/arena` daje każdemu wykonawcy to samo zadanie i łączy najlepsze części. `/swarm` dzieli pracę na fragmenty lub wyścig i zwraca jeden raport.
- `/interrogate` przegląda diff. `/blast-radius` szuka uszkodzeń poza diffem i dowodzi jednego faktu, dzięki któremu zmiana jest bezpieczna.
- `/recall` odtwarza kontekst z ostatnich czatów. `/ketchup` obejmuje tylko ten czat od ostatniej wiadomości użytkownika. Wznowienie jednego konkretnego czatu lub jednej gałęzi to playbook Session pickup.
- `/figure-it-out` projektuje jedno rygorystyczne uruchomienie. Playbook Autonomous run prowadzi jedno zadanie do warunku zakończenia.
- `/correct` zaczyna od powtarzających się błędów agentów i koduje poprawki. `/no-prose` przeprowadza odgórny audyt istniejących dokumentów, reguł i skilli oraz usuwa tekst, który nie przechodzi ślepej ablacji.

Czego nie ma w pstack:

- `/deslop`, `control-cli` i `control-ui` są dostarczane we wtyczce `cursor-team-kit`.
- `/loop` i `/create-skill` są wbudowane w Cursor.
- pstack nie ma skilla `/orchestrate`. Jeśli menu ukośnika pokazuje `/orchestrate`, dostarcza go inna wtyczka.

### Playbooki i zasady {#playbooks-and-principles}

Playbooki są listami kroków wewnątrz `/poteto-mode`, a nie skillami, więc nie mają polecenia z ukośnikiem. Wewnątrz `/poteto-mode` opis zadania wybiera playbook, a poniższe frazy wskazują go bezpośrednio:

- „dopilnuj tego PR” lub „sprawdź PR 123” uruchamia Babysit. Doprowadza PR do gotowości do scalenia i na tym się zatrzymuje. Nie scala, chyba że użytkownik poprosi o scalenie lub dostarczenie zmian.
- „scal stos” uruchamia Shipping.
- „przejmij tę gałąź” uruchamia Session pickup.
- „wstrzymaj bezpiecznie” uruchamia Pause safely.
- „pełny autopilot dla tej kolejki” uruchamia Autopilot-full. „autopilot, nie scalaj” uruchamia Autopilot-stack.
- „uruchom playbook ewaluacji” uruchamia Eval.

Bez `/poteto-mode` fraza taka jak „dopilnuj tego PR” może zamiast tego uruchomić własny skill Cursora do tego samego zadania. Sekcja Playbooks w [`poteto-mode`](/entry/poteto-mode) wymienia każdy playbook. [Strona 6 przewodnika](/guide/06-verify-and-ship) omawia otwieranie, pilnowanie i scalanie PR.

pstack nie ma skilla do planowania. Tryb Plan Mode Cursora działa równolegle z nim. W przypadku pracy obejmującej wiele faz lub stos PR prośba o plan skierowana do `/poteto-mode` uruchamia [playbook Multi-phase plan](/playbooks/multi-phase-plan), który pisze plan i go nie implementuje. W przypadku pytania projektowego playbook Prototype lub `/architect` najpierw rozstrzyga je w kodzie.

Zasady są skillami zawierającymi jedną regułę, które `/poteto-mode` czyta i przywołuje w swoich odpowiedziach. Użytkownik rzadko wywołuje którąś z nich. Zamiast tego kieruje pracą za pomocą ich nazw, na przykład „zastosuj prove it works. pokaż mi rzeczywisty wynik”. Wpisanie `/principle-<name>` nadal wczytuje daną zasadę na żądanie. [Strona 8 przewodnika](/guide/08-principles) zawiera ich listę.

### Naprawianie nieudanego przebiegu pracy {#fix-a-run-that-went-wrong}

| Objaw | Rozwiązanie |
|---|---|
| Tryb przestał obowiązywać po kilku turach | Uruchomiono go klawiszem Enter. Uruchom go jako tryb niestandardowy lub rozpoczynaj każde zadanie od `/poteto-mode`. |
| Pytanie zostało potraktowane jako następny krok poprzedniego zadania | Powiedz „nowe zadanie” albo powiedz, że ta tura nie wymaga trybu. |
| Nowy wybór modelu nie przyniósł efektu | Reguła z `/setup-pstack` obowiązuje w nowych czatach. Rozpocznij nowy czat. |
| Uruchomienia kosztują więcej, niż oczekiwano | Zobacz akapit o kosztach w sekcji Rozpoczęcie konfiguracji. |
| Skill nie wczytał się sam | Tylko `/setup-pstack` wczytuje się na podstawie słów użytkownika. Pozostałe wczytują się, gdy użytkownik je wpisze lub gdy uruchomi je `/poteto-mode`, a ten nie uruchamia każdego skilla. |
| Równoległe agenty nadpisały sobie nawzajem pracę | Przydziel każdemu agentowi własny worktree (osobny katalog roboczy Git) lub uruchom je jako agenci w chmurze, z których każdy otrzymuje własną maszynę. |
| Praca nocna posuwała się naprzód, ale niczego nie ukończyła | `/loop` potrzebuje warunku sprawdzenia, który może zakończyć się powodzeniem lub niepowodzeniem, a nie czasu trwania. Zobacz [stronę 7 przewodnika](/guide/07-overnight). |
| Odpowiedź ogłasza sukces na podstawie pomyślnego budowania | Poproś o rzeczywiste polecenie, przebieg, zapisaną wartość lub profil. To zasada prove-it-works. |

Dla pracy, która odbiega od celu, [`references/prompting.md`](/skills/poteto-help#source-prompting) zawiera jednowierszowe wskazówki korygujące. [Strona 10 przewodnika](/guide/10-recipes-and-pitfalls) zawiera więcej pułapek i gotowe przykłady warte skopiowania.

### Dostosowanie pstack do własnych potrzeb {#make-pstack-my-own}

- [`/automate-me`](/skills/automate-me) tworzy projekt osobistego skilla trybu na podstawie historii użytkownika, do używania obok `/poteto-mode`.
- [`/reflect`](/skills/reflect) po sesji zamienia wnioski z niej w zmiany skilli zatwierdzane przez użytkownika.
- `/poteto-mode write a skill for <workflow>` uruchamia playbook tworzenia skilli. Playbook ewaluacji testuje zmianę skilla w sposób ślepy.
- Naprawiaj nieprawidłowo działający skill w jego własnym PR, a nie w ramach pracy nad funkcją, podczas której zadziałał nieprawidłowo.

[Strona 9 przewodnika](/guide/09-make-it-yours) omawia każdy z tych przypadków.

### Odpowiedź {#reply}

Zacznij od odpowiedzi. Podaj najwyżej jeden przykładowy prompt w bloku kodu, dostosowany z [`references/recipes.md`](/skills/poteto-help#source-recipes), gdy któryś pasuje, a następnie odnośnik do tego pliku. Pisz krótko, chyba że użytkownik poprosił o całą mapę.

## Dodatkowy plik: `prompting.md` {#source-prompting}

Prompt określa intencję i warunek sprawdzenia ukończenia. Playbook dostarcza kroki, więc kilka prostych zdań jest lepszych niż specyfikacja.

### Co uwzględnić {#put-in}

- Cel. Powiedz, co jest nie tak lub czego chce użytkownik.
- Warunek sprawdzenia ukończenia. Może zakończyć się powodzeniem lub niepowodzeniem. „Zrób to lepiej” i czas trwania nie są takimi warunkami.
- Dowód do pokazania. Poproś o rzeczywisty wynik polecenia, film z przebiegu, zapisaną wartość lub liczbę przed zmianą i po niej.
- To, co użytkownik już wie. Objaw, krok odtworzenia błędu, log lub odnośnik oszczędza agentowi wyszukiwania.
- Rzeczywiste ograniczenia. „Najpierw odtwórz błąd”, „jeszcze nie zmieniaj żadnego kodu”, „bez zmiany zachowania” i „pozwól mi przejrzeć przed kontynuowaniem” zmieniają to, co robi agent.

### Co pominąć {#leave-out}

- Sposób wykonania. Powiedz, co osiągnąć, i zostaw agentowi swobodę znalezienia lepszego sposobu.
- Listę skilli lub kroków. Ręcznie napisana kolejność pomija lub zmienia kolejność kroków, które zachowuje playbook. Wskazuj skill tylko po to, aby zmienić jeden wybór.
- Teorię użytkownika dotyczącą przyczyny, dopóki agent nie sformułuje problemu własnymi słowami. Podane przypuszczenie zawęża poszukiwania.

### Najpierw wczytaj kontekst {#load-the-context-first}

- W przypadku niejasnego zgłoszenia poproś agenta, aby zanim zrobi cokolwiek innego, sformułował zasadniczy problem własnymi, prostymi słowami. Błędne zrozumienie ujawni się, zanim powstanie jakikolwiek kod.
- Na nowym czacie użyj `/recall`, aby przypomnieć wcześniejszą pracę nad tematem. Stare czaty zawierają kontekst, którego brakuje nowemu agentowi.
- Przed zmianą nieznanego kodu zapytaj `/how` o mechanikę działania, a `/why` o przyczyny. Agent bez prześledzonego modelu naprawia objaw w pierwszym prawdopodobnym miejscu.
- Poproś `/teach` o uzasadnienie wyboru, na przykład „przekonaj mnie, że to usuwa przyczynę, a nie objaw”. Uzasadnienie łatwiej sprawdzić niż podsumowanie.

### Projekt przed planem {#design-before-the-plan}

- Nigdy nie przyjmuj pierwszego projektu. Poproś o prototypy kilku opcji, ze zrzutami ekranu lub filmami dla UI, i wybierz na podstawie dowodów.
- Pozwól prototypom odpowiedzieć na otwarte pytania. Nie poddawaj abstrakcyjnego planu przeglądowi adwersaryjnemu, ponieważ osoby przeprowadzające przegląd wymyślają ryzyka, które nigdy nie występują.
- W przypadku współdzielonego pakietu lub API poproś najpierw o README lub samouczek, a następnie wróć od niego do kodu. Dokument staje się celem, względem którego agent sam się sprawdza.
- Proś o plan dopiero po ustaleniu projektu. Każdy krok planu kończy się kontrolą.

### Kontynuuj krótko {#follow-up-short}

- „zrób to”, „kontynuuj” i „działaj dalej do końca” są pełnymi promptami, gdy czat zawiera już zadanie.
- Zacznij od „nowe zadanie”, gdy zmienia się temat. W przeciwnym razie tryb traktuje wiadomość jako następny krok.

### Przed odejściem od zadania {#before-stepping-away}

- Powiedz „idę spać” lub „odchodzę na chwilę”, aby agent przestał zadawać pytania.
- Zapisz ukończenie jako kontrole, które może uruchomić każda iteracja, i przekaż ten warunek do `/loop`.
- Poproś o nowy worktree (osobny katalog roboczy Git) utworzony z nazwanej bazy.
- Odpowiedz z góry na pytania, przy których agent by się zatrzymał, na przykład „nie pytaj mnie przed zrobieniem commita”.
- Poproś o dziennik decyzji do późniejszego audytu.
- Podaj sposób zakończenia: „jeśli po kilku godzinach naprawdę utkniesz, zatrzymaj się i opisz dlaczego”.

### Koryguj jednym wierszem {#steer-in-one-line}

- Powtórz cel: „powiedziałem, że celem jest odtworzenie błędu. jeszcze nie prosiłem o poprawkę.”
- Wskaż zasadę: „zastosuj prove it works. pokaż mi rzeczywisty wynik, a nie log budowania.”
- Nazwa zasady działa, ponieważ agent już przeczytał tę regułę. Jego odpowiedź wskazuje decyzję, którą zmieniła ta reguła.

## Dodatkowy plik: `recipes.md` {#source-recipes}

Podstaw rzeczywiste ścieżki, skille i warunki sprawdzenia ukończenia. Nieformalne sformułowania również działają.

### Zrozumienie {#understand}

- `/poteto-mode przeczytaj <wątek>. sformułuj zasadniczy problem własnymi, prostymi słowami.`
- `/in-your-own-words <długa lub nieuporządkowana prośba>`
- `/sharpen <prompt, który zamierzasz wysłać>`
- `/reframe <to, co budujesz, własnymi słowami>`
- `/poteto-mode zbadaj, dlaczego <objaw>. podaj mi, co wiemy, jakich danych użyto i jakie są najlepsze hipotezy. jeszcze nie zmieniaj żadnego kodu.`
- `użyj /how, aby zrozumieć <podsystem>. następnie użyj /why, aby ustalić, dlaczego ostatnio przestał działać.`
- `/recall moja praca nad <temat> z zeszłego tygodnia, następnie przeczytaj <zgłoszenie>.`
- `/teach wyjaśnij mi, dlaczego zaimplementowano to w ten sposób, a nie <inny sposób>. jakie przyjęto kompromisy?`
- `/poteto-mode przejmij tę gałąź. przeczytaj dziennik decyzji, ustal, co ukończono, i kontynuuj. nie wykonuj ponownie ukończonej pracy.`

### Budowanie {#build}

- Błąd: `/poteto-mode <objaw>. najpierw odtwórz błąd, potem napraw i zweryfikuj.`
- Błąd w aplikacji: `/poteto-mode odtwórz to za pomocą /verify-<app>. jeśli błąd występuje na main, napraw go i pokaż mi film jako dowód.`
- Błąd z tanim testem: `/poteto-mode najpierw odtwórz <błąd>. jeśli istnieje tani sposób testowania, użyj /tdd. potem napraw i uruchom ponownie.`
- Nowa funkcja: `/poteto-mode dodaj <zachowanie>. <obecne dane wyjściowe> pozostają identyczne co do bajtu. zweryfikuj jedno i drugie.`
- Refaktoryzacja: `/poteto-mode przenieś <kod> do jednego modułu, bez zmiany zachowania. najpierw zapisz obecne dane wyjściowe i udowodnij, że po zmianie są niezmienione.`
- Wydajność: `/poteto-mode <operacja> trwa <czas> na <dane testowe>. prześledź ją, napraw zmierzoną przyczynę, pokaż mi stan przed zmianą i po niej.`

### Projektowanie i planowanie {#design-and-plan}

- `/poteto-mode zbuduj prototypy kilku opcji dla <funkcja>. zrób zrzuty ekranu lub filmy, żebym mógł je porównać.`
- `/poteto-mode potrzebujemy <funkcja>. najpierw użyj /architect i odpowiedz na otwarte pytania za pomocą prototypów. pozwól mi przejrzeć przed kontynuowaniem.`
- `/poteto-mode najpierw napisz samouczek pokazujący, jak używałbym <nowy pakiet>. następnie użyj /teach, aby wyjaśnić mi, dlaczego jest lepszy od obecnego.`
- `poproś /arena o drugą opinię na temat tego wątku i naszego podejścia.`
- `/poteto-mode zamień ten projekt w plan. małe, sprawdzalne PR, każdy z własnymi krokami weryfikacji.`
- `/poteto-mode zaplanuj migrację <biblioteka> do <cel>. małe, sprawdzalne PR. wynik musi dokładnie odpowiadać oryginałowi, łącznie z błędami.`

### Przegląd i dostarczanie zmian {#review-and-ship}

- `/interrogate cała gałąź, ale sceptycznie. jeszcze niczego nie zmieniaj. bez czepiania się drobiazgów, chyba że to rzeczywisty błąd lub regresja.` Przeczytaj też listę odrzuconych ustaleń.
- `/no-prose <katalog lub repozytorium>` przeprowadza audyt plików Markdown przeznaczonych dla agentów, koduje reguły możliwe do wymuszenia w kodzie i regułach lintowania oraz ogranicza resztę metodą ślepej ablacji.
- `/create-formal-verification-skill udowodnij, że <właściwość> zachodzi w <moduł>, nawet gdy <kroki> przeplatają się lub są ponawiane.` Po scaleniach lub refaktoryzacjach tego kodu: `/maintain-formal-verification-skill`.
- `/swarm sprawdź każdy pakiet w <katalog> względem jego skryptu kontrolnego. jeden wykonawca na pakiet. jeden raport.`
- `/poteto-mode otwórz PR. małe, uporządkowane commity, dowody w opisie.`
- `/poteto-mode dopilnuj tego PR. doprowadź do pomyślnego przejścia kontroli.` Tylko dla sprawdzenia stanu: `/poteto-mode sprawdź PR <numer>. czy coś pozostało?`
- `/poteto-mode scal stos.`

### Odejście i powrót {#away-and-back}

- `/poteto-mode idę spać. <cel> w nowym worktree utworzonym z <baza>. ukończenie oznacza <kontrole>. prowadź dziennik decyzji. nie pytaj mnie przed zrobieniem commita. /loop do ukończenia. jeśli po kilku godzinach naprawdę utkniesz, zatrzymaj się i opisz dlaczego.`
- `/show-me-your-work przedstaw mi, co zrobiono zeszłej nocy.` Najpierw przeczytaj sekcję Attention.
- `/ketchup` przedstawia zmiany na tym czacie od twojej ostatniej wiadomości i wymienia każdą decyzję, która na ciebie czeka.
- `/poteto-mode pełny autopilot dla tej kolejki. każdy element jest niezależny.`
- `/poteto-mode prowadź te zmiany na autopilocie, ale nie scalaj. ja je scalę.`
- `/reflect zapisz wnioski, aby następne uruchomienie ich nie powtórzyło.` Zatwierdzaj tylko zmiany, które wpływają na przyszłą decyzję.
- `/bro` formułuje ponownie ostatnią odpowiedź prostymi słowami.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-help/SKILL.md</div>

<<< @/sources/skills/poteto-help/SKILL.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-help/references/prompting.md</div>

<<< @/sources/skills/poteto-help/references/prompting.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-help/references/recipes.md</div>

<<< @/sources/skills/poteto-help/references/recipes.md {md}

</details>
