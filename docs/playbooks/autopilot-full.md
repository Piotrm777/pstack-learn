---
title: "Pełny autopilot"
description: "Playbook Autopilot-full z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Pełny autopilot

<span class="doc-tag">Playbook · <code>autopilot-full</code></span>

<GuideBox>

**Po co jest ten playbook.** Prowadzi całą kolejkę niezależnych zadań od implementacji do scalenia. Każdy PR ma własnego agenta, a osobna grupa agentów, która nie pisała kodu, sprawdza zmiany przed scaleniem.

**Kiedy go użyć.** Gdy operator przekazuje agentom listę zadań i zezwala na ich samodzielne dostarczenie. Jeśli zmiany mają czekać na decyzję człowieka, służy do tego wariant bez scalania, Autopilot-stack.

**Co daje w praktyce.** Główny agent nadzoruje pracę, co godzinę sprawdza, czy nikt nie utknął, i pilnuje ograniczeń ustalonych przez operatora. Każdy wykonawca regularnie zapisuje stan pracy, aby po awarii inny agent mógł ją przejąć.

</GuideBox>

## Tłumaczenie

### Autopilot-full {#autopilot-full}

**Ty odpowiadasz za werdykty, nigdy za PR. Jeden właściciel prowadzi każdy PR od zbudowania do scalenia i nic nie zostaje scalone, dopóki twoja grupa równoległych agentów, która nigdy nie pisała tego kodu, nie udowodni poprawności scalanych zmian.**

Werdykt obejmuje jeden zestaw zmian (patch), a pomyślne CI obejmuje jeden ostatni commit. Krok 4 uruchamia pełną grupę weryfikującą raz i ponownie tylko przy dużej zmianie. Reguła patch-id z `playbooks/shipping.md` może zachować wynik danej ścieżki weryfikacji, a każdy nowy ostatni commit wymaga własnego pomyślnego CI.

1. **Ograniczenia operatora mają pierwszeństwo.** Upoważnienie obejmuje tylko pozycje z kolejki, więc pozycje, które operator wskazał jako swoje, oraz PR spoza kolejki zatrzymują się na etapie gotowości do scalenia. Prośba o przedstawienie planu nie jest zgodą na rozpoczęcie pracy.
2. **Uruchom jednego właściciela na każdy PR i przechowuj jego pracę tam, gdzie znajdzie ją zastępca.** Ustal platformę repozytorium raz dla całego programu. Domyślnym narzędziem jest GitHub CLI (`gh`). Jeśli `command -v origin` zakończy się powodzeniem i Origin potrafi rozpoznać repozytorium, używaj `origin pr` do każdej operacji na PR. W przeciwnym razie pozostań przy `gh` i odnotuj użycie rozwiązania zastępczego. Nigdy nie wymagaj Graphite (`gt`). Każdy właściciel to agent Cursor w chmurze, który buduje zmianę, otwiera swój PR zgodnie z `playbooks/opening-a-pr.md`, udowadnia działanie zmiany na rzeczywistym artefakcie, pilnuje PR zgodnie z `playbooks/babysit.md`, aż kontrole zakończą się powodzeniem, i scala go, gdy kroki 4 i 5 na to pozwolą. Tam, gdzie tamten playbook każe zgłosić potrzebę rebase, właściciel wykonuje rebase własnej gałęzi i publikuje ją przez `git push --force-with-lease`.

   Otwórz PR wcześnie, aby CI i boty działały równolegle z pracą. Kod jest gotowy dopiero po usunięciu zbędnych elementów (skill `deslop` z wtyczki `cursor-team-kit` (`/deslop`)) i przejściu `/no-comments`, więc pełna grupa weryfikująca działa na ukończonym kodzie. Następnie wykonaj rebase na bieżącą główną gałąź i zgłoś ostatni commit z gotowym kodem przed samodzielnym udowodnieniem działania, aby weryfikacja odbywała się na bazie, z którą zestaw zmian zostanie scalony. Zgłaszaj każdy kolejny ostatni commit oraz gotowość do scalenia po zakończeniu samodzielnego dowodu, CI i pilnowania PR. Kolejne rundy poprawek pozostają na tej bazie, chyba że główna gałąź powoduje konflikt, psuje CI albo wprowadza znaną równoległą zmianę w tych samych plikach, ponieważ każdy rebase uruchamia CI od nowa. Uruchom kontrole repozytorium dla zmienionych ścieżek na zatwierdzonym ostatnim commicie przed wypchnięciem gotowego kodu oraz przed każdym późniejszym wypchnięciem wymagającym weryfikatora.

   Załóż, że maszyna wirtualna ulegnie awarii. Niedługo po rozpoczęciu wypchnij zmiany i rozpocznij zapis decyzji w magazynie agenta głównego (ścieżka w prompcie systemowym) zgodnie ze skillem **show-me-your-work**, a następnie wypychaj każdą ukończoną część przed rozpoczęciem następnej. Każdy, kto uruchamia subagenta, zapisuje w tym magazynie jego identyfikator, stan oraz czas, po którym należy uznać go za zablokowanego, ustalony na podstawie poprzednich uruchomień tego rodzaju, aby agent główny mógł go sprawdzić, jeśli agent nadrzędny przestanie działać. Wypychaj zmiany wymuszenie tylko do własnej gałęzi, z `--force-with-lease` przypisanym do SHA, który ostatnio wypchnąłeś lub przejąłeś, a gdy zauważysz wypchnięcie, którego nie wykonałeś, zatrzymaj się i zgłoś to agentowi głównemu.
