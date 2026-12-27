---
title: "no-comments"
description: "Skill narzędziowy no-comments z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# no-comments

<span class="doc-tag">Skill narzędziowy · <code>no-comments</code></span>

<GuideBox>

**Po co jest ten skill.** Porządkuje komentarze w kodzie z pomocą subagenta Comment Sicko i usuwa przyczyny, dla których niepotrzebne komentarze powstały.

**Kiedy go użyć.** Po zakończeniu zmiany lub podczas porządkowania kodu, gdy komentarze opisują obejścia problemów, powtarzają treść kodu albo ukrywają ograniczenia, które można wymusić automatycznie.

**Co daje w praktyce.** Agent ocenia raport subagenta, wprowadza przyjęte poprawki w obrębie zakresu i proponuje zapisanie ograniczeń w typach, testach lub kontrolach CI. Na końcu raportuje usunięcia, poprawki i otwarte sprawy.


**Dlaczego i jaki jest koszt.** Jak przełożyć komentarze-wymówki na twardą regułę ESLint i typy w CI pokazuje ścieżka [Zamień zasady w kontrole](/quality/deterministic-gates#sciezka-3-slop-i-komentarze).

</GuideBox>

## Tłumaczenie

**Opis:** Uruchom Comment Sicko, napraw przyjęte ustalenia i zaproponuj sposoby zakodowania deklarowanych ograniczeń.

Uruchom Comment Sicko. Podejmij działania na podstawie przyjętych ustaleń.

Uwzględniaj świeże spojrzenie Comment Sicko i przyznawaj mu pierwszeństwo.

### Zakres {#scope}

Użyj plików lub diffa wskazanych przez wywołującego. W przeciwnym razie użyj bieżącego diffa względem gałęzi bazowej, domyślnie `main`, z uwzględnieniem drzewa roboczego.

### Kroki {#steps}

1. Uruchom `Task` z ustawieniem `subagent_type: "comment-sicko"`. Przekaż zakres. Dobierz poziom rozumowania każdego subagenta do zadania zgodnie z sekcją Subagents skilla **poteto-mode**. Nie powtarzaj jego reguł.
2. Sprawdź jego raport i diff. Odrzuć edycje kodu aplikacji, wyjścia poza zakres, usunięcia elementów chronionych wyjątkiem, błędnie podane powody oznaczeń `MUST KILL` oraz zgłoszenia traktujące celowo zachowany kod jako winny. Zgłoszenia dotyczące zmiany struktury kodu, który nas zaskakuje, nadal wymagają działania. Nie przywracaj tych komentarzy. Zachowanie komentarza jest dopuszczalne tylko z dowodem, że dotyczy on czegoś, czego nie możemy zmienić. Skontroluj pominięte, ograniczone zakresem wyłączenia lintowania i TypeScript. Wyłączenia dotyczące poprawności lub bezpieczeństwa pozostają oznaczeniami `MUST KILL` wymagającymi działania. Przywracaj usunięte elementy tylko przy dokładnych wyjątkach i dowodzie ograniczonym do zakresu. Zanim przyjmiesz słabo uzasadnione usunięcia lub zachowania komentarzy oznaczonych `IMPORTANT` lub `do not remove`, prześledź ich symbol albo uruchom dla niego `/why`. Jeśli usunięcie jest niejednoznaczne, nie przywracaj. Jeśli zachowanie zostało obalone lub nadal jest niejednoznaczne, usuń komentarz. Wycofaj zmiany i ponownie uruchom jeden odrzucony raport, wskazując błąd. Drugi odrzuć, zgłoś go jako otwarty i zakończ `/no-comments` niepowodzeniem.
3. Napraw trywialne przyjęte zgłoszenia bezpośrednio, usuwając martwą ścieżkę, usuwając parametr lub używając rzeczywistego API. Jeśli jakakolwiek poprawka wymaga zaprojektowania struktury, uruchom raz `/architect` dla przyjętego zbioru i otaczającego kodu. Zatrzymaj się na szkicu. Architect projektuje strukturę. Krok 4 ją implementuje.
4. Zaimplementuj najmniejszą poprawkę usuwającą przyczynę źródłową w obrębie zakresu. Usuń każde wskazane obejście problemu. Jeśli przyczyna źródłowa leży poza zakresem, dostarcz najmniejszą poprawkę mieszczącą się w zakresie i zgłoś resztę jako otwartą. Skille **principle-fix-root-causes** i **principle-redesign-from-first-principles** wyznaczają tylko kierunek działania. Żaden z nich nie upoważnia do poszerzania granic ani do naprawiania przypadków poza nimi. Nigdy nie dodawaj doraźnych warunków zabezpieczających przed objawami.
5. Komentarze opisujące ograniczenia mówią `do not remove`, `do not change wording` lub `talk to X before changing`. Pozostaw zachowane komentarze dotyczące rzeczy, których nie możemy zmienić. Zaproponuj najtańsze rozwiązanie mieszczące się w zakresie: typ, kontrolę podczas działania programu, test lub regułę lintowania w CI. Poczekaj na zatwierdzenie w trybie interaktywnym. Praca bez nadzoru i ewaluacja wymagają wcześniejszego zatwierdzenia przez wywołującego. Jeśli uzyskano zatwierdzenie, zakoduj ograniczenie, a następnie usuń komentarz. W przeciwnym razie usuń komentarz, zgłoś ograniczenie jako otwarte i naszkicuj pracę wykraczającą poza zakres.
6. Zaraportuj liczbę usunięć, przywrócone komentarze, ponowne uruchomienia, szkic z architect, poprawki, propozycje zakodowania ograniczeń, zakodowane ograniczenia, ograniczenia niewymuszane automatycznie i inne otwarte prace.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/no-comments/SKILL.md</div>

<<< @/sources/skills/no-comments/SKILL.md {md}

</details>
