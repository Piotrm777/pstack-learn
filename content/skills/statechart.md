@@pl-guide
**Po co jest ten skill.** Sprawdza model TLA+ lub dowód w Lean 4 i przedstawia wynik jako diagram Mermaid opisany językiem użytkownika.

**Kiedy go użyć.** Gdy chcesz zobaczyć, jak system przechodzi między stanami, znaleźć najkrótszą drogę do błędu albo ocenić, na czym opiera się dowód formalny. Wywołaj go poleceniem `/statechart`.

**Co daje w praktyce.** Diagramy i raport wskazujący naruszone reguły lub nieudowodnione fragmenty dowodu. Każdą ścieżkę błędu modelu opisującego kod agent odtwarza następnie na rzeczywistym kodzie.

@@en-guide
**Purpose.** Checks a TLA+ model or a Lean 4 proof and presents the result as a Mermaid chart described in the user's words.

**When to use it.** When you want to see how a system moves between states, find the shortest path to a bug, or assess what a formal proof relies on. Invoke it with `/statechart`.

**What it gives you.** Charts and a report identifying broken rules or unproven parts of a proof. The agent then replays each bug path of a model that describes code against the real code.

@@pl
**Opis:** Sprawdź model TLA+ za pomocą TLC lub dowód w Lean 4 i narysuj go jako diagram Mermaid. Dla TLA+ raportuj najkrótsze ścieżki błędów, a dla Lean 4 przedstawiaj prostym językiem grafy lematów, drzewa dowodów, luki, kroki zakończone niepowodzeniem, kod natywny i niestandardowe aksjomaty. Używaj dla `/statechart`.

Narysuj, jak system TLA+ przechodzi między stanami lub jak działa dowód w Lean 4, używając słów operatora.

### Uruchamianie

`scripts/statechart` uruchamia `scripts/statechart.ts` za pomocą Node od 22.18 do 22.x, Node 23.6 lub nowszego, Bun 1.1.5 lub nowszego albo Deno 2.0 lub nowszego. W natywnym systemie Windows uruchom `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts` za pomocą Node od 22.18 do 22.x lub Node 23.6 albo nowszego. Pierwszy argument pozycyjny wybiera tryb TLA+ lub Lean 4. W obu trybach katalog `--out DIR` musi być nowy lub pusty.

#### Modele TLA+

Pracuj w folderze tymczasowym poza repozytorium, napisz specyfikację TLA+ i jej konfigurację, a następnie uruchom:

[[copy-code-1]]

Pierwsze uruchomienie TLA+ instaluje TLC i Javę za pomocą mise i wymaga dostępu do sieci. `--tactics` dotyczy tylko plików `.lean` i kończy działanie kodem 2 dla danych wejściowych `.tla`.

#### Dowody w Lean 4

Uruchom dla pliku `.lean` przypiętego do Lean `v4.34.1` albo samodzielnego pliku `.lean` bez `lean-toolchain`:

[[copy-code-2]]

- `THEOREM` przyjmuje pełną nazwę deklaracji lub unikalny sufiks z kropkami w `FILE.lean`. Deklaracje niebezpieczne i definicje niebędące twierdzeniami kończą działanie kodem 2.
- Wskaż w `--out` folder tymczasowy poza repozytorium, aby diagramy nie trafiały do pobranego kodu. Bez `--out` wynik trafia do `<short-theorem>-proof` obok `FILE.lean`.
- `--view FILE` stosuje moduł widoku z prostym językiem do `lemmas.mmd` i `proof.mmd`.
- `--tactics` pokazuje surowe wiersze taktyk Lean wewnątrz prostokątów `proof.mmd`.
- `--config` dotyczy tylko specyfikacji TLA+ i kończy działanie kodem 2 dla danych wejściowych `.lean`.
- Wyszukiwanie łańcucha narzędzi sprawdza `LEAN_SYSROOT`, następnie `lean` i `lake` w `PATH` z katalogu głównego pakietu, a potem przypiętą instalację `mise` `http:lean` dla `v4.34.1`. Każdy znaleziony plik wykonywalny musi zgłaszać `v4.34.1`. Każde inne przypięcie lub inna wersja kończy działanie kodem 2.
- Uruchomienia na pakiecie Lake wywołują `lake setup-file` w miejscu. `lake setup-file` zapisuje dane w ignorowanym przez Git folderze `.lake/` i może utworzyć `lake-manifest.json`, gdy pakiet go nie ma. Najpierw skopiuj pakiet Lake do folderu tymczasowego, aby `.lake/` nie trafił do pobranego kodu.

### Proces pracy z TLA+

