---
title: "arena"
description: "Skill narzędziowy arena z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# arena

<span class="doc-tag">Skill narzędziowy · <code>arena</code></span>

<GuideBox>

**Po co jest ten skill.** Pozwala kilku agentom równolegle przygotować konkurencyjne wersje tego samego rozwiązania, a następnie połączyć najlepsze elementy w jeden spójny wynik.

**Kiedy go użyć.** Gdy pierwsza próba stworzenia nietrywialnego artefaktu mogłaby utrwalić niewłaściwą strukturę lub gdy projekt jest duży albo sporny. Wywołaj go poleceniem `/arena`.

**Co daje w praktyce.** Otrzymujesz zweryfikowane rozwiązanie oraz notatkę wyjaśniającą wybór wersji bazowej, ocenę niezależnego sędziego, przeniesione elementy i odrzucone pomysły.

</GuideBox>

## Tłumaczenie

**Opis:** Uruchom równolegle N kandydatów do tego samego zadania, wybierz wersję bazową i przenieś do niej najmocniejsze elementy pozostałych wersji. Używaj dla `/arena`, poleceń „wrzuć to na arenę”, „daj to na arenę” lub wtedy, gdy jedna próba stworzenia nietrywialnego artefaktu utrwaliłaby niewłaściwą strukturę.

Zanim cokolwiek uruchomisz, utwórz listę zadań z jedną pozycją dla każdej fazy (Określ ramy, Rozdziel pracę, Przeprowadź ocenę krzyżową, Wybierz, Przenieś elementy, Zweryfikuj).

### Faza A: Określ ramy {#phase-a-frame}

Każdy kandydat otrzymuje ten sam prompt, więc prompt jest umową określającą zadanie.

1. Określ artefakt, który ma stworzyć każdy kandydat.
2. Wyprowadź kryteria oceny: od 3 do 6 konkretnych, mierzalnych kryteriów określających, jak wygląda sukces w *tym* zadaniu. Służą one osobie wybierającej w fazie D. Kandydaci widzą tylko zadanie.
3. Wybierz wykonawców z wiersza `arena runners` w pliku `~/.cursor/rules/pstack-models.mdc`; domyślnie są to `claude-fable-5-2-high`, `claude-opus-5-5-high-fast` i `gemini-4-neon-xhigh`. Wpis `auto` lub `inherit-parent` oznacza model agenta nadrzędnego, więc pomiń `model` i uruchom `generalPurpose`. Jeśli narzędzie Task odrzuci identyfikator modelu, użyj najbliższego prawidłowego identyfikatora z tej samej rodziny albo zrezygnuj z tego miejsca, zachowaj co najmniej dwóch wykonawców i poinformuj o tym. Rodziny rozpoznaje się po prefiksie, a rozstrzyga najdłuższe dopasowanie: `claude-fable-*`, `claude-*` i `gemini-*`, po usunięciu początkowego `cursor-`. Rodziną każdego innego identyfikatora jest jego tekst przed pierwszym łącznikiem. Uruchom więcej wykonawców, gdy istnieje kilka kierunków projektowych, i powtórz ten sam model, gdy praca polega głównie na generowaniu, a nie wymaga subtelnej oceny. Dobierz poziom rozumowania każdego subagenta zgodnie z sekcją Subagents skilla **poteto-mode**.
4. Przydziel każdemu kandydatowi własne miejsce na wynik (w miarę możliwości worktree Git, czyli osobny katalog roboczy Git, a w przeciwnym razie `/tmp/arena-<slug>/candidate-<n>/`), zgodnie ze skillem zasady **separate-before-serializing-shared-state**.

### Faza B: Rozdziel pracę {#phase-b-fan-out}

Uruchom wszystkie N subagentów w jednej wiadomości z ustawieniem `run_in_background: true`. Każdemu przekaż zadanie, ścieżkę do wspólnych materiałów źródłowych, jego własną ścieżkę wyjściową oraz instrukcję, aby stworzył artefakt i krótkie uzasadnienie wymieniające rozważane alternatywy oraz to, co odrzucił.

Jeśli kandydat nie dostarczy żadnego wyniku, kontynuuj z N-1 kandydatami i odnotuj jego wycofanie się.

### Faza C: Przeprowadź ocenę krzyżową {#phase-c-cross-judge}

