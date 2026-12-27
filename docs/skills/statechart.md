---
title: "statechart"
description: "Skill narzędziowy statechart z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# statechart

<span class="doc-tag">Skill narzędziowy · <code>statechart</code></span>

<GuideBox>

**Po co jest ten skill.** Sprawdza model TLA+ lub dowód w Lean 4 i przedstawia wynik jako diagram Mermaid opisany językiem użytkownika.

**Kiedy go użyć.** Gdy chcesz zobaczyć, jak system przechodzi między stanami, znaleźć najkrótszą drogę do błędu albo ocenić, na czym opiera się dowód formalny. Wywołaj go poleceniem `/statechart`.

**Co daje w praktyce.** Diagramy i raport wskazujący naruszone reguły lub nieudowodnione fragmenty dowodu. Każdą ścieżkę błędu modelu opisującego kod agent odtwarza następnie na rzeczywistym kodzie.


**Dlaczego i jaki jest koszt.** Realne granice dowodów TLA+ i Lean 4 (zgodność ze specyfikacją vs brak błędów w produkcie) omawia [Ekonomia, kontr-dane i bezpieczeństwo](/quality/limits-and-safety).

</GuideBox>

## Tłumaczenie

**Opis:** Sprawdź model TLA+ za pomocą TLC lub dowód w Lean 4 i narysuj go jako diagram Mermaid. Dla TLA+ raportuj najkrótsze ścieżki błędów, a dla Lean 4 przedstawiaj prostym językiem grafy lematów, drzewa dowodów, luki, kroki zakończone niepowodzeniem, kod natywny i niestandardowe aksjomaty. Używaj dla `/statechart`.

Narysuj, jak system TLA+ przechodzi między stanami lub jak działa dowód w Lean 4, używając słów operatora.

### Uruchamianie {#run}

`scripts/statechart` uruchamia `scripts/statechart.ts` za pomocą Node od 22.18 do 22.x, Node 23.6 lub nowszego, Bun 1.1.5 lub nowszego albo Deno 2.0 lub nowszego. W natywnym systemie Windows uruchom `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts` za pomocą Node od 22.18 do 22.x lub Node 23.6 albo nowszego. Pierwszy argument pozycyjny wybiera tryb TLA+ lub Lean 4. W obu trybach katalog `--out DIR` musi być nowy lub pusty.

#### Modele TLA+ {#tla-models}

Pracuj w folderze tymczasowym poza repozytorium, napisz specyfikację TLA+ i jej konfigurację, a następnie uruchom:

```sh
<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

Pierwsze uruchomienie TLA+ instaluje TLC i Javę za pomocą mise i wymaga dostępu do sieci. `--tactics` dotyczy tylko plików `.lean` i kończy działanie kodem 2 dla danych wejściowych `.tla`.

#### Dowody w Lean 4 {#lean-4-proofs}

Uruchom dla pliku `.lean` przypiętego do Lean `v4.34.1` albo samodzielnego pliku `.lean` bez `lean-toolchain`:

```sh
<skill dir>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]
```

- `THEOREM` przyjmuje pełną nazwę deklaracji lub unikalny sufiks z kropkami w `FILE.lean`. Deklaracje niebezpieczne i definicje niebędące twierdzeniami kończą działanie kodem 2.
- Wskaż w `--out` folder tymczasowy poza repozytorium, aby diagramy nie trafiały do pobranego kodu. Bez `--out` wynik trafia do `<short-theorem>-proof` obok `FILE.lean`.
- `--view FILE` stosuje moduł widoku z prostym językiem do `lemmas.mmd` i `proof.mmd`.
- `--tactics` pokazuje surowe wiersze taktyk Lean wewnątrz prostokątów `proof.mmd`.
- `--config` dotyczy tylko specyfikacji TLA+ i kończy działanie kodem 2 dla danych wejściowych `.lean`.
- Wyszukiwanie łańcucha narzędzi sprawdza `LEAN_SYSROOT`, następnie `lean` i `lake` w `PATH` z katalogu głównego pakietu, a potem przypiętą instalację `mise` `http:lean` dla `v4.34.1`. Każdy znaleziony plik wykonywalny musi zgłaszać `v4.34.1`. Każde inne przypięcie lub inna wersja kończy działanie kodem 2.
- Uruchomienia na pakiecie Lake wywołują `lake setup-file` w miejscu. `lake setup-file` zapisuje dane w ignorowanym przez Git folderze `.lake/` i może utworzyć `lake-manifest.json`, gdy pakiet go nie ma. Najpierw skopiuj pakiet Lake do folderu tymczasowego, aby `.lake/` nie trafił do pobranego kodu.

### Proces pracy z TLA+ {#tla-workflow}

#### Napisz specyfikację {#write-the-spec}

- Zapisz każdą regułę, na którą zgadza się operator, jako `INVARIANT`. Reguła może sprawdzać ekran, wynik, zapisaną wartość lub wiadomość. Dodaj każdą zmienną potrzebną regule i nigdy nie osłabiaj reguły, aby była spełniona.
- Zapisz `Next` jako alternatywę działań, na przykład `YouPressPlay \/ YouPressStop`. W przeciwnym razie TLC nazwie każdy krok `Next`.
- Stan bez przejścia wychodzącego narusza `NoDeadlock`, nawet gdy jest prawidłowym stanem końcowym. Jeśli `INVARIANT` lub `PROPERTY` już używa `NoDeadlock`, nazwa reguły to `CHECK_DEADLOCK`. Dodaj do `Next` puste działanie stanu końcowego, na przykład `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`, i opisz je w `step()`.

#### Wybierz diagram TLA+ {#pick-the-tla-chart}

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

#### Przeczytaj raport TLA+ {#read-the-tla-report}

- Stan otrzymuje `breaks`, gdy każdy stojący za nim stan modelu narusza regułę, a `mayBreak`, gdy naruszają ją tylko niektóre. Legenda wymienia naruszone reguły dla każdego oznaczenia i łączy wiele reguł w jednym oznaczeniu, dlatego przy przekazywaniu wyniku podaj, który stan narusza którą regułę. Na diagramie z regionami stan otrzymuje oznaczenie, gdy każda kombinacja stanów regionów, która go zawiera, może naruszyć regułę. Gdy kombinacja może naruszyć regułę, a żaden z jej stanów nie ma oznaczenia, każdy stan w tej kombinacji otrzymuje oznaczenie.
- TLC przeszukuje także stany po naruszeniu reguł, więc diagram obejmuje stany po wystąpieniu błędu, a nieograniczony model może działać w nieskończoność. Utrzymuj małe wartości stałych lub dodaj `CONSTRAINT`.
- Przy `VIEW` lub `SYMMETRY` TLC łączy równoważne stany w jednego reprezentanta. Strzałka może wskazywać tego reprezentanta zamiast stanu osiągniętego przez krok, a `report.md` odnotowuje takie przypadki.
- TLC sprawdza reguły w stanach wykraczających poza `CONSTRAINT` lub `ACTION_CONSTRAINT`, ale ich nie przeszukuje ani nie sprawdza w nich zakleszczeń. Diagram rysuje stan poza ograniczeniem tylko wtedy, gdy kończy się w nim najkrótsza ścieżka błędu, a `report.md` podaje tę ścieżkę. TLC sprawdza również reguły po krokach wykluczonych przez `ACTION_CONSTRAINT`, nawet gdy inna ścieżka dociera do następnego stanu. Diagram rysuje wykluczony krok tylko wtedy, gdy kończy się nim najkrótsza ścieżka błędu.
- Polecenie uruchamia TLC z jednym procesem roboczym na konfiguracji w zapisanej postaci. Gdy reguła zostaje naruszona, usuwa tę regułę i ponownie uruchamia TLC, aż żadna reguła nie będzie naruszona. Ponowne uruchomienia po pierwszym naruszeniu zatrzymują się przy 100 000 różnych stanów. Jeśli ponowne uruchomienie osiągnie ten limit lub zatrzyma się z powodu błędu, `report.md` wymienia pominięte reguły w sekcji „Rules not checked”, a diagram pozostawia je bez oznaczeń. Te reguły mogą być spełnione lub naruszone. Usuń naruszone reguły z konfiguracji lub zmniejsz model, aby je sprawdzić. Ponieważ moduł ograniczający zmienia kolejność zmiennych TLC, ponowne uruchomienie `PROPERTY` może zwrócić inny kontrprzykład.
- `tlc.out` zawiera dane wyjściowe TLC dla konfiguracji w zapisanej postaci. Gdy diagram pomija ścieżkę błędu naruszonej reguły, `tlc-RULE.out` zawiera dane wyjściowe uruchomienia, które ją znalazło. Gdy Java działa z `-XX:+UseParallelGC`, a TLC powtarza swoje pierwsze ostrzeżenie, `tlc.out` zapisuje to ostrzeżenie raz, ponieważ TLC pomija duplikat w danych wyjściowych `-tool`.

### Proces pracy z Lean 4 {#lean-4-workflow}

Jedno uruchomienie raz opracowuje `FILE.lean` i zapisuje do czterech plików w `--out`:

- `lemmas.mmd` rysuje zależności twierdzenia jako `flowchart TD`, z limitem 60 węzłów. Każdy lemat zaczyna się od podsumowania swojego komentarza dokumentacyjnego, przyciętego na granicach słów lub zdań składowych, umieszczonego nad jego krótką nazwą, a legenda zawiera informację `Arrows mean uses`. Krawędzie ciągłe przechodzą tylko przez elementy pomocnicze kompilatora. Krawędzie kropkowane `via def` przechodzą przez definicje użytkownika, definicje nieprzezroczyste lub typy indukcyjne. Grube krawędzie wyznaczają najkrótsze nieudowodnione ścieżki.
- `proof.mmd` rysuje drzewo dowodu jako `flowchart TD`, gdy twierdzenie ma kroki taktyczne, z limitem 40 bloków. Prostokąty pomijają wstępy dotyczące typów i wiązań oraz usuwają powtarzające się prefiksy nadrzędne, takie jak `mp.`, z zagnieżdżonych podziałów. Tłumaczą standardowe znaczniki przypadków Lean `mp`, `mpr`, `inl`, `inr`, `zero`, `succ`, `nil`, `cons`, `true` i `false` na prosty angielski. Bez `--tactics` prostokąty pomijają surowe skrypty taktyk i pokazują twierdzenia, nowe założenia lokalne, wywołane lematy oraz wyniki: `Proven`, `Unproven gap (sorry)`, `Failing step`, `Open goal` lub `Depends on unproven gap`.
- `report.md` wymienia werdykt audytu, najkrótsze nieudowodnione ścieżki, pełną listę aksjomatów, nieskrócone hipotezy, cele i skrypty taktyk dla każdego bloku, sformułowania lematów oraz komunikaty diagnostyczne Lean ograniczone do docelowego twierdzenia.
- `facts.json` przechowuje JSON w formacie `format: 1` z `scripts/lean/Extract.lean`.

#### Napisz widok dla Lean 4 {#write-a-lean-4-view}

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

#### Kody zakończenia i granica zaufania {#exit-codes-and-trust-boundary}

- Kod zakończenia `0` oznacza zamknięty dowód, który używa co najwyżej `propext`, `Classical.choice` i `Quot.sound`.
- Kod zakończenia `1` oznacza ustalenie audytu: `sorry`, krok zakończony niepowodzeniem w docelowym twierdzeniu, otwarty cel, niesprawdzony kod natywny, taki jak `native_decide` lub `Lean.ofReduceBool`, albo niestandardowy aksjomat.
- Kod zakończenia `2` oznacza nieprawidłowe argumenty, błędny eksport `--view` lub naruszenie poprawności, nieobsługiwane przypięcie wersji Lean, plik z nagłówkiem `module`, brakujące lub niejednoznaczne twierdzenie albo naruszenie niezmiennika `checkAxioms` lub `checkTree`.
- Kod zakończenia `130` lub `143` oznacza, że `SIGINT` lub `SIGTERM` zatrzymał uruchomienie, zakończył grupę procesów roboczych i nic nie zapisał.

Ekstrakcja taktyk opracowuje kod pakietu, dlatego diagramy Lean wyjaśniają dowody i nie zastępują samodzielnego budowania ani kontroli weryfikującej aksjomaty.

### Pokaż diagram {#show-the-chart}

Pokaż `chart.mmd` dla TLA+ albo najpierw `lemmas.mmd`, a `proof.mmd` jako opcjonalne uszczegółowienie dla Lean 4, w postaci bloków kodu `mermaid`.

Dla TLA+ limit diagramu wynosi 500 stanów zliczonych przez TLC na konfiguracji w zapisanej postaci. Powyżej 500 stanów polecenie rysuje tylko ścieżki błędów i nie zapisuje `chart.mmd`, gdy żadna reguła nie jest naruszona. Nadal sprawdza każdą regułę, a `report.md` podaje liczbę stanów i każdą ścieżkę błędu. Zmniejsz model, aby narysować cały graf.

Renderuj diagramy za pomocą Pele zgodnie z `references/render.md`, gdy operator prosi o obraz lub diagram jest zbyt duży, aby czytać go jako tekst. Nie używaj innego renderera, chyba że operator o to poprosi.

### Przekaż wynik {#hand-off}

Przekaż operatorowi każdy diagram, jego tekst Mermaid oraz polecenie ponownie generujące pliki do nowego folderu `--out`.

- Dla TLA+ dodaj jeden wiersz dla każdego błędu z regułą, zdaniem operatora opisującym tę regułę i ponumerowaną ścieżką z `report.md`. Podaj, co model pomija, oraz wszelkie kroki ukryte przez `--view`.
- Dla Lean 4 zacznij od prostego diagramu lematów `lemmas.mmd` i dołącz `proof.mmd` jako opcjonalne uszczegółowienie. Wymień każdą nieudowodnioną ścieżkę i końcowy werdykt z `report.md` oraz odnotuj wszelkie lematy pomocnicze ukryte przez `--view`.

Gdy model TLA+ opisuje kod, odtwórz każdą ścieżkę błędu na rzeczywistym kodzie jako test lub odtworzenie błędu na żywo, po jednym kroku na działanie. Jeśli błąd nie wystąpi, traktuj model jako błędny, dopóki nie udowodnisz, że jest inaczej.

## Dodatkowy plik: `render.md` {#source-render}

Zainstaluj raz pakiet npm `pele@1.9.0` poza repozytorium. Używaj Pele do renderowania każdego pliku `.mmd`, który pokazujesz, i zapisuj każdy SVG obok jego pliku `.mmd` z tą samą nazwą bazową. Przekaż każdy SVG operatorowi. Zobacz [API Pele](https://pele.run/api). Przekaż `{ limit: 1_000_000, outputLimit: 8_000_000, maxEdges: 10_000 }` do `render`, ponieważ domyślne wartości Pele są zbyt małe dla diagramu z 500 stanami. Gdy Pele zgłosi `PeleError`, pokaż operatorowi tekst Mermaid i błąd.

### Kolory {#colors}

Pele ignoruje `theme` i `themeVariables` z Mermaid. Ustaw zmienne CSS `--pele-*` na `.pele`, zgodnie z listą w [dokumentacji motywów Pele](https://pele.run/theming).

W diagramach TLA+ `stateDiagram-v2` każdy stan otrzymuje klasę koloru swojej grupy, na przykład `class sN teal`. Nieprawidłowe stany otrzymują `breaks` lub `mayBreak`, najkrótsze ścieżki błędów otrzymują `bugPath`, a stany powtarzane w nieskończoność przez kontrprzykład `PROPERTY` otrzymują `repeats`. Tylko `breaks` i `mayBreak` mają wiersze `classDef` w pliku `.mmd`.

W diagramach Lean 4 `flowchart TD` pliki `lemmas.mmd` i `proof.mmd` generują wiersze `classDef` i `class` dla `target`, `goalRoot`, `subRoot`, `termRoot`, `closed`, `sorry`, `error`, `open`, `axiom`, `native`, `restsOn`, `doubtPath`, `folded`, `stub` i `note`. Węzły diagramów przepływu są renderowane jako `rect`, `polygon` lub `circle`, więc poniższe reguły CSS pasują do wszystkich trzech.

Pele zapisuje kolory `classDef` jako wewnętrzne atrybuty `style`, które mają pierwszeństwo przed zwykłymi regułami CSS. Poniższe reguły oznaczeń używają `!important`, aby tryb ciemny nadpisywał te wewnętrzne kolory, i występują po kolorach grup, aby oznaczenia były widoczne ponad nimi. Umieść ten blok `<style>` jako pierwszy wewnątrz głównego elementu `<svg>`, aby SVG był prawidłowym XML i dostosowywał się do jasnego lub ciemnego motywu przeglądarki.

```css
.pele {
  --pele-bg: #ffffff;
  --pele-fg: #1c1c1c;
  --pele-muted: #656565;
  --pele-line: #808080;
  --pele-surface: #fcfcfc;
  --pele-surface-alt: #f1f1f1;
  --pele-border: #c9c9c9;
}
.pele .blue rect { fill: #c3e0ff; }
.pele .orange rect { fill: #f0d3bf; }
.pele .purple rect { fill: #e3d5ff; }
.pele .yellow rect { fill: #f0dcbf; }
.pele .teal rect { fill: #bfe3df; }
.pele .tan rect { fill: #e5d9ce; }
.pele .pink rect { fill: #ffcbe6; }
.pele .breaks rect {
  fill: #ffecee !important;
  stroke: #e72e3b !important;
  stroke-width: 2.5px !important;
}
.pele .breaks text {
  fill: #cd2834 !important;
}
.pele .mayBreak rect {
  fill: #fff3e6 !important;
  stroke: #e8730c !important;
  stroke-width: 2.5px !important;
}
.pele .mayBreak text {
  fill: #b85a06 !important;
}
.pele .bugPath rect {
  stroke: #1680f3 !important;
  stroke-width: 2.5px !important;
}
.pele .repeats rect {
  stroke: #9b35d6 !important;
  stroke-width: 2.5px !important;
  stroke-dasharray: 6 3;
}
.pele .target rect, .pele .target polygon, .pele .target circle {
  fill: #e8f2ff !important;
  stroke: #1680f3 !important;
  stroke-width: 2.5px !important;
}
.pele .target text { fill: #0d4ea6 !important; }
.pele .goalRoot rect, .pele .goalRoot polygon, .pele .goalRoot circle {
  fill: #e8f2ff !important;
  stroke: #1680f3 !important;
  stroke-width: 2px !important;
}
.pele .goalRoot text { fill: #0d4ea6 !important; }
.pele .subRoot rect, .pele .subRoot polygon, .pele .subRoot circle {
  fill: #eef2ff !important;
  stroke: #6366f1 !important;
  stroke-width: 2px !important;
}
.pele .subRoot text { fill: #3730a3 !important; }
.pele .termRoot rect, .pele .termRoot polygon, .pele .termRoot circle {
  fill: #f0fdfa !important;
  stroke: #0d9488 !important;
  stroke-width: 2px !important;
}
.pele .termRoot text { fill: #115e59 !important; }
.pele .closed rect, .pele .closed polygon, .pele .closed circle {
  fill: #e9f7ef !important;
  stroke: #229954 !important;
  stroke-width: 1.5px !important;
}
.pele .closed text { fill: #145a32 !important; }
.pele .folded rect, .pele .folded polygon, .pele .folded circle {
  fill: #f3ecff !important;
  stroke: #8b5cf6 !important;
  stroke-width: 1.5px !important;
}
.pele .folded text { fill: #5b21b6 !important; }
.pele .stub rect, .pele .stub polygon, .pele .stub circle {
  fill: #f4f4f5 !important;
  stroke: #71717a !important;
  stroke-width: 1.5px !important;
  stroke-dasharray: 5 3;
}
.pele .stub text { fill: #52525b !important; }
.pele .note rect, .pele .note polygon, .pele .note circle {
  fill: #fafafa !important;
  stroke: #d4d4d8 !important;
  stroke-width: 1px !important;
}
.pele .note text { fill: #52525b !important; }
.pele .doubtPath rect, .pele .doubtPath polygon, .pele .doubtPath circle {
  stroke: #e72e3b !important;
  stroke-width: 2.5px !important;
}
.pele .open rect, .pele .open polygon, .pele .open circle,
.pele .axiom rect, .pele .axiom polygon, .pele .axiom circle,
.pele .restsOn rect, .pele .restsOn polygon, .pele .restsOn circle {
  fill: #fff3e6 !important;
  stroke: #e8730c !important;
  stroke-width: 2.5px !important;
}
.pele .open text, .pele .axiom text, .pele .restsOn text {
  fill: #b85a06 !important;
}
.pele .sorry rect, .pele .sorry polygon, .pele .sorry circle,
.pele .error rect, .pele .error polygon, .pele .error circle,
.pele .native rect, .pele .native polygon, .pele .native circle {
  fill: #ffecee !important;
  stroke: #e72e3b !important;
  stroke-width: 2.5px !important;
}
.pele .sorry text, .pele .error text, .pele .native text {
  fill: #cd2834 !important;
}
@media (prefers-color-scheme: dark) {
  .pele {
    --pele-bg: #1f1f1f;
    --pele-fg: #f5f5f5;
    --pele-muted: #acacac;
    --pele-line: #939393;
    --pele-surface: #121212;
    --pele-surface-alt: #2c2c2c;
    --pele-border: #4e4e4e;
  }
  .pele .blue rect { fill: #1b3857; }
  .pele .orange rect { fill: #573117; }
  .pele .purple rect { fill: #3c2e57; }
  .pele .yellow rect { fill: #573d17; }
  .pele .teal rect { fill: #174641; }
  .pele .tan rect { fill: #3d3127; }
  .pele .pink rect { fill: #57233e; }
  .pele .breaks rect {
    fill: #2e2021 !important;
    stroke: #cf2b35 !important;
  }
  .pele .breaks text {
    fill: #ff6463 !important;
  }
  .pele .mayBreak rect {
    fill: #2e2619 !important;
    stroke: #d0700f !important;
  }
  .pele .mayBreak text {
    fill: #ffa257 !important;
  }
  .pele .bugPath rect {
    stroke: #116dd2 !important;
  }
  .pele .repeats rect {
    stroke: #9a3fcf !important;
  }
  .pele .target rect, .pele .target polygon, .pele .target circle {
    fill: #172d47 !important;
    stroke: #4c9aff !important;
  }
  .pele .target text { fill: #9cc9ff !important; }
  .pele .goalRoot rect, .pele .goalRoot polygon, .pele .goalRoot circle {
    fill: #172d47 !important;
    stroke: #4c9aff !important;
  }
  .pele .goalRoot text { fill: #9cc9ff !important; }
  .pele .subRoot rect, .pele .subRoot polygon, .pele .subRoot circle {
    fill: #1e1b4b !important;
    stroke: #818cf8 !important;
  }
  .pele .subRoot text { fill: #c7d2fe !important; }
  .pele .termRoot rect, .pele .termRoot polygon, .pele .termRoot circle {
    fill: #134e4a !important;
    stroke: #2dd4bf !important;
  }
  .pele .termRoot text { fill: #99f6e4 !important; }
  .pele .closed rect, .pele .closed polygon, .pele .closed circle {
    fill: #153323 !important;
    stroke: #34d399 !important;
  }
  .pele .closed text { fill: #86efac !important; }
  .pele .folded rect, .pele .folded polygon, .pele .folded circle {
    fill: #2c1f4a !important;
    stroke: #a78bfa !important;
  }
  .pele .folded text { fill: #ddd6fe !important; }
  .pele .stub rect, .pele .stub polygon, .pele .stub circle {
    fill: #27272a !important;
    stroke: #a1a1aa !important;
  }
  .pele .stub text { fill: #d4d4d8 !important; }
  .pele .note rect, .pele .note polygon, .pele .note circle {
    fill: #262626 !important;
    stroke: #52525b !important;
  }
  .pele .note text { fill: #d4d4d8 !important; }
  .pele .doubtPath rect, .pele .doubtPath polygon, .pele .doubtPath circle {
    stroke: #cf2b35 !important;
  }
  .pele .open rect, .pele .open polygon, .pele .open circle,
  .pele .axiom rect, .pele .axiom polygon, .pele .axiom circle,
  .pele .restsOn rect, .pele .restsOn polygon, .pele .restsOn circle {
    fill: #2e2619 !important;
    stroke: #d0700f !important;
  }
  .pele .open text, .pele .axiom text, .pele .restsOn text {
    fill: #ffa257 !important;
  }
  .pele .sorry rect, .pele .sorry polygon, .pele .sorry circle,
  .pele .error rect, .pele .error polygon, .pele .error circle,
  .pele .native rect, .pele .native polygon, .pele .native circle {
    fill: #2e2021 !important;
    stroke: #cf2b35 !important;
  }
  .pele .sorry text, .pele .error text, .pele .native text {
    fill: #ff6463 !important;
  }
}
```

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/statechart/SKILL.md</div>

<<< @/sources/skills/statechart/SKILL.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/statechart/references/render.md</div>

<<< @/sources/skills/statechart/references/render.md {md}

</details>