#### Napisz specyfikację

- Zapisz każdą regułę, na którą zgadza się operator, jako `INVARIANT`. Reguła może sprawdzać ekran, wynik, zapisaną wartość lub wiadomość. Dodaj każdą zmienną potrzebną regule i nigdy nie osłabiaj reguły, aby była spełniona.
- Zapisz `Next` jako alternatywę działań, na przykład `YouPressPlay \/ YouPressStop`. W przeciwnym razie TLC nazwie każdy krok `Next`.
- Stan bez przejścia wychodzącego narusza `NoDeadlock`, nawet gdy jest prawidłowym stanem końcowym. Jeśli `INVARIANT` lub `PROPERTY` już używa `NoDeadlock`, nazwa reguły to `CHECK_DEADLOCK`. Dodaj do `Next` puste działanie stanu końcowego, na przykład `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`, i opisz je w `step()`.

#### Wybierz diagram TLA+

Umieść etykiety stanów operatora, etykiety strzałek, fazy, kolory i tytuł w module `--view FILE`. Jego eksport `state(vars)` wybiera postać diagramu:

- Ciąg znaków rysuje płaski diagram: `export const state = (v) => (v.paid ? "Paid" : "Paying");`
- Tablica rysuje stany nadrzędne: `export const state = (v) => v.main.split(".");`
- Obiekt rysuje jeden równoległy region dla każdego klucza: `export const state = (v) => ({ Playback: v.playback, Volume: v.volume });`

Oznaczaj stany tym, co operator widzi lub co go interesuje, na przykład „Płatność w toku” lub „Dzierżawa utrzymana, zapis oczekuje”, bez nazw zmiennych. W `vars` sekwencja TLA+ jest obiektem z kluczami od 1, więc `v.pc[1]` to `pc[1]`. Zbiór jest tablicą.

Wyeksportuj `step(action, from, to)`, aby oznaczać strzałki na podstawie nazwy działania TLC oraz `vars` przed przejściem i po nim. Pisz, co według operatora się dzieje, na przykład „naciskasz odtwarzanie” lub „połączenie kończy się niepowodzeniem”, bez kodu i nazw działań TLA+. Nadaj dwóm działaniom tę samą etykietę, gdy powodują to samo przejście na diagramie, aby współdzieliły jedną strzałkę.

Gdy krok wymaga warunku, dopisz go w nawiasach kwadratowych słowami operatora, na przykład `naciskasz odtwarzanie [podczas wczytywania pliku]`. Na diagramie z regionami pomijaj nawiasy dla innych regionów. Polecenie automatycznie dodaje warunki innych regionów, na przykład `[when Offline]`, a własne nawiasy je nadpisują. Gdy o stanie docelowym decyduje wartość bez etykiety, nazwij rezultat w etykiecie, na przykład „odczyt listy kończy się niepowodzeniem”.

Widok może również eksportować trzy opcjonalne właściwości:

- `group(vars)` zwraca nazwę fazy. Stan diagramu nie otrzymuje koloru, gdy jego stany modelu należą do różnych grup.
- `colors` przypisuje każdej nazwie grupy kolor `blue`, `orange`, `purple`, `yellow`, `teal`, `tan` lub `pink`.
- `title` ustawia nagłówek diagramu.

Spraw, aby `state()`, `group()` i `step()` zależały tylko od swoich argumentów. Polecenie wywołuje `state()` i `group()` najwyżej raz dla każdego stanu modelu, wywołuje `step()` najwyżej raz dla każdego kroku i ponownie wykorzystuje te odpowiedzi zarówno dla diagramu, jak i dla `report.md`.

Diagram pomija kroki pozostające w obrębie jednej etykiety stanu. Podziel etykietę, gdy operator musi zobaczyć taki krok.

Dąż do 20 strzałek lub mniej. Najpierw uogólnij etykiety `state()`. Połącz wartości, które zachowują się podobnie, i usuń szczegóły, których operator nie potrzebuje, na przykład trwające wywołanie, którego powrót niczego nie zmienia. Zachowaj każdy stan ścieżki błędu i każde oznaczenie. Nigdy nie zmieniaj stanu `breaks` na `mayBreak` ani nie łącz stanów, które naruszają różne reguły. Jeśli diagram nadal jest zbyt przeładowany, zwracaj `null` z `step()` dla niepotrzebnych kroków, takich jak ogólny reset lub zduplikowana strzałka. Ukrywając kroki, przestrzegaj czterech reguł:

