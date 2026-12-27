---
title: "pstack w Claude Code"
description: "pstack w Claude Code"
---

# pstack w Claude Code

<GuideBox>

**Po co jest.** Przekłada nazwy narzędzi, pól subagentów, modeli i ścieżek używane przez pstack w Cursorze na ich odpowiedniki w Claude Code.

**Kiedy użyć.** Gdy uruchamiasz pstack w Claude Code. Agent czyta ten plik raz na sesję.

**Co daje w praktyce.** Te same skille działają w innym harnessie. Kroki wymagające funkcji dostępnych tylko w Cursorze są pomijane z jednozdaniową informacją, a praca jest kontynuowana.

</GuideBox>

## Tłumaczenie

Skille pstack używają nazw z Cursora. W Claude Code przeczytaj ten plik raz na sesję, a następnie przypisz każdej nazwie z Cursora występującej w skillu odpowiednik z poniższych tabel. `<pstack>` oznacza folder zawierający `skills/` i `docs/`. Jeśli dla pola z Cursora nie ma wiersza, pomiń to pole i poinformuj o tym. Nigdy nie przekazuj pola ani wartości, które schemat narzędzia odrzuca.

### Narzędzia {#tools}

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`. W trybie `-p` to narzędzie nie istnieje, więc zadaj pytanie zwykłym tekstem. |
| Otwarcie listy zadań lub skopiowanie kroków do narzędzia listy zadań | Użyj `TodoWrite`, jeśli sesja je udostępnia. W przeciwnym razie prowadź listę w swojej odpowiedzi i aktualizuj ją na każdym etapie. |
| Uruchomienie innego skilla pstack (`/name` lub „skill **name**”) | Odczytaj przez `Read` plik `<pstack>/skills/<name>/SKILL.md` i postępuj zgodnie z nim. Narzędzie `Skill` odmawia uruchomienia większości skilli pstack. Gdy mówisz użytkownikowi, co ma wpisać, napisz `/pstack:<name>`. |
| `Grep`, `Glob` | `Bash` z `rg`, gdy sesja nie ma `Grep` ani `Glob`. |

### Pola subagentów {#subagent-fields}

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "general-purpose"` |
| `poteto-agent`, `comment-sicko` | `pstack:poteto-agent`, `pstack:comment-sicko` |
| Linia `model:` w pliku `poteto-agent` | Zawiera identyfikator z Cursora. Przy każdym wywołaniu `Agent` uruchamiającym `pstack:poteto-agent` przekazuj `model` i `effort` zgodnie z tabelą z sekcji Modele, aby ten identyfikator nigdy nie trafił do API. |
| `readonly: true` | `subagent_type: "Explore"`. Zachowuje `Bash`, więc w instrukcjach napisz także „do not edit files”, a potem sprawdź `git status`. |
| `readonly: false` | `general-purpose`. Zachowuje serwery MCP sesji. |
| `environment: "cloud"` | `isolation: "worktree"`. Podaj gałąź lub commit, który wykonawca ma przełączyć. |
| `environment: "local"` | Pomiń. |
| `cloud_base_branch: <b>` | Powiedz wykonawcy, aby najpierw przełączył się na `<b>`. |
| `run_in_background: true` | Pomiń. Subagenci domyślnie działają w tle i powiadamiają cię po zakończeniu. |
| `resume` | Uruchom nowego agenta i wklej wcześniejszy wynik do jego instrukcji. |
| `file_attachments` | Wymień ścieżki w instrukcjach. |

### Modele {#models}

