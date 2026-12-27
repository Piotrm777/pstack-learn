@@pl-guide
**Po co jest.** Przedstawia Benny, nieaktywny pakiet dwóch automatyzacji Cursora obsługujących zgłoszenia problemów ze Slacka.

**Kiedy użyć.** Gdy chcesz zainstalować Benny w repozytorium lub sprawdzić, gdzie przechowywać jego konfigurację.

**Co daje w praktyce.** Pakiet trafia do `.cursor/automations/benny/`, a konfiguracja użytkownika pozostaje poza nim. Przed włączeniem automatyzacji zapisujesz pliki commitem i sprawdzasz działanie nieszkodliwym zgłoszeniem testowym.

@@en-guide
**Purpose.** Introduces Benny, a dormant pack of two Cursor automations that handle issue reports from Slack.

**When to use.** When you want to install Benny in a repository or check where to store its configuration.

**In practice.** The pack is copied to `.cursor/automations/benny/`, while user configuration stays outside it. Before enabling the automations, you commit the files and check their behavior with a harmless test report.

@@pl
benny udostępnia dwie automatyzacje cursora do obsługi zgłoszeń problemów ze slacka. pierwsza klasyfikuje każde zgłoszenie. druga odtwarza potwierdzone błędy i może przygotować małą roboczą poprawkę.

pliki w tym katalogu są nieaktywnymi źródłami konfiguracji i automatyzacji. nie pojawiają się jako skille wywoływane poleceniem z ukośnikiem.

### konfiguracja

1. wskaż cursorowi [`FOR_AGENTS.md`](./FOR_AGENTS.md) i podaj docelowe repozytorium.
2. pozwól konfiguracji scalić cały ten katalog z docelowym repozytorium w `.cursor/automations/benny/`. musi zachować pliki istniejące tylko w miejscu docelowym i przejrzeć konflikty zamiast nadpisywać lokalne zmiany.
3. pozwól konfiguracji włączyć pstack w pliku `.cursor/settings.json` docelowego repozytorium dla wspólnych zależności:

[[copy-code-1]]

4. przechowuj konfigurację należącą do użytkownika poza skopiowanym pakietem, na przykład w `.cursor/benny/`. dostosuj [`configuration.example.yaml`](./templates/configuration.example.yaml) i [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md).
5. zapisz commitem `.cursor/settings.json`, `.cursor/automations/benny/` i całą konfigurację niezawierającą sekretów przed włączeniem którejkolwiek automatyzacji.
6. przejrzyj każdy nowy szkic automatyzacji lub zaktualizuj istniejące automatyzacje w ich edytorach. następnie wyślij nieszkodliwe zgłoszenie testowe i sprawdź, czy każda wiadomość w kanale źródłowym pozostaje w pierwotnym wątku.

@@pl-after
## Pliki pakietu

- [Instrukcje dla agentów](site:benny/for-agents): cel obu automatyzacji i sposób przeniesienia pakietu do repozytorium.
- [Konfiguracja Benny](site:benny/setup): szczegółowe kroki przygotowania automatyzacji.
- [Klasyfikacja zgłoszeń](site:benny/triage): pierwsza automatyzacja i przykład mapy kierowania zgłoszeń.
- [Odtwarzanie i naprawa błędów](site:benny/reproduce-and-fix): druga automatyzacja, adapter sterujący, przykładowa mapa funkcji i weryfikacja istniejących poprawek.
- [Szablony i konfiguracja](site:benny/templates): prompty automatyzacji i przykładowy plik konfiguracji.

@@en-after
## Files in the pack

- [Instructions for agents](site:benny/for-agents): the purpose of both automations and how to copy the pack into a repository.
- [Setting up Benny](site:benny/setup): detailed steps for preparing the automations.
- [Issue triage](site:benny/triage): the first automation and an example routing map.
- [Reproducing and fixing issues](site:benny/reproduce-and-fix): the second automation, control adapter, example feature map, and verification of existing fixes.
- [Templates and configuration](site:benny/templates): automation prompts and an example configuration file.
