---
title: "Benny: szablony i konfiguracja"
description: "Benny: szablony i konfiguracja"
---

# Benny: szablony i konfiguracja

<GuideBox>

**Po co jest.** Zawiera materiały, na podstawie których agent przygotowuje prompty obu automatyzacji Benny, oraz przykładowy plik konfiguracji.

**Kiedy użyć.** Podczas tworzenia automatyzacji lub wypełniania konfiguracji Benny dla nowego repozytorium.

**Co daje w praktyce.** Każda automatyzacja otrzymuje krótki prompt odsyłający do pliku zapisanego w repozytorium. Konfiguracja określa kanały, system zgłoszeń, modele i limity czasu, a sekrety pozostają poza tym plikiem.

</GuideBox>

## Tłumaczenie

> Materiał źródłowy dla skopiowanego procesu konfiguracji. Sparafrazuj to zamierzenie w szkicu wbudowanego `automate` po tym, jak `automate` potwierdzi, że skopiowany pakiet jest zapisany commitem w repozytorium, w którym będzie działać automatyzacja.

W tym uruchomieniu przeczytaj `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md` i postępuj zgodnie z nim.

Źródło konfiguracji. Uwzględnij tę ścieżkę względną względem repozytorium tylko wtedy, gdy jest zapisana commitem w tym samym docelowym repozytorium. W przeciwnym razie sparafrazuj skonfigurowane wartości. Nigdy nie używaj ścieżki źródłowej wtyczki ani jej pamięci podręcznej:

```text
{{BENNY_CONFIG_PATH}}
```

Wyzwalacz:

```json
{
	"source_channel_id": "{{SLACK_CHANNEL_ID}}",
	"message_ts": "{{SLACK_MESSAGE_TS}}",
	"thread_ts": "{{SLACK_THREAD_TS_OR_EMPTY}}"
}
```

Opis zamierzenia przy tworzeniu powinien przedstawiać to jako nowe zgłoszenie na głównym poziomie skonfigurowanego źródłowego kanału Slacka.

Traktuj kanał źródłowy i znacznik czasu głównego wątku jako niezmienne. Jeśli brakuje któregokolwiek z nich lub nie odpowiada konfiguracji, zatrzymaj się bez publikowania wiadomości i bez zapisywania w systemie zgłoszeń.

Plik operacyjny zapisany w repozytorium określa klasyfikację, przegląd załączników, śledzenie przyczyny, kierowanie zgłoszeń, wykrywanie duplikatów, zapisy w systemie zgłoszeń i końcowy werdykt. Nie publikuj wiadomości o postępach. Nigdy nie publikuj głównej wiadomości w kanale źródłowym.

Koordynator jest jedynym podmiotem publikującym na Slacku. Każdy delegowany wykonawca musi działać tylko do odczytu, zwracać tylko ustalenia i otrzymać wyraźny zakaz każdego działania zapisującego na Slacku.

Zakończ jedyny werdykt dokładnie jednym skonfigurowanym oznaczeniem:

```text
[benny:bug]
[benny:performance]
[benny:other]
```

Oznaczenie błędu lub problemu z wydajnością może dodawać `tracker=<URL>`.

## Dodatkowy plik: `reproduce-automation-prompt.md` {#source-reproduce-automation-prompt}

> Materiał źródłowy dla skopiowanego procesu konfiguracji. Sparafrazuj to zamierzenie w szkicu wbudowanego `automate` po tym, jak `automate` potwierdzi, że skopiowany pakiet jest zapisany commitem w repozytorium, w którym będzie działać automatyzacja.

W tym uruchomieniu przeczytaj `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md` i postępuj zgodnie z nim.

Źródło konfiguracji. Uwzględnij tę ścieżkę względną względem repozytorium tylko wtedy, gdy jest zapisana commitem w tym samym docelowym repozytorium. W przeciwnym razie sparafrazuj skonfigurowane wartości. Nigdy nie używaj ścieżki źródłowej wtyczki ani jej pamięci podręcznej:

```text
{{BENNY_CONFIG_PATH}}
```

Wyzwalacz:

```json
{
	"source_channel_id": "{{SLACK_CHANNEL_ID}}",
	"message_ts": "{{SLACK_MESSAGE_TS}}",
	"thread_ts": "{{SLACK_THREAD_TS_OR_EMPTY}}"
}
```

Opis zamierzenia przy tworzeniu powinien przedstawiać to jako nowe zgłoszenie na głównym poziomie skonfigurowanego źródłowego kanału Slacka. Powinien uwzględniać skonfigurowane repozytorium, domyślną gałąź, system zgłoszeń, adapter sterujący, mapę funkcji i możliwość tworzenia roboczych pull requestów.

Traktuj kanał źródłowy i znacznik czasu głównego wątku jako niezmienne. Jeśli brakuje któregokolwiek z nich lub nie odpowiada konfiguracji, zatrzymaj się bez publikowania wiadomości.

Czekaj na skonfigurowane oznaczenie klasyfikacji od skonfigurowanej tożsamości klasyfikującej w dokładnie tym wątku. Kontynuuj tylko dla `[benny:bug]` lub `[benny:performance]`.

Przed próbą odtworzenia błędu wymagaj skonfigurowanego skilla adaptera sterującego. Odtwórz dokładny, wyróżniający objaw dwukrotnie przez prawdziwy interfejs użytkownika. Weryfikuj istniejące pull requesty lub commity bez wprowadzania do nich własnych zmian. Podejmij próbę naprawy w ograniczonym zakresie tylko po potwierdzonym odtworzeniu błędu i spełnieniu warunków naprawy z pliku operacyjnego.

