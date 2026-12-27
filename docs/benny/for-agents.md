---
title: "Benny: instrukcje dla agentów"
description: "Benny: instrukcje dla agentów"
---

# Benny: instrukcje dla agentów

<GuideBox>

**Po co jest.** Zapisuje oczekiwania właściciela wobec obu automatyzacji Benny i polecenia dla agenta, który instaluje pakiet.

**Kiedy użyć.** Jako punktu wyjścia do instalacji Benny. Wskaż Cursorowi ten plik i podaj docelowe repozytorium.

**Co daje w praktyce.** Agent kopiuje pakiet bez nadpisywania lokalnych zmian i sprawdza dostępność wspólnych skilli. Nie tworzy ani nie aktualizuje automatyzacji, dopóki wyraźnie o to nie poprosisz.

</GuideBox>

## Tłumaczenie

### co chcę zautomatyzować {#what-i-want-to-automate}

chcę dwie automatyzacje cursora, które współpracują ze sobą w jednym kanale slacka ze zgłoszeniami problemów.

#### automatyzacja 1: klasyfikacja zgłoszeń problemów {#automation-1-triage-issue-reports}

- wyzwalacz: gdy ktoś opublikuje nowe zgłoszenie na głównym poziomie mojego skonfigurowanego źródłowego kanału slacka, chcę, aby ta automatyzacja uruchomiła się dla tego zgłoszenia i zachowała współrzędne jego pierwotnego wątku.
- zachowanie: chcę, aby przeczytała wątek i załączniki, sklasyfikowała zgłoszenie jako błąd lub problem z wydajnością, propozycję funkcji, pytanie lub opinię albo zgłoszenie do przekierowania, i przed skierowaniem dalej ustaliła warstwę, która prawdopodobnie za nie odpowiada.
- system zgłoszeń: chcę, aby wyszukała duplikaty w skonfigurowanym systemie zgłoszeń, zaktualizowała pewny duplikat i utworzyła zgłoszenie tylko dla wyraźnie nowego błędu.
- narzędzia: chcę dostęp do czytania wątków slacka i odpowiadania w nich, skonfigurowaną integrację z systemem zgłoszeń i opcjonalną mapę kierowania zgłoszeń.
- wynik: chcę dokładnie jedną odpowiedź w wątku źródłowym z krótkim werdyktem i oznaczeniem `[benny:bug]`, `[benny:performance]` lub `[benny:other]`. oznaczenie błędu lub problemu z wydajnością może zawierać url zgłoszenia.
- granica: nigdy nie chcę, aby ta automatyzacja publikowała główną wiadomość w kanale źródłowym.

#### automatyzacja 2: odtwarzanie i naprawa potwierdzonych błędów {#automation-2-reproduce-and-fix-confirmed-bugs}

- wyzwalacz: chcę, aby ta automatyzacja uruchamiała się po tym samym nowym zgłoszeniu na głównym poziomie lub po innym obsługiwanym wyzwalaczu wybranym podczas konfiguracji, a następnie czekała na zaufane oznaczenie klasyfikacji w pierwotnym wątku.
- warunki: chcę, aby zatrzymała się, gdy ktoś wyraźnie odpowiada za naprawę. jeśli istniejący pull request lub scalony commit może naprawiać zgłoszony problem, chcę weryfikacji zamiast konkurencyjnej zmiany.
- zachowanie: chcę, aby użyła skonfigurowanego adaptera sterującego i mapy funkcji, dwukrotnie odtworzyła dokładny objaw przez prawdziwy interfejs użytkownika i zapisała zrzuty ekranu, film oraz wynik dodatkowej kontroli stanu tylko do odczytu.
- naprawa: chcę, aby weryfikowała istniejące pull requesty bez wprowadzania do nich własnych zmian. po potwierdzonym odtworzeniu błędu może podjąć jedną próbę naprawy przyczyny źródłowej w ograniczonym zakresie, użyć tdd, gdy test jest tani, przeprowadzić podstawową kontrolę zasięgu skutków i otworzyć roboczy pull request tylko wtedy, gdy dowody sprzed zmiany i po niej są pozytywne.
- narzędzia: chcę dostęp do czytania wątków slacka i odpowiadania w nich, dostęp do repozytorium i historii, tworzenie roboczych pull requestów, skonfigurowany system zgłoszeń i adapter sterujący.
- wynik: chcę dowody i zweryfikowany wynik w wątku źródłowym lub opcjonalnych wątkach operacyjnych oraz opcjonalny roboczy pull request. aktualizacje powinny być zwięzłe.
- granica: nigdy nie chcę, aby ta automatyzacja publikowała główną wiadomość w kanale źródłowym.

