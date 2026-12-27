---
title: "ketchup-video"
description: "Skill narzędziowy ketchup-video z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# ketchup-video

<span class="doc-tag">Skill narzędziowy · <code>ketchup-video</code></span>

<GuideBox>

**Po co jest ten skill.** Przedstawia zmiany od ostatniej wiadomości użytkownika w krótkim, niemym filmie z napisami, a decyzje pozostawia w postaci tekstu pod filmem.

**Kiedy go użyć.** Gdy chcesz szybko zobaczyć, co się zmieniło, zwłaszcza jeśli praca przyniosła zrzuty ekranu, nagrania lub zmiany widoczne w interfejsie. Wywołaj go poleceniem `/ketchup-video`.

**Co daje w praktyce.** Najwyżej 10 spójnych slajdów opartych na rzeczywistych wynikach pracy. Przed osadzeniem filmu agent sprawdza czytelność napisów i czas wyświetlania każdego slajdu.

</GuideBox>

## Tłumaczenie

**Opis:** Przedstaw użytkownikowi aktualny stan tak jak `/ketchup`, pokazując to, co się wydarzyło, w krótkim filmie ze slajdami i napisami, a oczekujące decyzje podając jako tekst pod filmem. Używaj dla `/ketchup-video`.

Postępuj zgodnie z [`/ketchup`](/skills/ketchup), ale pokaż to, co się wydarzyło, w krótkim filmie z napisami zamiast jego podsumowania i ilustracji. Przedział czasu zaczyna się od ostatniej wiadomości, którą użytkownik napisał przed `/ketchup-video`, a nie przed jakimkolwiek wcześniejszym `/ketchup`. Napisanie i wyrenderowanie filmu, poza repozytorium, jest jedynym wyjątkiem od reguły tylko do odczytu. Odpowiedź składa się ze zdania otwierającego według ketchup, osadzonego filmu, jednego wiersza wymieniającego pozostałą pracę, którą możesz wykonać samodzielnie, oraz spraw do działania. Gdy film pokazuje opcje decyzji, nazywaj każdą opcję tak, jak nazywa ją film. Jeśli renderowanie zakończy się niepowodzeniem, napisz o tym w jednym wierszu i podaj tylko decyzje.

### Slajdy {#slides}

Używaj zrzutów ekranu, nagrań, diffów i danych powstałych podczas pracy, a nie tekstu z czatu, który je opisuje. Zanim zaczniesz rysować, zapisz jedno zdanie, które użytkownik powinien zapamiętać, i jeden wiersz dla każdego slajdu. Usuń każdy slajd, który nie zmienia tego, co użytkownik wie. Użyj najwyżej 10 slajdów, a im mniej, tym lepiej. Żadna z tych notatek nie trafia do odpowiedzi.

Każdy slajd przekazuje jedną myśl. Buduj slajdy na jednym obrazie i zmieniaj go z slajdu na slajd zamiast przeskakiwać do niepowiązanego obrazu. Kolor lub kształt oznacza to samo na każdym slajdzie. Pokazuj pracę w obrazach, na przykład sposób działania systemu, stos PR ze stanem każdego PR, stan przed poprawką i po niej albo opcje zestawione obok siebie. Wskazuj zmiany strzałkami, wyróżnieniami i ruchem. Slajd nigdy nie jest listą punktowaną, listą stanów, tabelą ani zbiorem prostokątów, których nic nie łączy.

Ogranicz tekst do minimum. Umieszczaj każdą etykietę na elemencie, który nazywa, używając prostych słów, których użyłby człowiek, a nie znaczników w rodzaju „Testy: zaliczone”. Nigdy nie opisuj podpisem tego, co pokazuje obraz, i nigdy nie podawaj faktu dwa razy, ani na różnych slajdach, ani w tekście pod nimi.

Pokaż rezultat każdej rzeczy, o którą prosił użytkownik, oraz to, czy jest ukończona, nadal trwa, zakończyła się niepowodzeniem czy nie została sprawdzona. Nigdy nie pokazuj jako ukończonego czegoś, co nadal czeka na użytkownika. Pokaż każdy błąd znaleziony i naprawiony po drodze. Jeśli widoczna zmiana nie ma zrzutu ekranu, napisz o tym na jej slajdzie i wskaż, co zmieniło się na ekranie. Rysuj tylko na podstawie posiadanych faktów. Nigdy nie wymyślaj liczby i nigdy nie rysuj ekranu, którego nie przechwycono.

### Napisy {#subtitles}

Każdemu slajdowi przypisz jeden krótki wiersz napisów, około dziesięciu słów, który wyraża jego sens tak, jak powiedziałbyś to użytkownikowi, wyłącznie na podstawie tego, co pokazuje ten slajd. Powiedz, co oznacza obraz, zamiast odczytywać jego etykiety. Umieść napisy na pasku pod slajdem, o tej samej wysokości na każdym slajdzie i pustym poza napisami, aby nigdy nie zasłaniały slajdu. Ustaw mały rozmiar, ale czytelny podczas odtwarzania filmu w rozmiarze czatu.

### Renderowanie {#render}

Wyrenderuj jeden niemy film w orientacji poziomej, na przykład mp4, z przejściami ruchomymi między slajdami. Każda klatka to sam slajd, od krawędzi do krawędzi, nad jego paskiem napisów. Twórz klatki ze slajdów, nigdy przez nagrywanie ekranu, i trwale wypal każde napisy w klatkach ich slajdu, aby pozostawały na ekranie przez cały czas wyświetlania slajdu. Czas wyświetlania to czas, przez który slajd jest w pełni widoczny na ekranie, nie licząc przejścia do niego ani z niego. Wyświetlaj każdy slajd wystarczająco długo, by przeczytać słowa, które dodaje: co najmniej jedną sekundę na każde trzy słowa. Slajd dodaje swoje napisy i każde słowo, którego nie było na poprzednim slajdzie, w tym etykietę, którą zmienia. Pierwszy slajd dodaje wszystkie swoje słowa. Słowa wewnątrz zrzutu ekranu nie są liczone.

Przed osadzeniem filmu sprawdź wyrenderowany plik. Obejrzyj po jednej klatce z każdego slajdu w rozmiarze czatu i sprawdź, czy napisy są czytelne i niczego nie zasłaniają. Zmierz każdy czas wyświetlania, dopasowując klatki pliku do slajdu, a nie za pomocą detektora nieruchomych klatek, który uznaje słabo widoczne końcówki przenikania za nieruchome. Porównaj liczbę słów dodawanych przez każdy slajd ze zmierzonym czasem jego wyświetlania. Popraw każdy slajd, którego nie da się przeczytać w tym czasie, wyrenderuj ponownie i sprawdź jeszcze raz.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/ketchup-video/SKILL.md</div>

<<< @/sources/skills/ketchup-video/SKILL.md {md}

</details>