3. **Uruchamiaj właścicieli równolegle, wychodząc od głównej gałęzi, nigdy w stosie,** aby każdy PR był scalany samodzielnie.
4. **Zweryfikuj grupą agentów jeden raz.** Pełna grupa działa raz, na ostatnim commicie z gotowym kodem. Kolejna pełna grupa działa tylko przy nowym zachowaniu, przeprojektowaniu lub dużym nowym diffie. Rebase, rozwiązanie konfliktu scalania lub drobna poprawka otrzymują jednego weryfikatora na nowym ostatnim commicie, a zmiana dotycząca wyłącznie sformułowań nie otrzymuje żadnego. Rozdziel pracę między niezależnych weryfikatorów na SHA z gotowym kodem zgodnie ze skillem **swarm**. Ponownie uruchamiają oni kontrole, udowadniają kluczowe zachowanie na żywo w rzeczywistym interfejsie za pomocą jego skilla sterującego (takiego jak `control-ui` lub `control-cli` z `cursor-team-kit`) albo wskazanego z nazwy narzędzia sterującego oraz przeprowadzają audyt diffa. Werdykt nie jest w pełni pozytywny bez ścieżki weryfikacji na żywo ani przed przeprowadzeniem przez ciebie audytu dowodów dołączonych do raportu gotowości do scalenia, ponieważ żadna ścieżka weryfikacji nie ufa twierdzeniu, którego nie sprawdziła.

   Blokuj PR tylko z powodu problemu, który możesz wykazać: uruchomienia zakończonego niepowodzeniem na ostatnim commicie albo linii dokumentacji, którą PR uczynił błędną. Problem istniejący już w bazie PR, niezależnie od tego, czy jest nią główna gałąź, czy PR poniżej w stosie, nie blokuje, chyba że PR go kopiuje lub po raz pierwszy do niego prowadzi. Blokuje tylko błąd, na który natrafiłby użytkownik, nieudana kontrola lub błędna dostarczona dokumentacja, a wszystko inne trafia do zadania następczego.
5. **Właściciel scala tylko to, co zweryfikowałeś, po przetestowaniu na głównej gałęzi, z którą zmiana zostanie scalona.** Samo pomyślne CI nigdy nie upoważnia do scalenia. Gdy ścieżki weryfikacji grupy agentów się rozpoczną, przygotowanie do scalenia wykonuje rebase na bieżącą główną gałąź, zgłasza nowy ostatni commit i czeka na pomyślne CI.

   Tuż przed scaleniem pobierz główną gałąź i sprawdź, czy jej zmiany mogą wpłynąć na zestaw zmian, ponieważ wykonywanie rebase po każdej zmianie głównej gałęzi nigdy się nie kończy. Wykonaj rebase i poczekaj na CI, gdy kod, który miałby zostać scalony, nigdy nie był testowany, na przykład przy konflikcie, pliku zmienionym przez obie strony lub zmianie zestawu kontroli uruchamianych dla PR. Plik blokady zależności (lockfile) zmieniony przez obie strony nie wymaga rebase, gdy instalacja z zamrożonymi wersjami przechodzi na wyniku scalenia, a pakiety zmieniane przez PR są tam rozwiązywane tak samo jak na ostatnim commicie, ponieważ ta instalacja testuje plik blokady, który zostałby scalony, a nieudana instalacja oznacza, że rebase musi to naprawić. Gdy główna gałąź zmieniła kod wywołujący zmieniany kod lub coś, od czego zestaw zmian zależy, na przykład wywoływany kod albo wersję zależności, uruchom kontrole zestawu zmian na wyniku scalenia i scal po ich pomyślnym zakończeniu. W pozostałych przypadkach scalaj. Jeśli główna gałąź wymusiłaby trzeci rebase po przygotowaniu do scalenia, wstrzymaj się i zgłoś to agentowi głównemu, który ustali kolejność kolidujących prac.
