---
title: "no-prose"
description: "Skill narzędziowy no-prose z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# no-prose

<span class="doc-tag">Skill narzędziowy · <code>no-prose</code></span>

<GuideBox>

**Po co jest ten skill.** Ogranicza tekstowe instrukcje dla agentów, zamieniając reguły, które da się wymusić, w kod, typy, kontrole lintowania i testy.

**Kiedy go użyć.** Gdy pliki takie jak `AGENTS.md`, `CLAUDE.md` i reguły projektu urosły i chcesz ustalić, które instrukcje rzeczywiście poprawiają działanie agentów. Wywołaj go poleceniem `/no-prose`.

**Co daje w praktyce.** Pozostaje tylko tekst, którego wartość potwierdziła ślepa ewaluacja porównująca różne zestawy instrukcji. Raport pokazuje wyniki, rozmiary plików i dokumenty, których agenci nigdy nie otworzyli.

</GuideBox>

## Tłumaczenie

**Opis:** Przeprowadź audyt nieustrukturyzowanego tekstu przeznaczonego dla agentów, zastąp reguły możliwe do wymuszenia kodem, typami, regułami lintowania i testami, a pozostały tekst ogranicz metodą ślepej ablacji. Używaj dla `/no-prose`.

Przeprowadź audyt nieustrukturyzowanego tekstu przeznaczonego dla agentów w danym zakresie, zastąp reguły możliwe do wymuszenia wykonywalnym kodem, typami, regułami lintowania lub testami i zachowaj tylko ten tekst, który udowodni swoją wartość w ślepej ablacji (ablation), czyli porównaniu po usunięciu części treści.

Domyślnym zakresem jest katalog główny repozytorium albo katalogi i pliki wskazane przez wywołującego.

### 1. Zinwentaryzuj i sklasyfikuj {#1-inventory-and-classify}