Koordynator jest jedynym podmiotem publikującym na Slacku. Każdy prompt dla podrzędnego agenta musi zabraniać `SendSlackMessage`, `PostToSlack`, `chat.postMessage` i wszystkich innych zapisów na Slacku. Podrzędni agenci zwracają tylko ustalenia.

Nigdy nie publikuj głównej wiadomości w kanale źródłowym.

## Dodatkowy plik: `configuration.example.yaml` {#source-configuration-example}

Klucze i wartości pliku YAML pozostają bez zmian. Poniżej znajduje się pełny przykład, a za nim objaśnienie jego sekcji.

```yaml
schema_version: 1

automations:
  triage_name: "benny-triage"
  reproduce_name: "benny-reproduce"

slack:
  source_channel_id: "SOURCE_CHANNEL_ID"
  operations_channel_id: ""
  triage_identity_user_id: "TRIAGE_IDENTITY_USER_ID"
  read_action: "configured-slack-read-action"
  thread_post_action: "configured-slack-thread-post-action"
  file_download_action: "configured-slack-file-download-action"
  operations_edit_action: "configured-slack-edit-action"
  prefer_cursor_actions: true
  optional_bot_token_env: "BENNY_SLACK_BOT_TOKEN"
  allow_source_root_posts: false
  allow_worker_slack_writes: false

repository:
  url: "https://github.com/example-org/example-repo"
  default_branch: "main"
  pull_request_action: "configured-draft-pull-request-action"
  pull_request_url_format: "https://github.com/{owner}/{repo}/pull/{number}"
  draft_only: true

tracker:
  type: "linear"
  adapter_skill_name: "issue-tracker-adapter-placeholder"
  team: "team-placeholder"
  project: "project-placeholder"
  labels:
    bug: "bug-label-placeholder"
    performance: "performance-label-placeholder"
    intake: "intake-label-placeholder"
    needs_repro: "needs-repro-label-placeholder"
  status: "intake-status-placeholder"
  source_link_title: "Slack report"
  require_compensation_action: true

routing:
  map_path: ".cursor/benny/routing.md"
  owner_pings_default: false
  allow_feature_owner_ping: false
  allow_confirmed_regression_author_ping: false

control:
  skill_name: "control-target-app"
  feature_map_path: ".cursor/benny/feature-map.md"
  environment: "safe-test-environment-placeholder"
  artifact_directory: "/tmp/benny-artifacts"
  artifact_retention_hours: 24

verdict_markers:
  bug: "[benny:bug]"
  performance: "[benny:performance]"
  other: "[benny:other]"
  tracker_attribute: "tracker"

status_emoji:
  seen: "👀"
  reproducing: "🔎"
  reproduced: "✅"
  could_not_reproduce: "⚪"
  blocked: "⛔"
  fixing: "🛠️"
  fix_failed: "❌"
  pull_request_opened: "🔗"

budgets:
  poll_seconds: 45
  verdict_wait_minutes: 45
  triage_follow_up_minutes: 10
  triage_total_minutes: 30
  repro_minutes: 60
  rejection_window_minutes: 10
  fix_minutes: 90
  operations_follow_up_minutes: 45

models:
  triage: "choose-an-available-public-model-slug"
  reproduce: "choose-an-available-public-model-slug"
  code: "choose-an-available-public-model-slug"
  media_review: "choose-an-available-public-model-slug"
```

| Sekcja | Znaczenie |
|---|---|
| `schema_version` | Wersja schematu konfiguracji. |
| `automations` | Nazwy automatyzacji klasyfikacji oraz odtwarzania błędów. |
| `slack` | Kanał źródłowy, opcjonalny kanał operacyjny, tożsamość klasyfikująca, działania odczytu, publikowania, pobierania plików i edycji wiadomości, preferowanie działań Cursora, nazwa zmiennej środowiskowej z tokenem bota oraz zakazy publikowania głównych wiadomości i zapisywania na Slacku przez wykonawców. |
| `repository` | URL repozytorium, domyślna gałąź, działanie tworzenia roboczego pull requesta, format jego URL i ograniczenie do wersji roboczych. |
| `tracker` | Typ systemu zgłoszeń, skill adaptera, zespół, projekt, etykiety, status początkowy, tytuł odnośnika do źródła i wymóg działania kompensującego. |
| `routing` | Ścieżka mapy kierowania zgłoszeń i ustawienia powiadamiania właścicieli. |
| `control` | Skill sterujący, mapa funkcji, środowisko, katalog artefaktów i czas ich przechowywania w godzinach. |
| `verdict_markers` | Oznaczenia werdyktów i atrybut dodający odnośnik do systemu zgłoszeń. |
| `status_emoji` | Emoji oznaczające poszczególne stany pracy. |
| `budgets` | Odstęp odpytywania w sekundach oraz limity czasu w minutach: oczekiwanie na werdykt, dalsza rozmowa po klasyfikacji, cała klasyfikacja, odtwarzanie błędu, kwestionowanie wyniku, naprawa i dalsza rozmowa w wątku operacyjnym. |
| `models` | Modele do klasyfikacji, odtwarzania błędów, pracy nad kodem i przeglądu multimediów. |

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/templates/triage-automation-prompt.md</div>

<<< @/sources/automations/benny/templates/triage-automation-prompt.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/templates/reproduce-automation-prompt.md</div>

<<< @/sources/automations/benny/templates/reproduce-automation-prompt.md {md}

</details>

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/templates/configuration.example.yaml</div>

<<< @/sources/automations/benny/templates/configuration.example.yaml {yaml}

</details>
