---
title: Naprawa błędu
description: Playbook Bug fix z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał.
---

# Naprawa błędu

<span class="doc-tag">Playbook · <code>bug-fix</code></span>

<GuideBox>

**Po co jest ten playbook.** Prowadzi agenta od zgłoszonego błędu do poprawki, której działanie da się wykazać. Każda zmiana w kodzie musi wynikać z dowodów zebranych podczas uruchamiania programu.

**Kiedy go użyć.** Gdy coś działa nieprawidłowo i chcesz, żeby agent znalazł przyczynę oraz ją usunął. W trybie `/poteto-mode` możesz na przykład napisać: „Po zapisaniu formularza znika wybrana data. Napraw to”.

**Co daje w praktyce.** Agent najpierw sam odtwarza błąd, potem zawęża możliwe przyczyny i deleguje implementację. Na końcu ponownie sprawdza ten sam przypadek i przedstawia wynik. Nie dodaje zabezpieczeń tylko dlatego, że „mogą się przydać”.


**Dlaczego i jaki jest koszt.** Zobacz przykład złego diffu, dowodu czerwony/zielony i granicy stosowania w ścieżce [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-1-quick-fix).

</GuideBox>

## Tłumaczenie

### Bug fix

**Ty odpowiadasz za to zadanie. Planuj, sprawdzaj, weryfikuj.** Deleguj analizę problemu i jego naprawę subagentom, ale zachowaj kontrolę nad całością. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.

Postępuj naukowo. Każda dostarczona linia kodu musi wynikać z dowodów zebranych podczas działania programu. Dodatkowe zabezpieczenie, które „może pomóc”, jest hipotezą, a nie poprawką. Nie dostarczaj go. Gdy dowody obalają hipotezę, wycofaj zmiany, które z niej wynikały. Dostarcz najmniejszą zmianę uzasadnioną dowodami i nic więcej.

1. Odtwórz błąd samodzielnie w odpowiednim interfejsie za pomocą skilla sterującego (zobacz sekcję Non-negotiables), nawet jeśli protokół debugowania lub instrumentacji każe poprosić użytkownika o odtworzenie błędu. Zwróć się do użytkownika tylko wtedy, gdy podasz konkretny powód, dla którego nie możesz dotrzeć do celu przez dostępny interfejs sterujący, i dopiero po wykorzystaniu wszystkich jego możliwości. Jeśli błędu nie da się odtworzyć bezpośrednio, odtwórz sztucznie czynnik wyzwalający, zawęź warunki albo dodaj instrumentację, aż błąd wystąpi.
2. Znajdź przyczynę metodą połowienia. Sformułuj hipotezy, a następnie wykluczaj je, aż pozostanie jedna. Jako punkt wyjścia prześledź działanie objętego problemem podsystemu i użyj skilla **why**, aby sprawdzić historię regresji. W każdym kroku wybierz taki podział, który eliminuje największą część pozostałych możliwości, zbierz dowody z działania programu i wyklucz kolejne hipotezy. Gdy stan programu jest niejasny, dodaj instrumentację lub logowanie i odczytuj dane podczas wykonywania kodu. Nie zgaduj. Długie lub trudne poszukiwania prowadź za pomocą polecenia `/loop` w Cursorze. Zanim przejdziesz do skilla `architect` w kroku 3 lub do równoległej analizy za pomocą `interrogate`, potwierdź dowodami z działania programu, że pozostała hipoteza opisuje rzeczywisty *mechanizm*.
3. Zaplanuj poprawkę. Jeśli poprawka wykracza poza granice jednej funkcji, najpierw użyj `architect`. Deleguj implementację subagentowi, używając skonfigurowanego modelu do naprawy błędów (domyślnie `claude-opus-5-5-xhigh-fast`), i określ mu dokładny zakres pracy.
4. Zweryfikuj poprawkę w tym samym interfejsie. Pierwotny test odtwarzający błąd powinien teraz zakończyć się powodzeniem. Wynik „nierozstrzygający” lub sprawdzenie w niewłaściwym interfejsie nie oznacza zaliczenia. Zgłoś taki wynik. Testy jednostkowe pokazują działanie poszczególnych gałęzi kodu, a nie brak błędu.
5. Ułóż commity tak, aby w historii Git commit, który odtwarza błąd i kończy się niepowodzeniem, znalazł się przed commitem z poprawką. Jeśli błąd można tanio odtworzyć lokalnym testem, zastosuj kolejność „najpierw niezaliczony test” opisaną w skillu **tdd**. Pomiń ten sposób, jeśli test byłby kosztowny, wymagałby wielu integracji lub byłby niejasny.

   To wzorcowe zastosowanie zasady **sequence-verifiable-units**: najpierw test zakończony niepowodzeniem, a po nim poprawka.
6. Uruchom playbook **Opening a PR**.

**Odpowiedź:** co było zepsute, jaka była przyczyna źródłowa, na czym polega poprawka i jak ją zweryfikowano. Wklej dosłownie wyniki odtworzenia błędu: najpierw niepowodzenie, potem powodzenie.

## Oryginał

<SourceDoc name="bug-fix" />

Powiązana zasada: [Usuwaj przyczyny problemów](/principles/fix-root-causes).
