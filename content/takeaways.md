@@pl-guide
**Po co jest.** Łączy elementy pstack w jedno wyjaśnienie tego, dlaczego wtyczka ogranicza powstawanie niedbałego kodu.

**Kiedy użyć.** Po przeczytaniu wprowadzenia lub oficjalnego przewodnika, gdy chcesz ocenić, które rozwiązania przenieść do własnej pracy.

**Co daje w praktyce.** Otrzymujesz listę mechanizmów, które działają na kolejnych etapach pracy, oraz wskazówki, od czego zacząć we własnym projekcie.

@@en-guide
**Purpose.** Connects the elements of pstack into one explanation of why the plugin reduces sloppy code.

**When to use.** After reading the introduction or the official guide, when you want to decide which practices to adopt in your own work.

**In practice.** You get a list of mechanisms that operate at successive stages of work and guidance on where to start in your own project.

@@pl
## Każda warstwa odpowiada za inny rodzaj kontroli

[Architektura pstack](site:structure/architecture) rozdziela wybór sposobu pracy, kolejność kroków, wykonanie konkretnych czynności i kryteria decyzji. Użytkownik podaje cel przez [`/poteto-mode`](site:entry/poteto-mode). Playbook dostarcza kroki, o których użytkownik mógłby zapomnieć. Skille narzędziowe określają, jak wykonać dany krok, a zasady rozstrzygają, którą z możliwych decyzji wybrać.

## Przed napisaniem kodu: dowody i wybór projektu

- Przy naprawie błędu agent najpierw go odtwarza i szuka [przyczyny źródłowej](site:principles/fix-root-causes). Nie poprawia pierwszego miejsca, które wygląda na podejrzane.
- Przed napisaniem logiki określa strukturę danych. Gdy zmiana przekracza granicę funkcji, `architect` ustala typy i granice modułów.
- Gdy nie wiadomo, który wariant jest lepszy, agent buduje prototypy lub porównuje kilka rozwiązań przez `arena`.

## Podczas pracy: małe zmiany i podział odpowiedzialności

Zasady preferują usuwanie kodu i najmniejszą zmianę rozwiązującą problem. Agent prowadzący deleguje pracę [subagentom](site:agents/poteto-agent), ale sam przegląda diff i odpowiada za wynik. [Reguły dla subagentów](site:agents/worker) przekazują im te same wymagania niezależnie od tego, kto je uruchomił.

Agent może samodzielnie podejmować odwracalne decyzje. Zatrzymuje się przed działaniami nieodwracalnymi, takimi jak wdrożenie, usunięcie danych czy wymuszone wypchnięcie zmian do współdzielonej gałęzi.

## Po zmianie: porządki i niezależna weryfikacja

Przed przeglądem kod jest czyszczony, a komentarze sprawdza [Comment Sicko](site:agents/comment-sicko), który ich nie napisał. Weryfikacja odbywa się na prawdziwej aplikacji. Udane budowanie programu nie wystarcza. Przed scaleniem zmianę sprawdza inny agent niż ten, który ją napisał.

## Po wielu zadaniach: wnioski zapisane w repozytorium

Jeśli agent powtarza ten sam błąd, `/correct` zmienia architekturę, typy, reguły lintera lub testy. Dokumentacja jest ostatnim wyborem, ponieważ pominięcie zapisanej reguły nie powoduje automatycznego błędu. Dzięki temu kolejne zadania zaczynają się w środowisku, które lepiej zapobiega znanym pomyłkom.

## Od czego zacząć

1. Uruchom `/setup-pstack` i przygotuj skill weryfikacyjny dla swojego projektu, zgodnie z rozdziałem [Instalacja i konfiguracja](site:guide/01-setup).
2. Wykonaj jedno małe, prawdziwe zadanie, podając cel i warunek zakończenia.
3. Sprawdź dowody przedstawione przez agenta.
4. Gdy ten sam błąd powtórzy się drugi raz, usuń jego przyczynę w repozytorium.
5. Dopiero potem zostawiaj agenta z [pracą bez nadzoru](site:guide/07-overnight) lub uruchamiaj [automatyzację Benny](site:benny/index).

@@en
## Each layer controls a different aspect

The [pstack architecture](site:structure/architecture) separates the choice of working method, the sequence of steps, the execution of specific activities, and decision criteria. The user provides a goal through [`/poteto-mode`](site:entry/poteto-mode). The playbook supplies steps the user might forget. Tool skills define how to perform a step, and principles determine which of the possible decisions to choose.

## Before writing code: evidence and design choices

- When fixing a bug, the agent first reproduces it and looks for the [root cause](site:principles/fix-root-causes). It does not patch the first place that looks suspicious.
- Before writing logic, it defines the data shape. When a change crosses a function boundary, `architect` settles types and module boundaries.
- When it is unclear which option is better, the agent builds prototypes or compares several solutions with `arena`.

## During work: small changes and divided responsibility

The principles favor deleting code and making the smallest change that solves the problem. The leading agent delegates work to [subagents](site:agents/poteto-agent), but reviews the diff itself and remains responsible for the result. The [worker rules](site:agents/worker) give subagents the same requirements regardless of who started them.

The agent can make reversible decisions on its own. It pauses before irreversible actions, such as a deployment, data deletion, or a force-push to a shared branch.

## After the change: cleanup and independent verification

The code is cleaned before review, and comments are checked by [Comment Sicko](site:agents/comment-sicko), which did not write them. Verification takes place in the real application. A successful build is not enough. Before merging, the change is checked by an agent other than the one that wrote it.

## After many tasks: lessons recorded in the repository

If an agent repeats the same mistake, `/correct` changes the architecture, types, lint rules, or tests. Documentation is the last choice, because skipping a written rule does not automatically cause a failure. As a result, subsequent tasks start in an environment that better prevents known mistakes.

## Where to start

1. Run `/setup-pstack` and prepare a verification skill for your project, as described in [Set up pstack](site:guide/01-setup).
2. Complete one small, real task, stating the goal and the completion condition.
3. Check the evidence presented by the agent.
4. When the same mistake occurs a second time, remove its cause in the repository.
5. Only then leave the agent with [unattended work](site:guide/07-overnight) or start the [Benny automation](site:benny/index).