#### wspólne reguły {#shared-rules}

- chcę, aby kanał źródłowy i współrzędne głównego wątku pozostawały niezmienne przez całe uruchomienie.
- boty pomocnicze i debugujące traktuję jako źródło dowodów, a nie jako delegowanie pracy lub przejęcie odpowiedzialności za naprawę.
- zezwalam subagentom na pomoc, ale nie mogą publikować wiadomości na slacku ani otrzymywać danych uwierzytelniających do slacka.
- chcę, aby cały ten pakiet był zapisany commitem w `.cursor/automations/benny/` w docelowym repozytorium. jego pliki `SKILL.md` są bezpośrednimi instrukcjami automatyzacji, a nie zarejestrowanymi skillami wtyczki.
- chcę włączyć pstack przez zapisany commitem plik `.cursor/settings.json` docelowego repozytorium tylko dla wspólnych zależności, takich jak `why`, `tdd`, `unslop` i wymagane skille zasad.
- chcę, aby każdy aktywny prompt automatyzacji czytał bezpośrednio swój plik operacyjny zapisany w repozytorium. nie chcę ścieżek do pamięci podręcznej wtyczek, skopiowanych fragmentów ani wyszukiwania skilli wywoływanych poleceniem z ukośnikiem.
- przechowuję należącą do użytkownika konfigurację, mapy funkcji, mapy kierowania zgłoszeń i sekrety poza `.cursor/automations/benny/`, aby odświeżanie pakietu nie mogło ich nadpisać.
- chcę, aby obie automatyzacje bezpiecznie zatrzymywały się, gdy współrzędne kanału, dostęp do systemu zgłoszeń, adapter sterujący lub mapa funkcji są nieobecne lub niepewne.
- chcę tylko roboczych pull requestów. nie scalaj ani nie wdrażaj.

#### moja konfiguracja {#my-configuration}

- źródłowy kanał slacka: `<channel>`
- opcjonalny kanał operacyjny: `<channel or none>`
- repozytorium i domyślna gałąź: `<repo>`, `<branch>`
- system zgłoszeń: `<type, team, project, labels, intake status>`
- mapa kierowania zgłoszeń: `<path or none>`
- tożsamość klasyfikująca: `<slack identity>`
- skill sterujący: `<configured skill or adapter>`
- mapa funkcji: `<committed same-repo path outside the copied pack, or behavior to paraphrase>`
- modele: `<triage, reproduce, code, media review>`
- ciągi emoji statusu: `<seen, reproducing, reproduced, blocked, fixing, failed, pull request opened>`
- budżety: `<polling, verdict wait, follow-up, repro, rejection, fix>`
- opcjonalne możliwości tokena bota: `<none, file download, or editable operations status>`