Wymień każdy nieustrukturyzowany plik przeznaczony dla agentów w danym zakresie, w tym `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, `.cursor/skills/**` oraz dokumenty architektury lub specyfikacje. Przy audytach wielu plików zapisz rozmiar każdego pliku w bajtach i łączną liczbę bajtów przed edycją i po niej. Sklasyfikuj każde pojedyncze stwierdzenie, a nie tylko całe pliki, jako powtarzające kod lub typy, możliwe do mechanicznego wymuszenia albo nieredukowalną decyzję wymagającą oceny.

### 2. Najpierw wymuś reguły i usuń martwy tekst {#2-enforce-first-and-delete-dead-prose}

Zastosuj skill **principle-encode-lessons-in-structure** przed usuwaniem jakiegokolwiek tekstu w ramach ablacji.

1. Usuń stwierdzenia, które powtarzają kod, typy, skrypty pakietów lub reguły już wymuszane przez istniejący linter albo kontrolę kompilatora.
2. Zamień pozostałe w zakresie stwierdzenia możliwe do mechanicznego wymuszenia na typy, typowane API, reguły lintowania, których komunikaty błędów wskazują rozwiązanie zastępcze, lub testy. Zweryfikuj, że każda nowa kontrola kończy się niepowodzeniem przy rzeczywistym naruszeniu, a następnie całkowicie usuń zastąpiony tekst. Nigdy nie pozostawiaj obok kontroli zduplikowanego tekstu.
3. Nigdy nie usuwaj reguły operacyjnej, reguły działania programu ani reguły bezpieczeństwa na podstawie spekulacyjnego szkicu dotyczącego kodu, którego nie sprawdzono ani nie edytowano. Zachowaj zabezpieczenia operacyjne, zabezpieczenia przed ryzykiem i zabezpieczenia wynikające z polityk, dopóki rzeczywisty kod wymuszający ich przestrzeganie nie będzie istniał i nie przejdzie weryfikacji.
4. Ogranicz stale aktywne pliki główne, takie jak `AGENTS.md` i `CLAUDE.md`, do zwięzłych pozostałości, których kontrole nie są w stanie wychwycić. Decyzje wymagające oceny, specyficzne dla zadań, przechowuj w skillach wczytywanych na żądanie lub w regułach ograniczonych do ścieżek zamiast przenosić je do stale aktywnych plików głównych.

Jeśli po kroku 2 nie pozostanie żaden tekst albo jeśli przeglądasz jeden krótki plik, w którym pozostały tylko zwięzłe zabezpieczenia operacyjne lub wynikające z polityk, których nie da się zakodować, zatrzymaj się tutaj i odpowiedz zwięźle, bez dodawania sekcji o ablacji i bez zbędnego podawania liczby bajtów. Gdy wywołujący prosił tylko o audyt, a ograniczono pliki w wielu dokumentach, zakończ krótką wskazówką dotyczącą następnego kroku, czyli kroku 3, dla pozostałego tekstu, zamiast wypełniać odpowiedź niewykonanym planem.

### 3. Przeprowadź ślepą ewaluację ablacyjną pozostałego tekstu {#3-run-a-blinded-ablation-eval-on-surviving-prose}

Zawsze, gdy pozostaje tekst wymagający uzasadnienia, postępuj zgodnie z [playbookiem Eval](/playbooks/eval) skilla **poteto-mode** w zakresie zasad zaślepienia i oceniania.

1. Wybierz 1 lub 2 reprezentatywne, rzeczywiste zadania z repozytorium, każde z obiektywnymi kryteriami oceny i automatycznymi testami obciążeniowymi lub sondującymi.
2. Zarejestruj z góry regułę usuwania przed uruchomieniem jakiegokolwiek wariantu. Na przykład: odrzuć większy zestaw tekstu, chyba że jego mediana przewyższa mniejszy zestaw o co najmniej 2 punkty i nie występują regresje w testach sondujących.
3. Uruchom 3 nowe, odizolowane powtórzenia dla każdego warunku na czystych commitach, które różnią się tylko testowanym tekstem:
   - Warunek A obejmuje pełne bieżące instrukcje i skille.
   - Warunek B obejmuje tylko instrukcje dotyczące domeny.
   - Warunek C obejmuje tylko minimalne instrukcje główne, bez żadnych skilli i bez żadnych dodatkowych dokumentów.
4. Skontroluj surowy zapis każdego uruchomienia pod kątem rzeczywiście otwartych plików i wycieków informacji. Odróżniaj pliki, które agent faktycznie otworzył, od plików jedynie znajdujących się w prompcie systemowym, i oznacz każdy odczyt między warunkami dotyczący historii Git, siostrzanych gałęzi lub innych uruchomień.
5. Oceniaj tylko zaślepione diffy i zbudowane artefakty. Przed oceną usuń nazwy gałęzi, skróty SHA commitów i notatki agentów. Przyznawaj punkty za pomocą automatycznych testów sondujących oraz osobnego modelu oceniającego od innego dostawcy, równoważąc kolejność w porównaniach parami.

### 4. Zaraportuj, usuń zgodnie z regułą i zakoduj niepowodzenia {#4-report-prune-by-the-rule-and-encode-failures}

1. Przedstaw kartę wyników dla warunków A, B i C z medianami, rozrzutem między powtórzeniami, odsetkiem zaliczonych testów sondujących oraz rozmiarami w bajtach przed zmianą i po niej.
2. Wymień każdy dokument i skill, którego nigdy nie otwarto, każdy wyciek informacji lub błąd zaślepienia znaleziony w zapisach rozmów lub artefaktach oraz każdy przypadek, w którym dodatkowy tekst pomógł lub zaszkodził.
3. Usuń każdy dokument, regułę lub skill, który nie spełnia zarejestrowanej z góry reguły usuwania. Nigdy nie racjonalizuj zachowania tekstu, który nie osiągnął wymaganego progu.
4. Zamień każdy powtarzający się w kolejnych powtórzeniach rodzaj niepowodzenia na test, typ lub regułę lintowania zamiast dodawać nowy tekst.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/no-prose/SKILL.md</div>

<<< @/sources/skills/no-prose/SKILL.md {md}

</details>