Gdy wszyscy kandydaci z fazy B zakończą pracę, uruchom jednego sędziego z dostępem tylko do odczytu, wybranego z wiersza `arena cross-judge pool` w pliku `~/.cursor/rules/pstack-models.mdc`; domyślnie są to `claude-opus-5-5-high-fast`, `gemini-4-neon-xhigh`. Sędzia nigdy nie pochodzi od dostawcy modelu agenta nadrzędnego, a na potrzeby tego sprawdzenia Fable liczy się jako Claude, więc użyj pierwszego wpisu od innego dostawcy. Wpis `auto` lub `inherit-parent` oznacza model agenta nadrzędnego. Jeśli nie znasz modelu agenta nadrzędnego, użyj pierwszego rzeczywistego identyfikatora modelu i poinformuj, że sprawdzenie dostawcy nie zostało wykonane. Jeśli narzędzie Task odrzuci identyfikator, użyj najbliższego prawidłowego identyfikatora z tej samej rodziny, następnie kolejnego takiego wpisu albo pomiń sędziego, i poinformuj o tym. Podczas gdy czytasz wyniki w fazie D, sędzia ocenia każdego kandydata, oznaczonego etykietą ścieżki, według każdego kryterium oceny i rekomenduje wersję bazową.

### Faza D: Wybierz wersję bazową {#phase-d-pick-a-base}

Przed wyborem przeczytaj wynik każdego kandydata od początku do końca. Oceń każdego według kolejnych kryteriów, a nie na podstawie ogólnego wrażenia, i porównaj swoją ocenę z oceną sędziego krzyżowego, jeśli w fazie C taki sędzia działał. Zgodność co do wersji bazowej potwierdza wybór. Niezgodność oznacza, że jedno z was jest stronnicze albo kryteria były niejednoznaczne. Przed podjęciem decyzji przeczytaj oba uzasadnienia.

Wybierz wersję bazową, którą przyszły opiekun kodu będzie mógł najłatwiej rozszerzać bez naruszania niezmienników. Gdy dwie wersje wydają się równie dobre, preferuj wyraźniejszą granicę lub mniejsze API, zgodnie z Laziness Protocol.

### Faza E: Przenieś elementy {#phase-e-graft}

Przejrzyj jeszcze raz każdego przegranego kandydata pod kątem elementów wartych przeniesienia do wersji bazowej. Zwykle jest to jedna lub dwie rzeczy z każdego kandydata, a nie większość jego wyniku. Włącz każdy przenoszony element ręcznie, zgodnie ze skillem zasady **redesign-from-first-principles**, aby wynik pozostał spójny w ramach jednego modelu myślowego. Nie wklejaj mechanicznie.

Jeśli kandydaci dochodzą do jednej postaci rozwiązania, jest to silna zgodność. Odnotuj to i dostarcz postać, co do której panuje konsensus. Przenoszenie elementów nie jest potrzebne. Jeśli ich rozwiązania bardzo się różnią, faza A była zbyt słabo sprecyzowana. Sformułuj zadanie od nowa i uruchom je ponownie zamiast uśredniać rozbieżne rozwiązania.

### Faza F: Zweryfikuj {#phase-f-verify}

Zweryfikuj zsyntetyzowany artefakt tak jak każdy inny wynik, zgodnie ze skillem zasady **prove-it-works**. Jeśli weryfikacja wykryje problem, który przeoczono na arenie, albo faza A była błędna (sformułuj zadanie od nowa i uruchom je ponownie), albo któryś kandydat go wychwycił, a ty pominąłeś przeniesienie tego elementu (wróć do fazy E). Nie zamiataj problemu pod dywan.

### Wyniki {#outputs}

Jeden zsyntetyzowany artefakt wraz z krótką notatką o syntezie, która wskazuje wersję bazową i uzasadnia jej wybór, podaje werdykt sędziego krzyżowego lub informację, że w fazie C pominięto sędziego, wymienia każdy przeniesiony element wraz z kandydatem, z którego pochodzi, wskazuje, co odrzucono i dlaczego, opisuje wszelkie przypadki zbieżności rozwiązań lub wycofania się kandydatów oraz podaje wynik weryfikacji.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/arena/SKILL.md</div>

<<< @/sources/skills/arena/SKILL.md {md}

</details>
