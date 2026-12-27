---
title: "technical-writing"
description: "Skill narzędziowy technical-writing z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# technical-writing

<span class="doc-tag">Skill narzędziowy · <code>technical-writing</code></span>

<GuideBox>

**Po co jest ten skill.** Określa standard pisania technicznego, który łączy podział dokumentów według Diátaxis, styl Google dla programistów, reguły uproszczonego języka technicznego (STE) i zasady jednoznacznej składni.

**Kiedy go użyć.** Gdy piszesz lub przeglądasz dokumentację, RFC, pliki README, opisy PR lub komunikaty commitów. Wywołaj go poleceniem `/technical-writing`.

**Co daje w praktyce.** Dokument ma jeden określony cel, a jego zdania są krótkie i jednoznaczne, dzięki czemu zmęczony inżynier rozumie tekst po pierwszym przeczytaniu.

</GuideBox>

## Tłumaczenie

**Opis:** Wielowarstwowy standard pisania technicznego: struktura Diátaxis, zdania według stylu Google dla programistów, reguły instrukcji STE, składnia Global English. Używaj dla `/technical-writing` lub podczas pisania albo przeglądania dokumentacji, RFC, plików README, opisów PR lub komunikatów commitów.

Pisz tak, aby zmęczony inżynier zrozumiał tekst po pierwszym przeczytaniu.

- Usuń każde słowo, które nie pełni żadnej funkcji.
- Używaj krótkiego, codziennego słowa: „używać”, a nie „wykorzystywać”.
- Gdy reguła pogarsza zdanie, popraw zdanie w inny sposób albo zostaw je bez zmian.
- Pisz rzeczywistą nazwę symbolu, pliku, flagi lub polecenia, a nie jej synonim ani opis.
- Nie wymyślaj żargonu. Używaj słów, które programista wypowiedziałby na głos. Przy pierwszym użyciu nazwanego wzorca wyjaśnij, co oznacza.

### Różnicuj rytm {#vary-the-rhythm}

- Mieszaj zdania różnej długości. Podziel zdanie, które zawiera dwie myśli. Zachowaj długie zdanie, które zawiera jedną myśl.
- W wyjaśnieniach przedstawiaj stanowisko. Dokumentację referencyjną pisz rzeczowo.
- Bądź konkretny. Nie pisz „zmiany schematu mogą powodować problemy”, lecz „zmiana nazwy kolumny powoduje niepowodzenie budowania”.

### Najpierw wybierz tryb (Diátaxis) {#pick-the-mode-first-diataxis}

Jeden dokument, jeden tryb. Nie mieszaj trybów. Zamiast tego podziel dokument i połącz części odnośnikami.

- **Samouczek: nauka przez działanie.** Powiedz, co zbuduje osoba ucząca się. Każdy krok daje widoczny wynik, a ty mówisz, co powinna zobaczyć. Na wyjaśnienie przeznacz jedno zdanie składowe i odnośnik.
- **Instrukcja: kroki prowadzące do celu.** Rozwiąż problem czytelnika. Załóż, że jest kompetentny. Tylko działania. Dopuszczaj rozgałęzienia. Nazwij instrukcję od zadania.
- **Dokumentacja referencyjna: fakty do wyszukiwania.** Tylko opisuj. Pisz rzeczowo, kompletnie i stanowczo. Odzwierciedlaj strukturę opisywanej rzeczy.
- **Wyjaśnienie: zrozumienie i przyczyny.** Jeden ograniczony temat. Podaj kontekst: decyzje projektowe, historię, ograniczenia, alternatywy. Opinie są dozwolone tutaj i nigdzie indziej.

### Pisz zdania skierowane do czytelnika (styl Google dla programistów) {#write-sentences-to-the-reader-google-developer-style}

