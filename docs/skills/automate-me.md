---
title: "automate-me"
description: "Skill narzędziowy automate-me z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# automate-me

<span class="doc-tag">Skill narzędziowy · <code>automate-me</code></span>

<GuideBox>

**Po co jest ten skill.** Zamienia powtarzające się zwyczaje i preferencje użytkownika w osobisty skill trybu pracy, na przykład `jay-mode`.

**Kiedy go użyć.** Gdy chcesz, aby agenci pracowali zgodnie z twoim stylem, albo gdy chcesz zaktualizować istniejący osobisty tryb na podstawie nowszych rozmów.

**Co daje w praktyce.** Agent analizuje historię wyłącznie bieżącego obszaru roboczego, zadaje kilka pytań i przedstawia projekt do poprawek. Gotowy skill trafia do pull requesta.

</GuideBox>

## Tłumaczenie

**Opis:** Używaj dla poleceń „zautomatyzuj mój sposób pracy”, „utwórz/zaktualizuj/odśwież mój skill -mode”, „zamień/zapisz moje preferencje lub styl pracy w skillu” albo gdy użytkownik chce, by agenci postępowali zgodnie z jego sposobem pracy. Tworzy projekt osobistego skilla `-mode` lub go poprawia za pomocą `create-skill` i `unslop`, opcjonalnie pobierając nowe dowody z ostatnich zapisów rozmów.

Prowadzony krok po kroku proces zamiany konwencji pracy użytkownika w skill, którego będą przestrzegać agenci. Wynikiem jest jeden skill `-mode` dostosowany do tego użytkownika (np. `jay-mode`, `priya-mode`).

Ten skill koordynuje trzy inne działania: analizę historii wykonywaną na miejscu (zobacz krok 1), wbudowany w Cursor skill `create-skill` (tworzenie skilla) oraz skill **unslop** (dyscyplina pisania). Ustala ich kolejność. Nie zastępuje ich.

### Przebieg {#flow}

#### 0. Sprawdź, czy skill już istnieje {#0-check-for-an-existing-skill}

Wyszukaj rekurencyjnie pliki `.cursor/skills/**/*-mode/SKILL.md` i `~/.cursor/skills/*-mode/SKILL.md` pasujące do identyfikatora użytkownika. Skille trybu mogą znajdować się w osobistym katalogu kategorii (`.cursor/skills/<handle>/`), a nie tylko na najwyższym poziomie. Jeśli taki skill istnieje, potwierdź zamiar użytkownika za pomocą `AskQuestion` (chyba że użytkownik już powiedział „zaktualizuj mój skill” lub coś podobnego):

- Zaktualizuj istniejący skill (domyślnie przy ponownych uruchomieniach)
- Zacznij od nowa (rzadko; zapytaj dlaczego, zanim to zrobisz)

Tryb aktualizacji zmienia dalszy przebieg:
- Krok 1 analizuje tylko historię od ostatniej edycji skilla (`git log -1 --format=%cI <path>`).
- Krok 2 pyta, co się zmieniło lub czego brakuje, a nie co zapisać od zera.
- Krok 4 edytuje istniejący plik w miejscu. Zachowaj sekcje, którym użytkownik nie zaprzeczył. Popraw te, dla których są nowe dowody. Dodawaj nowe sekcje tylko dla rzeczywiście nowych reguł.

#### 1. Przeanalizuj historię użytkownika {#1-mine-their-history}

Przed rozdzieleniem pracy zlokalizuj zapisy rozmów aktywnego obszaru roboczego. Prompt systemowy wskazuje katalog `agent-transcripts/` danego obszaru roboczego. Używaj tylko tej ścieżki. Nie wyszukuj plików wzorcem w `~/.cursor/projects/*/`. Przekracza to granice obszarów roboczych i powoduje odczyt prywatnych czatów z niepowiązanych projektów.

