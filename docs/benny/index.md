---
title: "Automatyzacja Benny"
description: "Automatyzacja Benny"
---

# Automatyzacja Benny

<GuideBox>

**Po co jest.** Przedstawia Benny, nieaktywny pakiet dwóch automatyzacji Cursora obsługujących zgłoszenia problemów ze Slacka.

**Kiedy użyć.** Gdy chcesz zainstalować Benny w repozytorium lub sprawdzić, gdzie przechowywać jego konfigurację.

**Co daje w praktyce.** Pakiet trafia do `.cursor/automations/benny/`, a konfiguracja użytkownika pozostaje poza nim. Przed włączeniem automatyzacji zapisujesz pliki commitem i sprawdzasz działanie nieszkodliwym zgłoszeniem testowym.

</GuideBox>

## Tłumaczenie

benny udostępnia dwie automatyzacje cursora do obsługi zgłoszeń problemów ze slacka. pierwsza klasyfikuje każde zgłoszenie. druga odtwarza potwierdzone błędy i może przygotować małą roboczą poprawkę.

pliki w tym katalogu są nieaktywnymi źródłami konfiguracji i automatyzacji. nie pojawiają się jako skille wywoływane poleceniem z ukośnikiem.

### konfiguracja {#set-it-up}

1. wskaż cursorowi [`FOR_AGENTS.md`](/benny/for-agents) i podaj docelowe repozytorium.
2. pozwól konfiguracji scalić cały ten katalog z docelowym repozytorium w `.cursor/automations/benny/`. musi zachować pliki istniejące tylko w miejscu docelowym i przejrzeć konflikty zamiast nadpisywać lokalne zmiany.
3. pozwól konfiguracji włączyć pstack w pliku `.cursor/settings.json` docelowego repozytorium dla wspólnych zależności:

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

4. przechowuj konfigurację należącą do użytkownika poza skopiowanym pakietem, na przykład w `.cursor/benny/`. dostosuj [`configuration.example.yaml`](/benny/templates#source-configuration-example) i [`feature-map.example.md`](/benny/reproduce-and-fix#source-feature-map-example).
5. zapisz commitem `.cursor/settings.json`, `.cursor/automations/benny/` i całą konfigurację niezawierającą sekretów przed włączeniem którejkolwiek automatyzacji.
6. przejrzyj każdy nowy szkic automatyzacji lub zaktualizuj istniejące automatyzacje w ich edytorach. następnie wyślij nieszkodliwe zgłoszenie testowe i sprawdź, czy każda wiadomość w kanale źródłowym pozostaje w pierwotnym wątku.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/README.md</div>

<<< @/sources/automations/benny/README.md {md}

</details>

## Pliki pakietu

- [Instrukcje dla agentów](/benny/for-agents): cel obu automatyzacji i sposób przeniesienia pakietu do repozytorium.
- [Konfiguracja Benny](/benny/setup): szczegółowe kroki przygotowania automatyzacji.
- [Klasyfikacja zgłoszeń](/benny/triage): pierwsza automatyzacja i przykład mapy kierowania zgłoszeń.
- [Odtwarzanie i naprawa błędów](/benny/reproduce-and-fix): druga automatyzacja, adapter sterujący, przykładowa mapa funkcji i weryfikacja istniejących poprawek.
- [Szablony i konfiguracja](/benny/templates): prompty automatyzacji i przykładowy plik konfiguracji.