- Zachowaj osiągalność każdego stanu diagramu strzałkami ze stanu początkowego.
- Zachowaj co najmniej jedną strzałkę wychodzącą z każdego stanu diagramu, który może wykonać krok w modelu.
- Ukryj wszystkie kroki stojące za strzałką albo żaden z nich, aby nie zawężać jej warunku.
- Wymień ukryte kroki przy przekazywaniu wyniku.

#### Przeczytaj raport TLA+

- Stan otrzymuje `breaks`, gdy każdy stojący za nim stan modelu narusza regułę, a `mayBreak`, gdy naruszają ją tylko niektóre. Legenda wymienia naruszone reguły dla każdego oznaczenia i łączy wiele reguł w jednym oznaczeniu, dlatego przy przekazywaniu wyniku podaj, który stan narusza którą regułę. Na diagramie z regionami stan otrzymuje oznaczenie, gdy każda kombinacja stanów regionów, która go zawiera, może naruszyć regułę. Gdy kombinacja może naruszyć regułę, a żaden z jej stanów nie ma oznaczenia, każdy stan w tej kombinacji otrzymuje oznaczenie.
- TLC przeszukuje także stany po naruszeniu reguł, więc diagram obejmuje stany po wystąpieniu błędu, a nieograniczony model może działać w nieskończoność. Utrzymuj małe wartości stałych lub dodaj `CONSTRAINT`.
- Przy `VIEW` lub `SYMMETRY` TLC łączy równoważne stany w jednego reprezentanta. Strzałka może wskazywać tego reprezentanta zamiast stanu osiągniętego przez krok, a `report.md` odnotowuje takie przypadki.
- TLC sprawdza reguły w stanach wykraczających poza `CONSTRAINT` lub `ACTION_CONSTRAINT`, ale ich nie przeszukuje ani nie sprawdza w nich zakleszczeń. Diagram rysuje stan poza ograniczeniem tylko wtedy, gdy kończy się w nim najkrótsza ścieżka błędu, a `report.md` podaje tę ścieżkę. TLC sprawdza również reguły po krokach wykluczonych przez `ACTION_CONSTRAINT`, nawet gdy inna ścieżka dociera do następnego stanu. Diagram rysuje wykluczony krok tylko wtedy, gdy kończy się nim najkrótsza ścieżka błędu.
- Polecenie uruchamia TLC z jednym procesem roboczym na konfiguracji w zapisanej postaci. Gdy reguła zostaje naruszona, usuwa tę regułę i ponownie uruchamia TLC, aż żadna reguła nie będzie naruszona. Ponowne uruchomienia po pierwszym naruszeniu zatrzymują się przy 100 000 różnych stanów. Jeśli ponowne uruchomienie osiągnie ten limit lub zatrzyma się z powodu błędu, `report.md` wymienia pominięte reguły w sekcji „Rules not checked”, a diagram pozostawia je bez oznaczeń. Te reguły mogą być spełnione lub naruszone. Usuń naruszone reguły z konfiguracji lub zmniejsz model, aby je sprawdzić. Ponieważ moduł ograniczający zmienia kolejność zmiennych TLC, ponowne uruchomienie `PROPERTY` może zwrócić inny kontrprzykład.
- `tlc.out` zawiera dane wyjściowe TLC dla konfiguracji w zapisanej postaci. Gdy diagram pomija ścieżkę błędu naruszonej reguły, `tlc-RULE.out` zawiera dane wyjściowe uruchomienia, które ją znalazło. Gdy Java działa z `-XX:+UseParallelGC`, a TLC powtarza swoje pierwsze ostrzeżenie, `tlc.out` zapisuje to ostrzeżenie raz, ponieważ TLC pomija duplikat w danych wyjściowych `-tool`.

### Proces pracy z Lean 4

Jedno uruchomienie raz opracowuje `FILE.lean` i zapisuje do czterech plików w `--out`:

- `lemmas.mmd` rysuje zależności twierdzenia jako `flowchart TD`, z limitem 60 węzłów. Każdy lemat zaczyna się od podsumowania swojego komentarza dokumentacyjnego, przyciętego na granicach słów lub zdań składowych, umieszczonego nad jego krótką nazwą, a legenda zawiera informację `Arrows mean uses`. Krawędzie ciągłe przechodzą tylko przez elementy pomocnicze kompilatora. Krawędzie kropkowane `via def` przechodzą przez definicje użytkownika, definicje nieprzezroczyste lub typy indukcyjne. Grube krawędzie wyznaczają najkrótsze nieudowodnione ścieżki.
- `proof.mmd` rysuje drzewo dowodu jako `flowchart TD`, gdy twierdzenie ma kroki taktyczne, z limitem 40 bloków. Prostokąty pomijają wstępy dotyczące typów i wiązań oraz usuwają powtarzające się prefiksy nadrzędne, takie jak `mp.`, z zagnieżdżonych podziałów. Tłumaczą standardowe znaczniki przypadków Lean `mp`, `mpr`, `inl`, `inr`, `zero`, `succ`, `nil`, `cons`, `true` i `false` na prosty angielski. Bez `--tactics` prostokąty pomijają surowe skrypty taktyk i pokazują twierdzenia, nowe założenia lokalne, wywołane lematy oraz wyniki: `Proven`, `Unproven gap (sorry)`, `Failing step`, `Open goal` lub `Depends on unproven gap`.
- `report.md` wymienia werdykt audytu, najkrótsze nieudowodnione ścieżki, pełną listę aksjomatów, nieskrócone hipotezy, cele i skrypty taktyk dla każdego bloku, sformułowania lematów oraz komunikaty diagnostyczne Lean ograniczone do docelowego twierdzenia.
- `facts.json` przechowuje JSON w formacie `format: 1` z `scripts/lean/Extract.lean`.

#### Napisz widok dla Lean 4

Umieść proste tytuły, podsumowania twierdzeń, nazwy grup i opisy gałęzi w module `--view FILE`:

- `title` jest ciągiem znaków lub obiektem `{ lemmas?: string, proof?: string }`.
- `lemma(info)` zwraca prosty ciąg znaków, `{ label, group?, hide? }`, `null`, aby ukryć poprawny lemat pomocniczy, lub `undefined`.
- `group(info)` zwraca prosty tytuł podgrafu zastępujący surowe nazwy modułów, `null` lub `undefined`.
- `branch(info)` zwraca prosty ciąg znaków lub `{ label, detail? }` dla węzła drzewa dowodu. `info` zawiera stabilne wartości `id`, takie jak `"root"` i `"root.0"`, oraz `goal`, `newHyps`, `tactics`, `lemmas`, `status`, `caseTag`, `rawCaseTag`, `depth`, `isRoot`, `isLeaf` i `times`. Gdy `times > 1` łączy gałęzie o różnych celach, `info.goal` ma wartość `""`, a `info.newHyps` jest puste.
- `caseLabel(tag, info)` zwraca prostą etykietę krawędzi dla rozgałęzienia lub `undefined`.

Kompilator wymusza trzy reguły poprawności:

- Widok nigdy nie może ukryć docelowego twierdzenia, żadnego węzła z `sorry` lub krokiem zakończonym niepowodzeniem, żadnego niestandardowego aksjomatu, żadnego węzła obliczeń natywnych ani żadnego lematu zależnego od nieudowodnionej luki lub aksjomatu. Jeśli widok próbuje ukryć któryś z nich, polecenie kończy działanie kodem 2.
- Widok nigdy nie może zmienić klas zaufania ani zmienić nieudowodnionej gałęzi na zieloną. Klasy stanu, czerwone lub bursztynowe kształty, grube krawędzie i oznaczenia zaufania zawsze pochodzą z faktów Lean.
- Gdy widok ukrywa poprawny lemat pomocniczy, kompilator łączy przechodnie krawędzie zależności przez ten lemat, zachowuje wszystkie aksjomaty, aby `checkAxioms` nadal było zgodne z `Lean.collectAxioms`, i zapisuje liczbę ukrytych elementów w legendzie diagramu oraz w `report.md`.

#### Kody zakończenia i granica zaufania

- Kod zakończenia `0` oznacza zamknięty dowód, który używa co najwyżej `propext`, `Classical.choice` i `Quot.sound`.
- Kod zakończenia `1` oznacza ustalenie audytu: `sorry`, krok zakończony niepowodzeniem w docelowym twierdzeniu, otwarty cel, niesprawdzony kod natywny, taki jak `native_decide` lub `Lean.ofReduceBool`, albo niestandardowy aksjomat.
- Kod zakończenia `2` oznacza nieprawidłowe argumenty, błędny eksport `--view` lub naruszenie poprawności, nieobsługiwane przypięcie wersji Lean, plik z nagłówkiem `module`, brakujące lub niejednoznaczne twierdzenie albo naruszenie niezmiennika `checkAxioms` lub `checkTree`.
- Kod zakończenia `130` lub `143` oznacza, że `SIGINT` lub `SIGTERM` zatrzymał uruchomienie, zakończył grupę procesów roboczych i nic nie zapisał.

Ekstrakcja taktyk opracowuje kod pakietu, dlatego diagramy Lean wyjaśniają dowody i nie zastępują samodzielnego budowania ani kontroli weryfikującej aksjomaty.

