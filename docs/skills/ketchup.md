---
title: "ketchup"
description: "Skill narzędziowy ketchup z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# ketchup

<span class="doc-tag">Skill narzędziowy · <code>ketchup</code></span>

<GuideBox>

**Po co jest ten skill.** Wyjaśnia prostymi słowami i małymi ilustracjami, co zmieniło się w bieżącym czacie od ostatniej wiadomości użytkownika.

**Kiedy go użyć.** Gdy wracasz do czatu po dłuższej pracy agenta lub subagentów i chcesz wiedzieć, co się wydarzyło oraz jakie decyzje na ciebie czekają. Wywołaj go poleceniem `/ketchup`.

**Co daje w praktyce.** Pełną listę spraw wymagających twojej decyzji, z rekomendacją, dowodami i ryzykiem. Możesz podjąć decyzję na podstawie samej odpowiedzi. Agent w tej turze niczego nie zmienia.

</GuideBox>

## Tłumaczenie

**Opis:** Przedstaw użytkownikowi prostymi słowami i małymi ilustracjami, co zmieniło się na tym czacie od jego ostatniej wiadomości. Wymień każdą sprawę, która na niego czeka, wraz z informacjami potrzebnymi do podjęcia decyzji na podstawie samej odpowiedzi. Używaj dla `/ketchup`.

Przedstaw użytkownikowi, co zmieniło się na tym czacie od ostatniej wiadomości, którą napisał przed `/ketchup`, i pomóż mu zrozumieć każdą zmianę, a nie tylko jej obecny stan. Następnie przedstaw każdą decyzję, która na niego czeka, tak aby mógł ją podjąć na podstawie samej twojej odpowiedzi. Powiadomienia i wyniki subagentów nie są jego wiadomościami. Załóż, że użytkownik pamięta swoją ostatnią wiadomość i nic, co nastąpiło po niej.

Użyj stylu wypowiedzi z [`/bro`](/skills/bro), a nie jego zadania: proste słowa, krótkie zdania, bez żargonu, tak jak jedna osoba wprowadza drugą w aktualny stan. Mów, co zmieniło się dla użytkownika, a nie jak to zrobiono. Pisz „testy przechodzą”, a nie „CI jest zielone”. Pomijaj skróty, ścieżki plików, polecenia, numery kompilacji i liczby testów, chyba że użytkownik potrzebuje któregoś z nich, aby podjąć działanie. Nazywaj każdy PR, gałąź lub agenta nazwą, którą użytkownik zna, a nie wymyśloną przez siebie etykietą. Jeśli fakt wymaga kontekstu, aby miał sens, podaj kontekst albo pomiń ten fakt.

### Zbierz informacje o zmianach {#gather-what-changed}

W tej turze tylko odczytuj dane. Twórz ilustracje tylko na podstawie tego, co już masz: nie zmieniaj kodu, nie uruchamiaj aplikacji ani zadania i niczego nie publikuj. Zbierz informacje o własnej pracy od tamtej wiadomości, raporty subagentów i wiadomości od wszystkich innych osób na tym czacie. Sprawdź obecny stan każdego PR, uruchomienia CI lub agenta, z którym ten czat miał styczność. Sprawdź każdą liczbę, którą pokażesz, względem faktów, z których wynika, i poinformuj, gdy którąś poprawisz.

Sprawa do działania to decyzja lub krok, który może podjąć tylko użytkownik, na przykład wybór dotyczący produktu, zatwierdzenie, nieodwracalne działanie lub dostęp, którego nie masz. Uwzględnij każdą sprawę, która nadal czeka na użytkownika, nawet jeśli pojawiła się przed jego ostatnią wiadomością. Praca, którą nadal możesz wykonać samodzielnie, nie jest sprawą do działania. Nigdy nie wymyślaj decyzji, aby wypełnić odpowiedź. Krok, o który użytkownik nie prosił i którego praca nie wymaga, nie jest sprawą do działania, chyba że jest nieodwracalny i czeka na użytkownika: poświęć mu jeden wiersz i nie dodawaj ilustracji.

Jedna decyzja może obejmować wiele elementów, na przykład każdy PR z zestawu oczekującego na scalenie. Dla każdego elementu zbierz odnośnik, informację o tym, co zmienia dla użytkowników, dowody stojące za twoim wyborem, ryzyko i twój wybór. Jeśli do decyzji potrzebny jest fakt, którego nie znasz, napisz „nieznane”. Pomiń odnośnik, którego nie masz.

### Napisz odpowiedź {#write-the-reply}

Poświęcaj słowa na decyzje, a nie na opowieść. Opis tego, co się wydarzyło, powinien mieć mniej niż 100 słów, nie licząc ilustracji, a mniej, gdy wydarzyło się mniej. Pomiń pracę, która niczego nie zmieniła dla użytkownika. Każdemu elementowi poświęć około 30 słów. Odpowiedź rośnie wraz z liczbą elementów: dwa elementy wymagają łącznie znacznie mniej niż 150 słów, nie licząc ilustracji, a trzydzieści znacznie więcej. Nigdy nie usuwaj ani nie skracaj elementów, aby zmieścić się w limicie słów: nie zastępuj listy liczbą ani elementu odnośnikiem. Odnośnik może dostarczyć więcej szczegółów, ale sama odpowiedź musi wystarczyć do podjęcia decyzji.