Przejrzyj ostatnie rozmowy z agentami w tym zakresie pod kątem powtarzających się wzorców. Uruchom kilka równoległych subagentów dla różnych fragmentów historii (np. ostatnie 2–4 tygodnie podzielone na 3 fragmenty, aby każdy zawierał wystarczająco dużo materiału). Dobierz poziom rozumowania każdego subagenta do zadania zgodnie z sekcją Subagents skilla **poteto-mode**. Każdy subagent analizujący fragment czyta zapisy rozmów ze ścieżki ograniczonej do obszaru roboczego, którą przekazał agent nadrzędny, szuka poniższych sygnałów i zwraca krótką, uporządkowaną listę zauważonych wzorców ze wskazaniem dowodów. Domyślne sygnały, których warto szukać:

- Preferencje dotyczące odpowiedzi (długość, ton, format, prośby o prostsze wyjaśnienie)
- Zwyczaje delegowania (subagenci, modele, wyspecjalizowane procesy pracy, praca równoległa)
- Podejście do weryfikacji (co oznacza „ukończone”, testy jednostkowe a odtwarzanie błędu w działającym programie, osoby przeprowadzające przeglądy)
- Dyscyplina kodu i tekstu (styl, przywoływane zasady, narzędzia do lintowania i formatowania)
- Konwencje procesu (worktree, commity, PR, narzędzia do przeglądu i scalania)
- Preferencje dotyczące samych skilli (poprawianie skilli w trakcie zadania, proponowanie nowych)

Zanim uznasz sygnał za istotny, porównaj go między fragmentami. Wzorce występujące w co najmniej 2 fragmentach są wysoce wiarygodne. Pojedyncze sygnały są słabe i zwykle się je odrzuca.

#### 2. Zapytaj użytkownika bezpośrednio {#2-ask-the-user-directly}

Analiza historii nie wykrywa intencji, które jeszcze się nie ujawniły. Użyj narzędzia `AskQuestion` (ustrukturyzowane pytania wielokrotnego wyboru) zamiast prosić użytkownika o pisanie odpowiedzi od zera.

Forma: jedno lub dwa pytania, każde z 4–6 opcjami, z ustawieniem `allow_multiple: true` dla pytań o kategorie. Zacznij ogólnie („Które obszary są najważniejsze?”), a następnie dopytaj o wybrane obszary, podając konkretne opcje. Po rundach pytań ustrukturyzowanych jedno otwarte pytanie na czacie pozwala uchwycić wszystko, co pominęły proponowane opcje.

Nie zasypuj użytkownika 20 pytaniami.

#### 3. Pogrupuj ustalenia {#3-cluster-findings}

Pogrupuj zebrane sygnały w sekcje. Typowe sekcje (użyj tylko tych, które mają zastosowanie):

- **Styl odpowiedzi**: długość, ton, format.
- **Autonomia**: jak dużo robić bez pytania, korzystanie z narzędzi MCP.
- **Najpierw zrozumienie**: po które skille sięgać przy określaniu zakresu zmiany lub jej rozpoznawaniu.
- **Subagenci**: ustawienia domyślne, praca równoległa, przypisanie modeli do zadań, wyspecjalizowane procesy pracy.
- **Dyscyplina tekstu i kodu**: zasady, narzędzia do lintowania, przewodniki stylu.
- **Przegląd i weryfikacja**: podejście do odtwarzania błędów, skille weryfikacyjne, narzędzia do testowania działającego programu.
- **Proces**: worktree Git, commity, PR, narzędzia do przeglądu i scalania.
- **Skille**: zwyczaje tworzenia skilli, najpierw naprawianie skilla, proponowanie nowych skilli.

Skill **poteto-mode** pokazuje formę. Przeczytaj go, aby poznać poziom szczegółowości. Nie kopiuj jego treści. Reguły użytkownika nie są takie same jak reguły poteto-mode.

#### 4. Przygotuj projekt skilla {#4-draft-the-skill}

Do napisania skilla użyj wbudowanego w Cursor skilla `create-skill`. Umiejscowienie:

- Ścieżka: zachowaj kategorię istniejącego skilla trybu. Dla nowego trybu użyj `.cursor/skills/<handle>/<handle>-mode/SKILL.md`, jeśli repozytorium ma ustaloną osobistą kategorię dla tego identyfikatora. W przeciwnym razie domyślnie użyj `.cursor/skills/<handle>-mode/SKILL.md` w projekcie (lub `~/.cursor/skills/<handle>-mode/`, jeśli użytkownik woli skill osobisty).
- Identyfikator: imię użytkownika lub wybrany przez niego identyfikator.
- Pole `description` we frontmatterze: skill ma uruchamiać się po podaniu imienia użytkownika + `/<handle>-mode` + polecenia „pracuj w jego stylu”, a nie po ogólnych słowach kluczowych, takich jak „napisz kod” lub „przejrzyj PR”.
- Formatowanie frontmattera: przestrzegaj reguł YAML skilla `create-skill`. Zachowaj `description` jako jedną wartość skalarną YAML. Ujmij ją w cudzysłów albo użyj `description: >-` z wciętymi wierszami kontynuacji, gdy wymaga tego interpunkcja lub podział wierszy.
- Domyślnie ustaw we frontmatterze `disable-model-invocation: true`. Zrezygnuj z tego ustawienia tylko wtedy, gdy użytkownik wyraźnie chce, aby jego tryb obowiązywał w każdej turze rozmowy.

#### 5. Poprawiaj tekst iteracyjnie {#5-iterate-on-prose}

Zastosuj skill **unslop** i wskazówki pisania z `create-skill` do każdego wiersza.

Pokaż projekt użytkownikowi i zbierz uwagi. Spodziewaj się wielu iteracji. Skracaj bezlitośnie. Skill trybu nie jest instrukcją obsługi.

#### 6. Dostarcz zmiany {#6-land-it}

Pracuj w worktree (osobnym katalogu roboczym Git) utworzonym z gałęzi main. Zrób commit i otwórz PR. Nie wypychaj zmian bezpośrednio do main.

### Zabezpieczenia {#guardrails}

- **Nie dopasowuj skilla nadmiernie do jednej rozmowy.** Preferencja wyrażona raz i zakwestionowana innym razem jest szumem. Wymagaj wielu wystąpień, zanim zapiszesz ją jako regułę.
- **Nie staraj się być błyskotliwy.** Powtarzanie treści innych skilli, wymyślanie metafor lub pisanie „poetyckiego” tekstu dla agenta to koszt bez korzyści. Pisz konkretne instrukcje działania.
- **Odwołuj się, nie wstawiaj treści.** Inne skille, na których polega użytkownik, powinny występować jako odwołania do ścieżek, a nie wklejone fragmenty. To samo dotyczy wszelkich dokumentów z zasadami, które użytkownik utrzymuje gdzie indziej.
- **Ogranicz sekcje do minimum.** Dodawaj sekcję tylko wtedy, gdy użytkownik ma w danym obszarze konkretną, inną niż domyślna regułę. „Komunikuj się jasno” nie jest sekcją. „Krótkie akapity. Tabele przy porównywaniu opcji. Punkty tylko wtedy, gdy elementy są rzeczywiście równorzędne.” już nią jest.
- **Nazywaj uczestników w sposób ogólny.** W poleceniach używaj określenia „użytkownik” lub „człowiek”, a nie imienia autora.
- **Nie wymuszaj symetrii.** Jeśli użytkownik nie ma reguł procesu wartych zapisania, całkowicie pomiń sekcję Proces.

### Ewaluacja {#evaluation}

Skill `-mode` jest wynikiem subiektywnym. Pętla benchmarkowa testowania i iterowania w stylu `create-skill` nie jest tu przydatna. Sprawdź z użytkownikiem ogólne wrażenie: czy tekst brzmi jak on? Czy czegoś zabrakło? Następnie dostarcz zmiany.

Uruchom pętlę optymalizacji opisu tylko wtedy, gdy w praktyce okaże się, że trafność uruchamiania skilla stanowi problem.

### Kiedy nie używać {#when-not-to-use}

- Użytkownik chce skilla do konkretnego zadania (a nie konwencji pracy): użyj samego `create-skill`, bez analizy historii.
- Użytkownik chce zapisać jeden wąski proces pracy (np. „jak piszę komunikaty commitów”). To zwykły skill, a nie skill trybu.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/automate-me/SKILL.md</div>

<<< @/sources/skills/automate-me/SKILL.md {md}

</details>