6. **Prowadź warstwę główną.** Wszystko, co łagodzi kontrolę, na przykład zwiększony budżet lub wpis na liście dozwolonych, wymaga dowodu od weryfikatora, a następnie twojego nowego potwierdzenia, ponieważ to właścicielowi zależy na pomyślnym wyniku. Przy upoważnieniu obejmującym zatwierdzenia to potwierdzenie jest zatwierdzeniem, a zapis właściciela wskazuje twoje potwierdzenie, aby ścieżka weryfikacji mogła je sprawdzić. Wyłączona lub złagodzona kontrola zawsze zostaje usunięta, ponieważ przestaje chronić przed każdym przypadkiem. Nigdy nie udzielaj zatwierdzenia wymaganego przez platformę repozytorium ani go nie omijaj, ponieważ żadne potwierdzenie go nie obejmuje.

   Po zgodzie operatora uruchom `/loop 1h`, aby przeprowadzać audyt, dopóki nie pozostanie żadna delegowana praca, ponieważ długie uruchomienia odbiegają od planu, a agenci zatrzymują się bez sygnału. Każdy cykl ponownie czyta ten playbook z głównej gałęzi i usuwa rozbieżności, takie jak niezgłoszony ostatni commit lub niezarejestrowany agent, zlecając ich właścicielowi ich zapisanie, ponieważ rozbieżność jest luką w zapisie, a nie zatrzymaniem pracy. Sprawdza każdego agenta, aż do najniższych ścieżek weryfikacji, i ocenia każdego po skutkach jego działań, ponieważ tekst stanu i podsumowania mogą ukrywać zablokowanego agenta podrzędnego. Agent jest zablokowany, gdy zgłasza błąd, nie może rozpocząć kolejnych tur lub nie pokazuje niczego nowego po upływie czasu uznania go za zablokowanego; zablokowany jest też właściciel, który do pierwszego cyklu ani nie wypchnął zmian, ani nie zapisał wiersza w zapisie decyzji. Agent czekający na ciebie lub operatora nie jest zablokowany, więc mu odpowiedz. Natychmiast zastąp zablokowanego agenta, nie czekając na zakończenie jego zatrzymywania. Cykl, który zmienił coś istotnego dla operatora, kończy się przekazaniem mu aktualnych informacji zgodnie ze skillem **ketchup**, a cykl, który niczego nie zmienił, pozostaje cichy.
7. **Natychmiast zakończ działania na polecenie zatrzymania od operatora.** Wstrzymanie dociera do każdego właściciela jako zakaz wszelkich zapisów. Każdy zgłasza, na jakim jest etapie, i zachowuje swoje instrukcje, dopóki operator go nie zwolni z wstrzymania.

**Odpowiedź:** przekaż operatorowi aktualne informacje zgodnie ze skillem **ketchup**, obejmując stan i werdykt każdego PR, to, co scalono, potwierdzenia i ich uzasadnienie, otwarte ograniczenia operatora oraz odłożone zadania następcze, z odnośnikami do każdego PR i zapisów pracy.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/autopilot-full.md</div>

<<< @/sources/skills/poteto-mode/playbooks/autopilot-full.md {md}

</details>

Zobacz też: [Autopilot dla stosu zmian](/playbooks/autopilot-stack), [Dostarczanie zmian](/playbooks/shipping), [Pilnowanie PR](/playbooks/babysit).