### Pokaż diagram

Pokaż `chart.mmd` dla TLA+ albo najpierw `lemmas.mmd`, a `proof.mmd` jako opcjonalne uszczegółowienie dla Lean 4, w postaci bloków kodu `mermaid`.

Dla TLA+ limit diagramu wynosi 500 stanów zliczonych przez TLC na konfiguracji w zapisanej postaci. Powyżej 500 stanów polecenie rysuje tylko ścieżki błędów i nie zapisuje `chart.mmd`, gdy żadna reguła nie jest naruszona. Nadal sprawdza każdą regułę, a `report.md` podaje liczbę stanów i każdą ścieżkę błędu. Zmniejsz model, aby narysować cały graf.

Renderuj diagramy za pomocą Pele zgodnie z `references/render.md`, gdy operator prosi o obraz lub diagram jest zbyt duży, aby czytać go jako tekst. Nie używaj innego renderera, chyba że operator o to poprosi.

### Przekaż wynik

Przekaż operatorowi każdy diagram, jego tekst Mermaid oraz polecenie ponownie generujące pliki do nowego folderu `--out`.

- Dla TLA+ dodaj jeden wiersz dla każdego błędu z regułą, zdaniem operatora opisującym tę regułę i ponumerowaną ścieżką z `report.md`. Podaj, co model pomija, oraz wszelkie kroki ukryte przez `--view`.
- Dla Lean 4 zacznij od prostego diagramu lematów `lemmas.mmd` i dołącz `proof.mmd` jako opcjonalne uszczegółowienie. Wymień każdą nieudowodnioną ścieżkę i końcowy werdykt z `report.md` oraz odnotuj wszelkie lematy pomocnicze ukryte przez `--view`.

Gdy model TLA+ opisuje kod, odtwórz każdą ścieżkę błędu na rzeczywistym kodzie jako test lub odtworzenie błędu na żywo, po jednym kroku na działanie. Jeśli błąd nie wystąpi, traktuj model jako błędny, dopóki nie udowodnisz, że jest inaczej.

@@pl-2
Zainstaluj raz pakiet npm `pele@1.9.0` poza repozytorium. Używaj Pele do renderowania każdego pliku `.mmd`, który pokazujesz, i zapisuj każdy SVG obok jego pliku `.mmd` z tą samą nazwą bazową. Przekaż każdy SVG operatorowi. Zobacz [API Pele](https://pele.run/api). Przekaż `{ limit: 1_000_000, outputLimit: 8_000_000, maxEdges: 10_000 }` do `render`, ponieważ domyślne wartości Pele są zbyt małe dla diagramu z 500 stanami. Gdy Pele zgłosi `PeleError`, pokaż operatorowi tekst Mermaid i błąd.

### Kolory

Pele ignoruje `theme` i `themeVariables` z Mermaid. Ustaw zmienne CSS `--pele-*` na `.pele`, zgodnie z listą w [dokumentacji motywów Pele](https://pele.run/theming).

W diagramach TLA+ `stateDiagram-v2` każdy stan otrzymuje klasę koloru swojej grupy, na przykład `class sN teal`. Nieprawidłowe stany otrzymują `breaks` lub `mayBreak`, najkrótsze ścieżki błędów otrzymują `bugPath`, a stany powtarzane w nieskończoność przez kontrprzykład `PROPERTY` otrzymują `repeats`. Tylko `breaks` i `mayBreak` mają wiersze `classDef` w pliku `.mmd`.

W diagramach Lean 4 `flowchart TD` pliki `lemmas.mmd` i `proof.mmd` generują wiersze `classDef` i `class` dla `target`, `goalRoot`, `subRoot`, `termRoot`, `closed`, `sorry`, `error`, `open`, `axiom`, `native`, `restsOn`, `doubtPath`, `folded`, `stub` i `note`. Węzły diagramów przepływu są renderowane jako `rect`, `polygon` lub `circle`, więc poniższe reguły CSS pasują do wszystkich trzech.

Pele zapisuje kolory `classDef` jako wewnętrzne atrybuty `style`, które mają pierwszeństwo przed zwykłymi regułami CSS. Poniższe reguły oznaczeń używają `!important`, aby tryb ciemny nadpisywał te wewnętrzne kolory, i występują po kolorach grup, aby oznaczenia były widoczne ponad nimi. Umieść ten blok `<style>` jako pierwszy wewnątrz głównego elementu `<svg>`, aby SVG był prawidłowym XML i dostosowywał się do jasnego lub ciemnego motywu przeglądarki.

[[copy-code-1]]
