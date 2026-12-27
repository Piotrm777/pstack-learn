---
title: "figure-it-out"
description: "Skill narzędziowy figure-it-out z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# figure-it-out

<span class="doc-tag">Skill narzędziowy · <code>figure-it-out</code></span>

<GuideBox>

**Po co jest ten skill.** Tworzy indywidualny playbook dla zadań, do których nie pasuje żaden gotowy playbook, i zapisuje przebieg decyzji tak, aby człowiek mógł go później sprawdzić.

**Kiedy go użyć.** Przy dużej migracji, ambitnej zmianie obejmującej wiele części lub pracy, którą człowiek przejrzy po dłuższej nieobecności. Wywołaj go poleceniem `/figure-it-out`.

**Co daje w praktyce.** Zadanie zostaje podzielone na małe eksperymenty. Każdy ma hipotezę i pomiar na rzeczywistym artefakcie, a całość kończy się weryfikacją na rzeczywistym produkcie i dziennikiem decyzji.

</GuideBox>

## Tłumaczenie

**Opis:** Zaprojektuj playbook umożliwiający audyt, gdy żaden węższy playbook nie pasuje: duża migracja, ambitna zmiana składająca się z wielu części lub praca, którą człowiek przejrzy po odejściu od zadania. Dostosowuje rygor do zadania, prowadzi pętlę sprawdzania hipotez i zapisuje decyzje. Używaj dla `/figure-it-out` lub polecenia „wymyśl, jak to zrobić”.

Gdy zadanie nie pasuje do żadnego playbooka, zaprojektuj playbook. Zanim powstanie jakikolwiek kod, rezultatem ma być sam proces pracy: sekwencja faz, która dostosowuje rygor do zadania, stosuje metodę naukową i pozostawia ślad decyzji, który człowiek może skontrolować po odejściu od zadania.

### Początek {#start}

Utwórz listę zadań, której pierwszą pozycją jest przeczytanie sekcji Principles skilla **poteto-mode**. Następnie dodaj poniższe fazy jako zadania.

### Faza A: Określ ramy {#phase-a-frame}

Najpierw oprzyj się na faktach, potem podejmij zobowiązanie. Nie rozpoczynaj pracy, dopóki nie potrafisz określić:

- Definicji ukończenia jako warunku, który da się sfalsyfikować (skill zasady **prove-it-works**).
- Zakresu wyrażonego liczbowo: przybliżonych jednostek i nakładu pracy oraz przeszkód wykrytych podczas rozpoznania faktów.
- Poziomu rygoru, z nastawieniem na wyższy. Decyzje nieodwracalne i duży zasięg skutków wymagają większego rygoru. Odwracalne kroki o małym znaczeniu wymagają mniejszego. Rygor oznacza punkty kontrolne i artefakty, a nie „staraj się bardziej”.

Przed zobowiązaniem się do długiej pracy przedstaw ramy zadania i kompromisy. Praca odwracalna jest kontynuowana (skill zasady **never-block-on-the-human**), ale wielogodzinna praca zasługuje na jeden punkt kontrolny.

### Faza B: Zaprojektuj proces pracy {#phase-b-design-the-workflow}

Podziel pracę na niepodzielne jednostki, które można dostarczyć niezależnie. Ustal kolejność, zaczynając od najbardziej ryzykownej niewiadomej. Szkielet rozwiązania i weryfikacja poprzedzają nowe funkcje (skill zasady **foundational-thinking**).

- Przed rozpoczęciem pracy zbuduj środowisko weryfikacyjne i zapisz stan bazowy sprzed zmiany, aby kontrola miała postać „stara wartość a nowa wartość”.
- W przypadku nieodwracalnych decyzji projektowych uruchom skill **architect** (uruchamia on **arena**). Pomiń go przy pracy mechanicznej, której postać jest już konkretna. Druga arena dla ustalonego projektu to nadmierne komplikowanie (skill zasady **laziness-protocol**).
- Zdecyduj, którą pracę rozdzielić. Równoległość stosuj tylko wzdłuż naturalnych granic podziału i przydziel każdemu wykonawcy własny worktree (osobny katalog roboczy Git) lub własną gałąź (skill zasady **separate-before-serializing-shared-state**). Nie rozdzielaj pracy nadmiernie. Dobierz poziom rozumowania każdego subagenta do zadania zgodnie z sekcją Subagents skilla **poteto-mode**.
- Zapisz zaprojektowaną listę faz. To tę listę przegląda człowiek.

Następnie zrealizuj projekt. Dodaj jego kroki do listy zadań jako konkretne pozycje między pozycjami fazy C i fazy D. Każdy krok wykonuj zgodnie z dyscypliną pętli z fazy C i prowadź przez nie dziennik z fazy D, dodając wiersz po ukończeniu każdego kroku, zamiast zapisywać cały ślad na końcu.

### Faza C: Prowadź pętlę {#phase-c-run-the-loop}

Każda jednostka jest eksperymentem. Sformułuj hipotezę, wprowadź najmniejszą zmianę, zmierz wynik względem warunku na rzeczywistym artefakcie, zachowaj zmianę, jeśli przyniosła postęp, i wycofaj ją, jeśli nie przyniosła. Stosuj skill zasady **sequence-verifiable-units**, weryfikując każdą jednostkę przed rozpoczęciem następnej zamiast gromadzić kontrole na końcu.

- Weryfikuj przez sprawdzenie artefaktu, nigdy na podstawie sprawozdania samego wykonawcy. Gdy coś przechodzi kontrolę zbyt łatwo, najpierw podejrzewaj metodę obserwacji, a dopiero potem system.
- Do delegowanej pracy przypisz sędziego. Jeśli wykonawca obchodzi punkt kontrolny, zresetuj i zaostrz warunki zadania. Jeśli sam punkt kontrolny jest błędny, napraw go w osobnej zmianie zamiast go omijać.
- Werdykt to VERIFIED, NOT VERIFIED lub INCONCLUSIVE. Wynik nierozstrzygający nie oznacza zaliczenia. Nie ukrywaj wyniku negatywnego.

### Faza D: Prowadź ślad audytowy {#phase-d-keep-the-audit-trail}

Zapisuj przebieg pracy za pomocą skilla **show-me-your-work**. Praca w ramach figure-it-out jest zwykle na tyle ambitna, że warto zatwierdzić ten ślad commitem, aby osoba przeprowadzająca przegląd mogła go przeczytać w PR. Ślad decyzji wraz z diffem pozwala człowiekowi wrócić do pracy i jej zaufać.

### Faza E: Zweryfikuj i przekaż wynik {#phase-e-verify-and-hand-back}

Sprawdź całość względem warunku z fazy A na rzeczywistym produkcie, a nie tylko w środowisku weryfikacyjnym. Zapisz każdą powtarzającą się poprawkę jako punkt kontrolny, regułę lintowania, kontrolę lub skrypt (skill zasady **encode-lessons-in-structure**).

**Odpowiedź:** zaprojektowany playbook, poziom rygoru i jego uzasadnienie, ścieżka do śladu decyzji, to, co zweryfikowano względem warunku ukończenia, oraz to, co nadal pozostaje otwarte.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/figure-it-out/SKILL.md</div>

<<< @/sources/skills/figure-it-out/SKILL.md {md}

</details>