| Cursor | Claude Code |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`, na przykład `claude-opus-5-5-xhigh` | `model: "opus"` i `effort: "xhigh"`. `model` przyjmuje tylko `opus`, `sonnet`, `haiku`, `fable`. Usuń `-fast`. |
| `gemini-*` lub inny identyfikator spoza rodziny Claude | Pomiń `model`, aby agent działał na modelu sesji, i poinformuj o tym. |
| `auto` lub `inherit-parent` | Pomiń `model`. |
| Reguła `pstack-models.mdc`, `~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/pstack-models.md`. Claude Code wczytuje ten plik do każdej nowej sesji, więc linie dotyczące ról są już w kontekście. Jeśli ich nie ma, przeczytaj plik. Jeśli brakuje pliku lub linii danej roli, użyj domyślnego identyfikatora skilla. |
| Wartość roli `<model> <effort>`, na przykład `opus high` | `model: "opus"` i `effort: "high"`. |

### setup-pstack {#setup-pstack}

Claude Code wczytuje każdy plik `.md` z `~/.claude/rules/` do każdej nowej sesji, dlatego `setup-pstack` zapisuje tam swoją regułę. Wykonaj jego kroki z następującymi zmianami:

- Wykrywanie. Wykryte modele to wartości `model` wymienione w schemacie narzędzia `Agent`, każda z poziomem rozumowania spośród jego wartości `effort`. Zapisz rzeczywisty model jako `<model> <effort>`, na przykład `opus xhigh`. Poziom rozumowania jest ostatnim elementem, więc krok dotyczący budżetu działa zgodnie z opisem.
- Ustawienia domyślne. Przypisz każdemu domyślnemu identyfikatorowi odpowiednik z powyższych wierszy: `claude-opus-5-5-xhigh-fast` to `opus xhigh`, `claude-opus-5-5-high-fast` to `opus high`, `claude-fable-5-2-high` to `fable high`, a `gemini-4-neon-xhigh` to `inherit-parent`.
- Zapis. Zapisz `~/.claude/rules/pstack-models.md` bez frontmattera, umieszczając w nim kolejno linie komentarza, linię `# budget` i po jednej linii dla każdej roli z kroku 5. Nadpisz cały plik. Nigdy nie umieszczaj linii dotyczących ról w `CLAUDE.md` ani `AGENTS.md`.

### Ścieżki {#paths}

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`, `~/.cursor/skills/` | `.claude/skills/`, `~/.claude/skills/` |
| `~/.cursor/plugins/`, `.cursor-plugin/plugin.json` | `~/.claude/plugins/`, `.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`, reguły stosowane zawsze | `CLAUDE.md` albo `AGENTS.md`, gdy `CLAUDE.md` nie istnieje. Claude Code nigdy nie czyta plików `.mdc`. Wyjątkiem jest reguła modeli. Zobacz sekcję Modele. |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | `<pstack>/<path>`, gdy taki plik istnieje. Wtyczka zawiera skille, `docs/guide/` i `README.md`. Czytaj lokalną kopię i nigdy nie pobieraj tego pliku z sieci. Podaj użytkownikowi URL, gdy potrzebuje odnośnika. |
| Transkrypcje w `~/.cursor/projects/<slug>/agent-transcripts/` | `~/.claude/projects/<slug>/<session>.jsonl`. Identyfikator `slug` to ścieżka obszaru roboczego, w której każdy znak `/` i `.` zamieniono na `-`, więc `/Users/you/proj` staje się `-Users-you-proj`. Najnowszy plik `.jsonl` znajdujący się bezpośrednio w tym folderze to bieżąca sesja. Jej folder `<session>/subagents/` zawiera transkrypcje subagentów. Czytaj tylko folder tego obszaru roboczego. |

### Funkcje dostępne tylko w Cursorze {#cursor-only-features}

Claude Code nie ma Cursor Automations, Bugbota, agentów chmurowych Cursora ani wbudowanego narzędzia do PR. Gdy krok wymaga jednej z tych funkcji, umieść w odpowiedzi jedną linię `Skipped in Claude Code: <step>. <reason>.`, a następnie przejdź do następnego kroku. Nie zatrzymuj się, nie pytaj i nie ponawiaj próby. Gdy późniejszy krok potrzebuje czegoś, co miał utworzyć pominięty krok, na przykład URL lub klucza, pozostaw symbol zastępczy i podaj jego nazwę w tej linii.

| Cursor | Claude Code |
| --- | --- |
| Cursor Automations: procedury, wywołania procedur `update_state`, webhooki `api2.cursor.sh/automations`, wybudzenia procedur i żądania sekretów przez `SendToUser` | Pomiń i dodaj tę linię. |
| Bugbot | Komentarze Bugbota w PR na GitHubie są zwykłymi wątkami przeglądu, więc rozpatrz je poleceniem platformy hostingowej wskazanym w danym kroku. Pomiń krok, który uruchamia Bugbota, czeka na niego lub go konfiguruje, gdy PR nie ma kontroli ani komentarza Bugbota. |
| Agenci chmurowi Cursora | `environment: "cloud"` odpowiada worktree, jak opisano w sekcji Pola subagentów. Pomiń krok, który wymaga samego agenta chmurowego, na przykład jego statusu w panelu lub jego własnej maszyny. |
| Wbudowane narzędzie do PR | Użyj polecenia platformy hostingowej wskazanego w danym kroku, na przykład `gh pr create`. Nie jest to pominięcie, więc nie pisz żadnej dodatkowej linii. |

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/harness/claude-code.md</div>

<<< @/sources/docs/harness/claude-code.md {md}

</details>
