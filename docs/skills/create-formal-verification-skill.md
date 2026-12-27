---
title: "create-formal-verification-skill"
description: "Skill narzędziowy create-formal-verification-skill z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# create-formal-verification-skill

<span class="doc-tag">Skill narzędziowy · <code>create-formal-verification-skill</code></span>

<GuideBox>

**Po co jest ten skill.** Tworzy lokalny dla projektu skill weryfikacji formalnej, który sprawdza właściwość kodu we wszystkich przypadkach w określonym zakresie.

**Kiedy go użyć.** Gdy błąd jest kosztowny, a testy rzadko docierają do jego przyczyny, na przykład przy współbieżności, ponawianiu prób, automatach stanów, parserach lub niebezpiecznym kodzie. Wywołaj go poleceniem `/create-formal-verification-skill`.

**Co daje w praktyce.** Jedno polecenie sprawdzające wybraną właściwość, dowód, że kontrola wykrywa celowo wprowadzony błąd, oraz czytelny opis zakresu i założeń. Nie musisz znać języka weryfikacji, aby skorzystać z wyniku.

</GuideBox>

## Tłumaczenie

**Opis:** Wygeneruj lokalny dla projektu skill, który formalnie weryfikuje kod tam, gdzie błąd kosztuje najwięcej, a testy docierają najmniej, w dowolnym języku i za pomocą odpowiedniego narzędzia weryfikacyjnego. Używaj dla `/create-formal-verification-skill`, „sprawdź ten wyścig za pomocą weryfikacji modeli”, „udowodnij ten niezmiennik” lub gdy współbieżność, ponawianie prób, automaty stanów, parsery lub niebezpieczny kod wymagają więcej niż testów.

Test sprawdza przypadki, o których napisaniu ktoś pomyślał. Weryfikacja formalna sprawdza każdy przypadek w określonym zakresie: każdą kolejność kroków w modelu, każde dane wejściowe do pewnej granicy albo każde dane wejściowe. Ten skill znajduje część repozytorium, w której ma to największe znaczenie, weryfikuje jedną jej właściwość i pozostawia lokalny dla projektu skill, który pozwala następnemu agentowi sprawdzić zmianę względem tej właściwości. Napisz ten skill dla agenta, który czyta go bez przygotowania, w trakcie zmiany, i nigdy nie widział twojej pracy. Użytkownik musi móc zaufać wynikowi i działać na jego podstawie bez uczenia się języka weryfikacji.

### Wybierz cel na podstawie kodu {#choose-the-target-from-the-code}

Odpowiadaj na podstawie bazy kodu i pytaj użytkownika tylko o to, czego nie możesz zaobserwować. Jeśli użytkownik wskazał obszar lub błąd, zacznij od niego.

Dobrym celem jest obietnica składana przez kod, której złamanie szkodzi użytkownikom, a testy rzadko docierają do przypadku, który ją łamie. Wybierz najistotniejszy taki cel w repozytorium, a nie ten, który najłatwiej zweryfikować.

### Pozwól, by pytanie wybrało narzędzie {#let-the-question-choose-the-tool}

Wybierz narzędzie, które odpowiada na pytanie najniższym kosztem: narzędzie do weryfikacji modeli, asystenta dowodzenia, weryfikator oparty na SMT lub inne narzędzie. Pytanie, czy zdarzenia mogą wystąpić w niekorzystnej kolejności, zwykle pasuje do narzędzia do weryfikacji modeli działającego na małym modelu projektu, a domyślnym wyborem jest tu TLA+ dla dowolnego języka. Pytanie, czy sam kod zachowuje się poprawnie dla każdych danych wejściowych, na przykład pod względem bezpieczeństwa pamięci, przepełnienia lub niezmiennika struktury danych, zwykle pasuje do weryfikatora działającego na kodzie. Jeśli żaden weryfikator nie działa dla tego języka, powiedz o tym i przetestuj rzeczywisty kod na wygenerowanych danych wejściowych, a nie ręcznie utworzony model funkcji. Właściwość, która musi zachodzić dla każdego rozmiaru, gdzie ograniczenie nie wystarcza, może wymagać dowodu. Preferuj narzędzie, które programiści repozytorium mogą zainstalować i uruchomić, i powiedz użytkownikowi, dlaczego je wybrano.

### Co decyduje o jakości {#what-makes-it-good}