- Zwracaj się do czytelnika bezpośrednio, w czasie teraźniejszym.
- Mów, kto co robi. Strona bierna jest dopuszczalna tylko wtedy, gdy wykonawca jest nieznany lub nieistotny.
- Pisz instrukcje jako polecenia. Umieszczaj warunek przed instrukcją, a typowy przypadek na początku.
- Nie używaj modnych haseł, języka przenośnego ani słowa „proszę”, a w procedurze nigdy nie używaj słów „po prostu”, „łatwo” ani „szybko”.
- Nie zapowiadaj z góry treści i nie zaczynaj kolejnych zdań od tej samej frazy.
- Twórz odnośniki ze słów, które mówią, dokąd prowadzi odnośnik.
- Nagłówki przekazują sedno i mają wielką literę tylko na początku oraz w nazwach własnych. Jeden nagłówek h1 na stronę, bez pomijania poziomów.
- Listy numerowane stosuj dla sekwencji, a punkty dla wszystkiego innego. Wprowadzaj listę pełnym zdaniem. Zachowaj równoległą budowę elementów.
- Kod zapisuj czcionką kodu. Elementy UI pogrubiaj. Stosuj przecinki szeregowe zgodnie z regułami języka. Usuń „itd.”.

### Przekazuj po jednej informacji (reguły STE) {#make-statements-load-one-at-a-time-ste-rules}

- Jedna instrukcja na zdanie. W pozostałych miejscach jedna myśl na zdanie.
- Dziel instrukcje dłuższe niż około 20 słów i inne zdania dłuższe niż około 25 słów.
- Umieszczaj ostrzeżenie lub warunek przed krokiem, którego dotyczy.
- Zachowuj angielskie rodzajniki „the” i „a”.
- Nadawaj każdemu słowu jedno znaczenie i wybierz jedno słowo dla każdej czynności.
- Pisz procedury jako bezpośrednie polecenia, nigdy jako narrację i nigdy w stronie biernej.
- Unikaj angielskich słów zakończonych na „-ing”, gdy możesz.

### Nie pozostawiaj zdań, które można odczytać na dwa sposoby (Global English) {#leave-no-sentence-open-to-two-readings-global-english}

- Umieszczaj słowa takie jak „tylko” i „nie” obok słowa, którego znaczenie zmieniają.
- Rozbijaj długie ciągi rzeczowników.
- Spraw, aby każde „ono”, „one” i „to” wskazywało jedną oczywistą rzecz. Nigdy nie używaj „to” ani „co” w odniesieniu do całego zdania składowego.
- Nie pomijaj czasowników ani drobnych słów pokazujących strukturę zdania, takich jak „że”.
- Powtarzaj rodzajnik w wyliczeniu, gdy zapobiega to błędnemu odczytaniu. Określ, które części łączy „i” lub „lub”.
- Używaj kropek, a nie średników ani długich pauz. Nie używaj ukośników ani zapisu „(s)”. Tekst w nawiasie powinien stanowić pełną jednostkę gramatyczną.
- Nazywaj każdą rzecz jedną nazwą, wszędzie.
- Pomijaj idiomy, wyrażenia potoczne, skróty łacińskie i metafory.

### Styl i specyfika repozytorium {#voice-and-repo-specifics}

- Zastosuj skill **unslop** do każdego dokumentu, którego dotyczy ten skill. Tamten skill zawiera katalog wzorców niedbałego pisania: słownictwo AI, wypełniacze, asekuracyjne sformułowania i charakterystyczne cechy formatowania.
- Opisy PR i komunikaty commitów również są tekstami. Obowiązują w nich wszystkie warstwy z wyjątkiem Diátaxis. Treść PR jest odprawą, którą osoba przeprowadzająca przegląd może przeczytać w mniej niż minutę. Nie wklejaj logów pracy równoległej, list skrótów SHA ani tabel metryk. Dodawaj do nich odnośniki.
- Teksty w UI produktu nie są dokumentacją. Stosuj do nich wytyczne dotyczące tekstów obowiązujące w twoim produkcie.
- We fragmentach kodu stosuj wcięcia tabulatorami. Pisz rzeczywiste ścieżki. Spraw, aby każde stwierdzenie o liczbie elementów lub strukturze drzewa było prawdziwe w commicie, który je wprowadza, i dołącz polecenie, które je odtwarza.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/technical-writing/SKILL.md</div>

<<< @/sources/skills/technical-writing/SKILL.md {md}

</details>