Zacznij od jednego krótkiego zdania, które mówi, co czeka na użytkownika, albo że nic nie czeka. Szczegóły podaj w sprawach do działania. Jeśli nic się nie wydarzyło i nic nie czeka na użytkownika, napisz to i zakończ.

Następnie pokaż, co się wydarzyło, zaczynając od ilustracji. Osadź bezpośrednio zrzuty ekranu i filmy powstałe podczas pracy, a potem każdy diagram wyjaśniający zmianę. Następnie podsumuj każdą rzecz, o którą prosił użytkownik, w jednym krótkim punkcie: jaki był jej rezultat i czy jest ukończona, nadal trwa, zakończyła się niepowodzeniem czy nie została sprawdzona. Każdy wiersz napisz tak, jak powiedziałbyś go na głos: „Wyszukiwanie było wolne z powodu brakującego indeksu”, a nie „Przegląd wyszukiwania: zakończony” ani „Wolne wyszukiwanie: brakujący indeks”. Wymień każdy błąd znaleziony i naprawiony po drodze. Każdy wiersz musi pozostać prawdziwy, gdy czyta się go osobno. Nigdy nie oznaczaj jako ukończonego czegoś, co nadal czeka na użytkownika, i pomiń wszystko, co zawierają sprawy do działania. Pod podsumowaniem podaj najwyżej trzy krótkie wiersze, które zmieniają to, co użytkownik wie lub musi zrobić. Następnie w jednym wierszu wymień pozostałą pracę, którą możesz wykonać samodzielnie.

Następnie wymień sprawy do działania. Zadaj pytanie o decyzję należącą do użytkownika, taką jak scalenie, zatwierdzenie lub wybór, i podaj swoją propozycję. Jeśli najpierw wykonano by jakiś krok, uwzględnij go w swojej propozycji. To samo dotyczy wszystkiego, co musi nastąpić najpierw, i wszystkiego, czego nie da się cofnąć. Podaj numer lub odnośnik każdego PR, zgłoszenia lub agenta, którego dotyczy decyzja, także przy wyborze między opcjami.

Dopasuj formę do decyzji. Decyzja dotycząca jednego elementu to jeden punkt: decyzja, twoja propozycja, co zmienia dla użytkowników, dowody stojące za twoją propozycją i jej ryzyko, przy czym element wymień tylko raz. Gdy kilka elementów dotyczy jednej decyzji, napisz decyzję i swoją propozycję raz, a następnie każdemu elementowi poświęć osobny punkt, zaczynając od najbardziej ryzykownego: jego odnośnik i nazwa, co zmienia dla użytkowników, dowody stojące za twoją propozycją i jego ryzyko. Podawaj propozycję dla elementu tylko wtedy, gdy różni się od propozycji dla całej decyzji. Podaj ryzyko każdego elementu, nawet gdy jest niskie, na przykład „Niskie ryzyko: zmieniają się tylko kolory”. Mów o koszcie czekania tylko wtedy, gdy jest on czymś więcej niż opóźnieniem, na przykład dotyczy terminu lub utraty danych.

Przy wyborze między opcjami podaj każdą opcję rozważaną podczas pracy, wskazując dla każdej, co daje użytkownikowi i ile kosztuje, oraz obecny stan, jeśli taki istnieje. Te koszty stanowią ryzyko decyzji, więc nie dodawaj osobnego wiersza o ryzyku. Gdy powyższe zrzuty ekranu pokazują opcje, zapisz korzyść i koszt każdej opcji pod jej zrzutem ekranu.

### Ilustracje {#visuals}

Ilustracja to obraz: zrzut ekranu, film, diagram Mermaid, wykres lub diagram z `/visualize` albo wygenerowany obraz. Tabela Markdown nie jest ilustracją, nawet jeśli ma kolumny przed zmianą i po niej.

Gdy coś łatwiej zrozumieć jako obraz niż jako zdania, narysuj to: sposób działania projektu lub systemu, stos PR lub łańcuch zależności ze stanem każdego PR, stan przed poprawką i po niej albo opcje zestawione obok siebie. Nigdy nie rysuj listy stanów, listy spraw do działania ani prostokątów, których nic nie łączy. Nigdy nie podawaj faktu dwa razy, ani w tekście, ani w różnych ilustracjach.

Utrzymuj każdą ilustrację na tyle małą, by dało się ją odczytać jednym spojrzeniem: najwyżej sześć prostokątów, w każdym najwyżej osiem słów. Pisz etykiety prostymi słowami, których użyłby człowiek, a nie znacznikami w rodzaju „Testy: zaliczone”. Fakt, który wymaga zdania, powinien znaleźć się w tekście albo nigdzie.

Osadzaj zrzuty ekranu i filmy bezpośrednio, gdy zmiana jest widoczna, a nie tylko jako odnośniki. Jeśli widoczna zmiana ich nie ma, oznacz jej wiersz podsumowania „Brak jeszcze zrzutu ekranu” i napisz tam, co zmieniło się na ekranie. Rysuj diagramy i wykresy na podstawie posiadanych faktów: diagram Mermaid dla powiązań i wykres `/visualize` dla liczb. Nigdy nie wymyślaj liczby i nigdy nie rysuj ani nie generuj obrazu ekranu, którego nie przechwycono. Linkuj tylko do istniejących artefaktów.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/ketchup/SKILL.md</div>

<<< @/sources/skills/ketchup/SKILL.md {md}

</details>