- **Wierność kodowi.** Każda część modelu lub dowodu wskazuje kod, który osoba przeprowadzająca przegląd może otworzyć. To, co weryfikacja traktuje jako jeden niepodzielny krok, jest jednym niepodzielnym krokiem w kodzie. Nazwy pochodzą z tego repozytorium.
- **Zdolność do wykrywania błędów.** Kontrola, której niepowodzenia nigdy nie widziano, niczego nie dowodzi. Pokaż, że każda właściwość jest naruszona w zepsutym wariancie kodu, który chroni, na przykład po usunięciu kontroli lub zmianie kolejności kroku.
- **Ustalenia pozostają ustaleniami.** Gdy obecny kod narusza właściwość, zgłoś to z kontrprzykładem wyrażonym w terminach kodu. Nie osłabiaj właściwości ani modelu, dopóki kontrola nie przejdzie, i nie zmieniaj kodu produktu, chyba że użytkownik o to poprosi.
- **Uczciwość co do zakresu.** Powiedz, co zweryfikowano, przy jakich ograniczeniach i założeniach oraz co pominięto. Pozytywny wynik obejmuje model lub ograniczenie, a nie cały system.
- **Czytelność bez narzędzia.** Opisz właściwość i szkodę, każdą w jednym prostym zdaniu. Przedstaw kontrprzykład jako krótką sekwencję kroków słowami używanymi w kodzie.
- **Niski koszt ponownego uruchomienia.** Jedno polecenie, odtwarzalna wersja narzędzia i uruchomienie na tyle krótkie, że następny agent użyje go przy każdej istotnej zmianie.
- **Zgodność z kodem.** Zapisz, które pliki i funkcje obejmuje każda kontrola, oraz commit, w którym ostatnio potwierdzono, że weryfikacja je opisuje. Gdy objęty kontrolą kod zmieni się po tym commicie, następny agent może zobaczyć, że weryfikacja wymaga ponownego sprawdzenia.

### Wygeneruj skill weryfikacyjny {#generate-the-verify-skill}

Napisz lokalny dla projektu skill z frontmatterem, który wskazuje obszar i mówi, kiedy go używać. Bez frontmattera skill nigdy się nie zarejestruje. Na podstawie samego skilla następny agent musi móc ustalić, czy zmiana dotyczy zweryfikowanego kodu, uruchomić kontrolę, odróżnić rzeczywisty błąd od błędu modelowania i zaktualizować weryfikację, gdy zmiana jest zamierzona. Umieść w skillu zapis zakresu kontroli i commit synchronizacji oraz poleć następnemu agentowi przesuwać commit synchronizacji do przodu dopiero po potwierdzeniu, że weryfikacja opisuje kod w nowym commicie. Używaj rzeczywistych poleceń, ścieżek i nazw z tego repozytorium i nie pozostawiaj miejsc do uzupełnienia.

Jeśli kontrolą jest model TLA+, poleć następnemu agentowi odczytywać każdy wynik za pomocą skilla pstack [`/statechart`](/skills/statechart). Pokazuje on każde naruszenie niezmiennika znalezione przez narzędzie weryfikujące jako najkrótszą ścieżkę opisaną prostymi słowami. Gdy kontrola przechodzi, `/statechart` rysuje diagram pokazujący, jak system przechodzi między stanami. Odwołuj się do `/statechart` po nazwie. Jego polecenia, opcje i ścieżki plików zmieniają się między wydaniami i maszynami, więc nie kopiuj żadnych z nich do wygenerowanego skilla ani jego skryptów.

### Udowodnij działanie przed przekazaniem {#prove-it-before-you-hand-off}

Wykonaj raz wygenerowany skill tak, jak zrobiłby to następny agent, na tymczasowej zmianie, która narusza właściwość w rzeczywistym kodzie. Musi wykryć to naruszenie. Następnie odrzuć tymczasową zmianę i potwierdź, że kontrola wróciła do stanu początkowego: przechodzi albo kończy się niepowodzeniem tylko z powodu ustaleń, które zaraportujesz. Skill weryfikacyjny, którego nigdy nie uruchomiono, jest projektem. Jeśli skill nie wykrywa naruszenia lub któryś krok się nie wykonuje, napraw skill lub weryfikację, a nie tymczasową zmianę.

### Przekaż wynik {#hand-off}

Powiedz użytkownikowi, co zweryfikowano, jakiego narzędzia użyto i dlaczego, jakie są ograniczenia, co kontrola wykazała prostymi słowami, jak ją uruchomić i czego nie obejmuje. Zaproponuj drugi cel tylko wtedy, gdy znaleziono cel o zbliżonym znaczeniu. Wskaż użytkownikowi `/maintain-formal-verification-skill` jako sposób przywrócenia zgodności weryfikacji po zmianach, przy których jej nie sprawdzono ponownie.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/create-formal-verification-skill/SKILL.md</div>

<<< @/sources/skills/create-formal-verification-skill/SKILL.md {md}

</details>