zacznij od [`configuration.example.yaml`](/benny/templates#source-configuration-example) i [`feature-map.example.md`](/benny/reproduce-and-fix#source-feature-map-example). skopiuj je i wypełnij poza tym pakietem, na przykład w `.cursor/benny/`. przechowuj wartości sekretów w menedżerze sekretów lub w zmiennych środowiskowych.

### dla agenta {#for-the-agent}

człowiek rozpoczyna konfigurację, wskazując cursorowi ten plik. nie szukaj ani nie wywołuj znalezionego skilla benny wywoływanego poleceniem z ukośnikiem.

1. zapytaj, które repozytorium będzie uruchamiać automatyzacje.
2. traktuj katalog zawierający ten plik `FOR_AGENTS.md` jako pakiet źródłowy.
3. scal cały pakiet źródłowy z `<target-repository>/.cursor/automations/benny/`.
4. zachowaj każdy plik istniejący tylko w miejscu docelowym. nigdy nie usuwaj niepowiązanych plików ani nie nadpisuj należącej do użytkownika konfiguracji, map funkcji lub map kierowania zgłoszeń.
5. gdy istniejący plik docelowy pod ścieżką zarządzaną przez źródło różni się od źródłowego, przejrzyj diff i scal zmiany bez odrzucania lokalnych edycji. jeśli własność jest niejasna, zatrzymaj się i zapytaj przed jego zastąpieniem.
6. sprawdź, czy skopiowane pliki `FOR_AGENTS.md` i `skills/setup-benny/SKILL.md` istnieją w docelowym repozytorium.
7. przeczytaj `.cursor/automations/benny/skills/setup-benny/SKILL.md` bezpośrednio z docelowego repozytorium i postępuj zgodnie z nim.

chcę, abyś scalił ten wpis z plikiem `.cursor/settings.json` docelowego repozytorium:

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

zachowaj każde niepowiązane ustawienie i każdą wtyczkę. zachowaj komentarze i poprawną składnię jsonc, gdy istniejący plik używa jsonc.

chcę weryfikacji przez nowego agenta działającego w docelowym repozytorium. potwierdź, że skille pstack `why`, `tdd`, `unslop` oraz skille zasad używane przez benny są dostępne w zakresie projektu. nie uwzględniaj skilli wczytanych z bieżącej sesji lub z instalacji na poziomie użytkownika.

jeśli wtyczki na poziomie projektu są niedostępne lub jakakolwiek wspólna zależność jest niedostępna, zatrzymaj się i wyjaśnij, co się nie powiodło. nie dodawaj `.cursor/automations/benny/skills/` do manifestu wtyczki ani nie oczekuj, że jego pliki pojawią się na liście skilli wywoływanych poleceniem z ukośnikiem.

powiedz mi, że `.cursor/settings.json`, `.cursor/automations/benny/` i cała wskazywana konfiguracja niezawierająca sekretów muszą zostać zapisane commitem przed włączeniem którejkolwiek automatyzacji. nie twórz ani nie aktualizuj automatyzacji, dopóki wyraźnie o to nie poproszę.

przy pierwszym tworzeniu użyj wbudowanego `/automate` raz dla klasyfikacji i raz dla odtwarzania i naprawy. zakończ przegląd szkicu, zatwierdzenie, kontrolę gotowości i przekazanie do edytora automatyzacji dla pierwszej automatyzacji, zanim rozpoczniesz drugą.

sparafrazuj te zamierzenia i gotową konfigurację w każdym szkicu. prompt klasyfikacji musi czytać `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md` i postępować zgodnie z nim. prompt odtwarzania błędu musi czytać `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md` i postępować zgodnie z nim. używaj tych ścieżek względnych względem repozytorium dopiero wtedy, gdy `/automate` potwierdzi, że są zapisane commitem w repozytorium, w którym będzie działać automatyzacja.

w przypadku istniejących automatyzacji nie używaj `/automate` do ich sprawdzania ani aktualizowania. sprawdź konfigurację, a następnie użyj zwięzłej listy kontrolnej pól ze skopiowanego pliku konfiguracji, abym mógł edytować każdą automatyzację bezpośrednio w jej edytorze. nie twórz duplikatów.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/FOR_AGENTS.md</div>

<<< @/sources/automations/benny/FOR_AGENTS.md {md}

</details>
