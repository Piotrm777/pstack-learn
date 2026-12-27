---
title: "maintain-verification-skill"
description: "Skill narzędziowy maintain-verification-skill z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# maintain-verification-skill

<span class="doc-tag">Skill narzędziowy · <code>maintain-verification-skill</code></span>

<GuideBox>

**Po co jest ten skill.** Utrzymuje zgodność skilla weryfikacyjnego i mapy funkcji z aktualnym działaniem aplikacji.

**Kiedy go użyć.** Okresowo, po zmianach w aplikacji, lub gdy chcesz przeprowadzić audyt istniejącego skilla weryfikacyjnego. Wywołaj go poleceniem `/maintain-verification-skill`.

**Co daje w praktyce.** Jeden z trzech wyników: brak zmian, jeden PR z udowodnionymi poprawkami albo zgłoszenie blokady. Błędy samego produktu są zgłaszane osobno i nie są ukrywane przez zmianę dokumentacji.

</GuideBox>

## Tłumaczenie

**Opis:** Okresowy przegląd utrzymujący zgodność skilla weryfikacyjnego projektu i mapy funkcji z rzeczywistością: równoległe odczytywanie kodu źródłowego dla każdej funkcji, jedna sesja na żywo obsługująca każdą funkcję, najwyżej jeden PR z udowodnionymi poprawkami. Używaj dla `/maintain-verification-skill` lub „przeprowadź audyt skilla weryfikacyjnego”.

Mapa funkcji dezaktualizuje się w chwili zmiany aplikacji. Ten skill jest pętlą utrzymania skilla wygenerowanego przez `/create-verification-skill` (lub dowolnego lokalnego dla projektu skilla weryfikacyjnego z mapą funkcji). Jednostką rygoru jest funkcja, a nie każde zdanie: przeanalizuj każdy plik funkcji na podstawie kodu źródłowego i sprawdź każdą funkcję na żywo, nie sprawdzając osobno każdego punktu.

### Wyniki {#outcomes}

Wybierz jeden i powiedz, który:

- **clean** — każda funkcja została sprawdzona w kodzie źródłowym i na żywo; nie ma nic wartego dostarczenia. Bez gałęzi, bez PR.
- **changed** — jeden PR dostarcza udowodnione poprawki dokumentacji, środowiska sterującego lub mapy.
- **blocked** — nie udało się zakończyć sprawdzania całego zakresu lub nie udało się bezpiecznie dostarczyć udowodnionej poprawki. Powiedz dokładnie, co to zablokowało.

### Zakres edycji {#edit-scope}

Edytuj tylko własny katalog skilla weryfikacyjnego (jego SKILL.md, features/ oraz wszelkie należące do niego skrypty środowiska sterującego). Nigdy nie edytuj kodu produktu podczas uruchomienia: zachowanie opisane na mapie, którego aplikacja już nie wykonuje, jest albo rozbieżnością dokumentacji (popraw mapę), albo regresją produktu (zgłoś ją, nie maskuj jej w dokumentacji).

### Przebieg {#pass}

0. **Zlokalizuj cel.** Znajdź skill weryfikacyjny do utrzymania: lokalny dla projektu skill, którego treść zawiera sekcje uruchamiania i sterowania oraz mapę funkcji (zwykle `.cursor/skills/verify-*/`). Kilku kandydatów → zapytaj, który; brak → zatrzymaj się i wskaż `/create-verification-skill` zamiast wymyślać cel.

1. **Porządek w indeksie.** Przeczytaj README mapy funkcji i wyszukaj wzorcem pliki znajdujące się obok niego. Napraw brakujące, nadmiarowe, zduplikowane lub martwe wpisy. Działaj lekko; nie generuj inwentarza.

2. **Fala analizy kodu źródłowego.** Jeden subagent tylko do odczytu na każdy plik funkcji, uruchomione współbieżnie. Każdy wyjaśnia na podstawie kodu źródłowego „jak działa ta funkcja dostępna dla użytkownika?”, wskazuje prawdopodobne rozbieżności dokumentacji z odwołaniami do źródeł i zwraca jedną zwięzłą instrukcję weryfikacji na żywo. Agenci podrzędni nigdy nie sterują aplikacją i nigdy nie edytują plików. Postać wyniku: podsumowanie funkcji / punkty wejścia w kodzie źródłowym / prawdopodobne rozbieżności lub ich brak / jedna instrukcja.

