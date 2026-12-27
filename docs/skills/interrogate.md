---
title: "interrogate"
description: "Skill narzędziowy interrogate z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# interrogate

<span class="doc-tag">Skill narzędziowy · <code>interrogate</code></span>

<GuideBox>

**Po co jest ten skill.** Poddaje zmianę lub projekt krytycznemu przeglądowi przez kilku agentów, którzy próbują wykazać, że coś nie działa.

**Kiedy go użyć.** Gdy chcesz znaleźć martwe punkty, przeprowadzić przegląd z udziałem wielu modeli lub sprawdzić sporny projekt przed dostarczeniem zmian.

**Co daje w praktyce.** Raport zawiera tylko problemy potwierdzone uruchomieniem kodu. Skill nie wprowadza poprawek, więc decyzja o dalszych działaniach pozostaje po stronie użytkownika lub agenta prowadzącego.


**Dlaczego i jaki jest koszt.** Pomiar Zacha Lloyda (+140% kosztu przy +7,5% jakości) i progi opłacalności przeglądu adwersarialnego opisuje [Ekonomia, kontr-dane i bezpieczeństwo](/quality/limits-and-safety).

</GuideBox>

## Tłumaczenie

**Opis:** Używaj dla poleceń „przesłuchaj”, „przegląd adwersaryjny”, „przegląd wieloma modelami”, „podważ to”, „przetestuj ten kod pod obciążeniem”, „znajdź martwe punkty” lub „rozłóż to na czynniki pierwsze”. Adwersarze próbują zepsuć zmianę lub projekt, a pozostają tylko ustalenia udowodnione uruchomieniem.

Adwersarze próbują zepsuć zmianę lub projekt. Ustalenie pozostaje tylko wtedy, gdy udowodni je uruchomienie. Zaraportuj ustalenia. Nie wprowadzaj poprawek.

### Określ ramy {#frame}

Zakresem jest to, co wskaże użytkownik. W przeciwnym razie jest to diff gałęzi od jej wspólnego przodka z gałęzią bazową (merge base) aż po bieżące drzewo robocze. Sformułuj intencję za pomocą skilla **in-your-own-words**, na podstawie wiadomości użytkownika, commitów i opisu PR. Zapytaj użytkownika, gdy intencja jest niejasna.

### Rozdziel pracę {#fan-out}

Wykonaj kroki 3 i 4 fazy A oraz fazę B skilla **arena**, z czterema zmianami. Odczytaj wiersz `interrogate reviewers` zamiast `arena runners`. Skopiuj niezatwierdzone commitem zmiany z zakresu do każdego worktree (osobnego katalogu roboczego Git). Uruchom każdego adwersarza jako `generalPurpose`. Zamiast zadania i uzasadnienia z areny przekaż każdemu adwersarzowi zakres, intencję i następującą instrukcję:

> Zepsuj tę zmianę. Udowodnij każde ustalenie uruchomieniem rzeczywistego kodu, na przykład testem zakończonym niepowodzeniem, skryptem odtwarzającym błąd lub wynikiem polecenia pokazującym nieprawidłowe zachowanie. W przypadku projektu lub planu uruchom prototyp albo zbadaj bieżące drzewo kodu. Sposoby odtwarzania błędów przechowuj we własnym worktree. Każde ustalenie zgłoś z tytułem, dokładnym poleceniem, wynikiem, który wypisało, oraz wynikiem wymaganym przez intencję. Pomiń wszystko, czego nie uruchomiono. Obejmuje to styl, nazewnictwo, strukturę oraz ryzyka, które nabiorą znaczenia dopiero po przyszłej zmianie. Brak ustaleń jest prawidłowym wynikiem.

### Zweryfikuj {#verify}

Zweryfikuj każde ustalenie zgodnie z fazą F areny, ponownie uruchamiając jego polecenie. Zachowaj ustalenie, gdy wynik pokazuje niepowodzenie, a to niepowodzenie narusza intencję. Odrzuć pozostałe. Połącz ustalenia, które mają wspólną przyczynę źródłową.

Pomiń fazy C, D i E areny. Adwersarze znajdują różne błędy, więc werdykt zachowuje każde zweryfikowane ustalenie, a nie listę jednego adwersarza.

### Wynik {#output}

- **Intencja**: jej ponowne sformułowanie.
- **Ustalenia**: dla każdego zweryfikowanego ustalenia podaj polecenie, jego wynik, sposób naruszenia intencji oraz adwersarzy, którzy je znaleźli. Gdy nie pozostanie żadne ustalenie, napisz „brak zweryfikowanych ustaleń”.
- **Odrzucone**: dla każdego adwersarza podaj liczbę odrzuconych ustaleń i powód odrzucenia.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/interrogate/SKILL.md</div>

<<< @/sources/skills/interrogate/SKILL.md {md}

</details>
