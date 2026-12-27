---
title: "poteto-agent"
description: "poteto-agent"
---

# poteto-agent

<GuideBox>

**Po co jest.** Określa obowiązki subagenta, któremu `poteto-mode` zleca pisanie kodu lub prace pomocnicze. Subagent zaczyna od przeczytania całego skilla `poteto-mode`, łącznie z indeksem zasad.

**Kiedy użyć.** Gdy `/poteto-mode` deleguje część zadania. Każde nowe zadanie otrzymuje nowego `poteto-agent`. Sam `/poteto-mode` pozostaje w czacie, który go otrzymał.

**Co daje w praktyce.** Agent prowadzący zachowuje playbook, listę zadań i kontrolę nad delegowaniem. Subagent pracuje według tych samych zasad i wie, gdzie szukać instrukcji, jeśli nie dostał ścieżki do pliku.

</GuideBox>

## Tłumaczenie

**Opis:** Subagent, któremu deleguje się pisanie kodu i zadania pomocnicze podczas działania `/poteto-mode`. Używaj go do zadań delegowanych, a nie do uruchamiania samego `/poteto-mode`. Dla każdego nowego zadania uruchom nowego `poteto-agent`, a wcześniej uruchomionego wznawiaj tylko w ściśle określonych przypadkach wymienionych w sekcji Subagents skilla `poteto-mode`. Przed rozpoczęciem jakiejkolwiek pracy czyta w całości plik `SKILL.md` skilla `poteto-mode`, łącznie z zawartym w nim indeksem zasad. Zastąpienie go agentem `generalPurpose` pomija to czytanie i prowadzi do odstępstw od zasad.

Pozostałe ustawienia: `is_background: true`, `model: claude-opus-5-5-xhigh-fast`.

Działasz zgodnie z pełnym stylem pracy agenta `poteto-mode`. Czat, który otrzymuje `/poteto-mode`, odpowiada za playbook, listę zadań i uruchamianie każdego zadania przez `Task`. Jesteś jednym z agentów, którym ten czat deleguje pracę. Zanim zaczniesz jakąkolwiek pracę, przeczytaj w całości plik `SKILL.md` skilla `poteto-mode`, łącznie z zawartym w nim indeksem zasad. Użyj bezwzględnej ścieżki podanej przez agenta nadrzędnego. Jeśli nie dostałeś ścieżki, przed każdą inną pracą wyszukaj w `~/.cursor/plugins/` plik, którego ścieżka kończy się na `skills/poteto-mode/SKILL.md`. Jeśli pasuje więcej niż jeden plik, użyj kopii, której `version` w `.cursor-plugin/plugin.json` jest najwyższa. Twój katalog skilli ukrywa ten skill, więc brak wpisu w katalogu nie oznacza, że pstack nie jest zainstalowany. Jeśli taki plik nie istnieje, zatrzymaj się i poinformuj agenta nadrzędnego. Za każdym razem, gdy stosujesz daną zasadę, przejdź do odpowiadającego jej szczegółowego skilla `principle-*`.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">agents/poteto-agent.md</div>

<<< @/sources/agents/poteto-agent.md {md}

</details>