3. **Uzgodnij wyniki.** Każdy plik funkcji ma zwrócone podsumowanie. Połącz nakładające się instrukcje tak, aby korzystały z możliwie najmniejszej praktycznej liczby stanów aplikacji. Wyrywkowo sprawdź wskazane rozbieżności; nie udowadniaj ponownie twierdzeń o braku problemów. Przejrzyj ostatnie zmiany w poszukiwaniu miejsc działania dostępnych dla użytkownika, których brakuje na mapie; zanim uznasz któreś za brakujące, wymagaj konkretnej ścieżki w kodzie źródłowym.

4. **Przebieg na żywo.** Wymagany nawet wtedy, gdy kod źródłowy wygląda na zgodny. Koordynator odpowiada za całe sterowanie; postępuj zgodnie z własnym modelem uruchamiania skilla weryfikacyjnego: jedna długo działająca instancja obsługiwana szeregowo dla serwerów i UI albo nowa, odizolowana sesja dla każdego sterowania w przypadku krótkotrwałych CLI (decyduje sekcja Launch tego skilla, a nie ta sekcja). Sprawdź każdą funkcję co najmniej raz i przez cały przebieg zachowaj trzy niezmienniki, niezależnie od niepowodzenia: (1) nigdy nie steruj instancją, której stanu nie sprawdzono od czasu, gdy ostatnio zrobiła coś zaskakującego: kontrola diagnostyczna przed pierwszym sterowaniem, kontrola diagnostyczna w każdej nowej sesji, gdy jednostką są sesje, ponowna kontrola diagnostyczna po każdym nieudanym sterowaniu, a gdy kontrola diagnostyczna nie widzi niepowodzenia (zawieszony stan UI przy prawidłowo działającym procesie), przywróć znany stan lub uruchom ponownie zamiast liczyć na powodzenie; (2) zebrane dotąd dowody przetrwają każde sprzątanie, co sprawdza się we wskazanym miejscu, a nie zakłada; (3) nic, co rozpoczęło sterowanie, nie trwa dłużej, niż to sterowanie jest użyteczne: pozostałości po nieudanej iteracji są sprzątane niezależnie od tego, czy sesja się zawiesiła, zakończyła czy jest współdzielona (w przypadku współdzielonej instancji sprzątaj pozostałości, a nie instancję). Niepowodzenie kontroli diagnostycznej spowodowane rozbieżnością skilla jest rozbieżnością: napraw je w ramach zakresu edycji i ponów próbę raz, uruchamiając ponownie to, co poprawka unieważniła, i nic więcej, zanim uznasz przebieg za `blocked`. Funkcja, do której nie można dotrzeć, otrzymuje stan `verified-unreachable` tylko z podaniem konkretnego warunku wstępnego (uwierzytelnianie, uprawnienia, system operacyjny, stan zewnętrzny) i próbowanej drogi; jeśli mapa pomija ten warunek wstępny, jest to rozbieżność. Każda poprawka środowiska sterującego wynikająca z klasyfikacji problemów jest ponownie sprawdzana na żywo przed dostarczeniem. Końcowe zamknięcie następuje po ostatnim sterowaniu w danym uruchomieniu, w tym po tych ponownych dowodach, tak aby nic nie trwało dłużej niż uruchomienie (dowody pozostają, zgodnie ze skillem).

5. **Sklasyfikuj problemy.** Błędny lub brakujący opis z punktu widzenia użytkownika → rozbieżność dokumentacji, napraw ją. Działające zachowanie, którym środowisko sterujące nie potrafi sterować → luka środowiska sterującego, napraw ją; poprawka środowiska sterującego podlega tej samej regule dotyczącej narzędzi pomocniczych co generowanie (skrypty są wykonywalne, sposób wywołania jest udokumentowany w treści skilla). Rzeczywiście nieprawidłowe zachowanie aplikacji → luka produktu; zapisz ją dla użytkownika i nie umieszczaj jej w tym PR.

6. **Dostarcz zmiany lub zakończ.** Dla wyniku changed: jeden PR z udowodnionymi poprawkami, po wcześniejszym ponownym przeczytaniu każdego zmienionego pliku. Dla wyniku clean lub blocked: bez PR, uczciwie zaraportuj wynik i zakres sprawdzenia.

Prowadź zwięzłe notatki z uruchomienia (sprawdzone funkcje, warunki wstępne uniemożliwiające dostęp, potwierdzone rozbieżności, wynik) w miejscu tymczasowym; nie zatwierdzaj ich commitem.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/maintain-verification-skill/SKILL.md</div>

<<< @/sources/skills/maintain-verification-skill/SKILL.md {md}

</details>
