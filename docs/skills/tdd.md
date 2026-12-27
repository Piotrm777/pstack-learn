---
title: "tdd"
description: "Skill narzędziowy tdd z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# tdd

<span class="doc-tag">Skill narzędziowy · <code>tdd</code></span>

<GuideBox>

**Po co jest ten skill.** Naprawia błąd metodą programowania sterowanego testami (TDD): najpierw powstaje test zakończony niepowodzeniem, a dopiero potem poprawka.

**Kiedy go użyć.** Gdy wyraźnie prosisz o TDD lub test regresji albo gdy błąd można łatwo sprawdzić tanim testem lokalnym.

**Co daje w praktyce.** Wąski test regresji, który przed poprawką kończy się niepowodzeniem z właściwego powodu, a po niej przechodzi. Jeśli taki test byłby niepraktyczny, agent wybiera najbliższy użyteczny sposób weryfikacji.

</GuideBox>

## Tłumaczenie

**Opis:** Używaj tylko wtedy, gdy użytkownik wyraźnie prosi o TDD, test zakończony niepowodzeniem lub test regresji ALBO gdy błąd ma oczywisty, tani cel testu lokalnego. Pomiń, gdy sposób testowania jest niejasny, kosztowny, wymaga wielu integracji lub użytkownik o niego nie prosił.

Naprawiając błąd, dla którego istnieje jasny i tani sposób testowania, zapisz błędne zachowanie w postaci wykonywalnej przed zmianą kodu produkcyjnego. Celem jest wąsko ukierunkowany test regresji, który kończy się niepowodzeniem przed poprawką i przechodzi po niej.

Nie wymuszaj tworzenia testu, gdy byłby on niepraktyczny. Jeśli dostępny test wymagałby rozbudowanego przygotowania środowiska testowego, kruchych atrap, wolnej infrastruktury testów kompleksowych, stanu istniejącego tylko w środowisku produkcyjnym, niejasnych kroków odtworzenia błędu lub dużych, niepowiązanych zmian w danych testowych, zrezygnuj z dodawania nowego testu i użyj najbliższej użytecznej weryfikacji.

### Proces pracy {#workflow}

1. **Zrozum błąd.** Określ zamierzone zachowanie, obecne zachowanie, ścieżkę, której dotyczy problem, oraz najmniejszy obserwowalny sposób odtworzenia błędu.
2. **Wybierz najwęższą wykonywalną kontrolę.** Preferuj najbliższy test jednostkowy, komponentowy, integracyjny lub regresyjny, który jest już używany dla tej ścieżki kodu. Jeśli żaden praktyczny sposób testowania nie jest oczywisty, nie twórz go od zera tylko po to, by spełnić wymagania procesu pracy.
3. **Najpierw napisz test zakończony niepowodzeniem.** Dodaj najmniejszy, wąsko ukierunkowany test, który wykryłby ten błąd. Test powinien zapisywać zamierzone zachowanie, a nie odzwierciedlać obecną implementację.
4. **Uruchom nowy test przed naprawą.** Potwierdź, że kończy się niepowodzeniem z zamierzonego powodu. Jeśli przechodzi lub kończy się niepowodzeniem z niepowiązanego powodu, popraw test lub sposób odtworzenia błędu przed edycją implementacji.
5. **Napraw błąd.** Wprowadź najmniejszą zmianę w kodzie produkcyjnym, która zapewnia zamierzone zachowanie, zachowując sąsiednie kontrakty.
6. **Uruchom ponownie test regresji.** Potwierdź, że test teraz przechodzi.

### Jeśli test zakończony niepowodzeniem jest niepraktyczny {#if-a-failing-test-is-impractical}

Użyj zamiast niego najbliższej wykonywalnej kontroli regresji: ukierunkowanego skryptu, polecenia ręcznie odtwarzającego błąd, automatyzacji przeglądarki, porównania migawek, asercji na logach lub wąskiej kontroli integracyjnej.

Preferuj brak nowego testu zamiast złego testu. Zły test to taki, który głównie testuje atrapy, zapisuje szczegóły obecnej implementacji, zależy od czasu wykonania lub niepowiązanego stanu globalnego, wymaga kosztownej infrastruktury dla małej poprawki albo zostałby usunięty natychmiast po udowodnieniu poprawki.

### Zabezpieczenia {#guardrails}

- Nie zmieniaj testów tylko po to, by dopasować je do błędnej implementacji.
- Nie osłabiaj istniejących asercji, chyba że oczekiwane zachowanie rzeczywiście się zmieniło, a powód jest jasny.
- Utrzymuj test regresji skupiony na błędzie. Unikaj szerokich zmian w danych testowych lub rozszerzania pokrycia testami o niepowiązane obszary.
- Jeśli błąd występuje niestabilnie, w miarę możliwości spraw, by test był deterministyczny, i udokumentuj sygnał, który jest utrwalany.
- Jeśli błąd ujawnia szerszą klasę niepowodzeń, najpierw dostarcz wąską ścieżkę testu regresji, a dopiero potem rozważ dodatkowe pokrycie podobnych przypadków.

### Odpowiedź końcowa {#final-response}

Zaraportuj dowody, a nie tylko wynik:

- Wskaż test lub wykonywalną kontrolę, która przed poprawką zakończyła się niepowodzeniem, oraz niepowodzenie, które wywołała.
- Wskaż uruchomienie testu po poprawce zakończone powodzeniem oraz każdą przeprowadzoną walidację sąsiednich elementów.
- Jeśli nie udało się wykazać dowodu niepowodzenia przed poprawką, podaj dlaczego i opisz najbliższą kontrolę regresji użytą zamiast niego.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/tdd/SKILL.md</div>

<<< @/sources/skills/tdd/SKILL.md {md}

</details>
