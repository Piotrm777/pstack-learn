---
title: "Rozdzielaj współdzielony stan przed szeregowaniem"
description: "Zasada Separate Before Serializing Shared State z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Rozdzielaj współdzielony stan przed szeregowaniem

<span class="doc-tag">Zasada · <code>principle-separate-before-serializing-shared-state</code></span>

<GuideBox>

**Po co jest ta zasada.** Usuwa konflikty między równoległymi zadaniami przez przydzielenie każdemu z nich osobnego miejsca zapisu. Blokady są rozwiązaniem stosowanym dopiero wtedy, gdy rozdzielenie nie jest możliwe.

**Kiedy jej użyć.** Gdy kilku agentów, procesów lub wątków może jednocześnie zmieniać ten sam plik, gałąź albo dane.

**Co daje w praktyce.** Trzy subagenty zapisują wyniki audytu w trzech osobnych plikach, a główny agent łączy je podczas tworzenia raportu. Żaden z nich nie nadpisuje pracy pozostałych.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj, gdy równolegle działające podmioty mogą zapisywać do tego samego pliku, gałęzi, klucza lub obiektu stanu. Najpierw wyeliminuj współdzielenie; szereguj dostęp za pomocą struktury systemu tylko wtedy, gdy jeden współdzielony zapisujący jest rzeczywistym niezmiennikiem.

### Separate Before Serializing Shared State — rozdzielaj współdzielony stan przed szeregowaniem {#separate-before-serializing-shared-state}

Gdy równolegle działające podmioty mogą zapisywać do tego samego pliku, gałęzi, klucza lub obiektu, najpierw zapytaj, czy potrzebują jednego współdzielonego obiektu, czy publikują niezależne fakty. Domyślnie przydziel każdemu podmiotowi własny plik, klucz, gałąź lub katalog stanu i łącz dane tylko tam, gdzie stan jest odczytywany. Dwóch wykonawców zapisujących własne pole do jednego pliku `state.json` nadal oznacza współdzieloną modyfikację.

Tylko wtedy, gdy jedno współdzielone miejsce zapisu jest rzeczywistym niezmiennikiem, szereguj dostęp za pomocą struktury systemu (plik blokady, jeden zapisujący, kolejne fazy, operacja porównania z zamianą). Instrukcje nie są mechanizmem kontroli współbieżności, a stwierdzenie „potrzebujemy blokady” jest sygnałem ostrzegawczym, który najpierw trzeba sprawdzić.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-separate-before-serializing-shared-state/SKILL.md</div>

<<< @/sources/skills/principle-separate-before-serializing-shared-state/SKILL.md {md}

</details>

Zobacz też: [Zgodność wizualna](/playbooks/visual-parity), [Myślenie o podstawach](/principles/foundational-thinking).
