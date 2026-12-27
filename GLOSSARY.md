# Glosariusz PL–EN

Propozycja do akceptacji przez Piotra. Dotyczy tłumaczeń pstack 0.15.51.

Zasada ogólna: nazwy poleceń, plików, skilli i modeli zostają bez zmian i są zapisane jako kod, np. `/poteto-mode`, `architect`, `SKILL.md`. Terminy powszechnie używane przez polskich programistów zostają po angielsku. Pozostałe tłumaczymy na naturalny polski.

| English | Zalecane po polsku | Uzasadnienie / przykład |
|---|---|---|
| pstack | pstack | Nazwa wtyczki, bez odmiany albo z rzeczownikiem: „we wtyczce pstack”. |
| poteto-mode | poteto-mode | Nazwa trybu; polecenie zawsze `/poteto-mode`. |
| playbook | playbook | W liczbie mnogiej „playbooki”. To nazwa konkretnego rodzaju dokumentu w pstack. |
| skill | skill | W liczbie mnogiej „skille”. Nie tłumaczyć jako „umiejętność”, bo chodzi o plik instrukcji. |
| tool skill | skill narzędziowy | Skill wykonujący konkretne zadanie, np. `architect` lub `tdd`. |
| principle | zasada | Naturalne polskie słowo. Identyfikatory typu `principle-fix-root-causes` zostają bez zmian. |
| entry point | punkt wejścia | Na diagramie krócej: „Wejście”. |
| agent | agent | Tak samo w obu językach. |
| subagent | subagent | Krótsze i częstsze w pracy z agentami niż „podagent”. |
| harness | harness | Środowisko uruchamiające agenta, np. Cursor lub Claude Code. Przy pierwszym użyciu można dodać wyjaśnienie. |
| prompt | prompt | Polecenie lub instrukcja przekazana modelowi. |
| worktree | worktree | Nazwa mechanizmu Git. Przy pierwszym użyciu: „worktree (osobny katalog roboczy Git)”. |
| guardrail | zabezpieczenie | Naturalne polskie określenie ograniczenia chroniącego przed błędem. |
| guard | warunek zabezpieczający | Sprawdzenie w kodzie, które blokuje lub obsługuje określony stan. |
| verification | weryfikacja | Czasownik: „weryfikować” lub „sprawdzać”. |
| validation | walidacja | Odróżniać od weryfikacji: walidacja sprawdza poprawność danych. |
| blast radius | zasięg skutków | Obszar, na który może wpłynąć zmiana lub błąd. |
| root cause | przyczyna źródłowa | Utrwalone określenie techniczne. |
| runtime evidence | dowody z działania programu | Unikać dosłownego „dowody runtime”. |
| reproduce / repro | odtworzyć błąd / sposób odtworzenia | W zależności od zdania. |
| surface | interfejs | W kontekście uruchamiania: UI, IDE lub CLI. Gdy znaczenie jest szersze, użyć „miejsce działania”. |
| fan-out | praca równoległa / rozdzielenie pracy | Opisuje przekazanie części zadania kilku agentom. |
| workflow | proces pracy | Lub „sposób pracy”, zależnie od kontekstu. |
| pull request (PR) | pull request (PR) | Powszechny termin. |
| commit | commit | Czasownik: „zatwierdzić zmiany” lub „zrobić commit”. |
| diff | diff | Zestaw zmian w kodzie. |
| branch | gałąź | Naturalne polskie określenie. |
| review | przegląd | W kontekście kodu także „code review”. |
| eval | ewaluacja | Ocena działania agenta lub modelu. |
| benchmark | benchmark | Pomiar porównawczy. |
| context window | okno kontekstu | Naturalne polskie określenie. |
| refactoring | refaktoryzacja | Naturalne polskie określenie. |
| feature | funkcja | Jeśli może się mylić z funkcją w kodzie, użyć „nowa funkcjonalność”. |
| bug fix | naprawa błędu | Nazwa pliku `bug-fix.md` zostaje bez zmian. |
| shipping | dostarczanie zmian | Obejmuje scalanie i wdrażanie; doprecyzować, gdy kontekst na to pozwala. |
| test / failing test | test / test zakończony niepowodzeniem | Unikać niezręcznego „niezaliczony test”. |

## Zasady tłumaczenia

- Tłumaczyć bezpośrednio z angielskiego oryginału.
- Zachować siłę poleceń: „must”, „never”, „only” i „unless” zmieniają znaczenie reguły.
- Przy pierwszym użyciu mniej oczywistego terminu podać angielski odpowiednik w nawiasie.
- Nie zmieniać treści angielskiego oryginału umieszczonego w rozwijanym bloku.
