@@pl-guide
**Po co jest.** Opisuje układ stron serwisu i proponuje ścieżki czytania zależne od tego, czego szukasz.

**Kiedy użyć.** Przed rozpoczęciem czytania lub gdy chcesz szybko znaleźć konkretny dokument źródłowy.

**Co daje w praktyce.** Wiesz, gdzie kończy się omówienie, a zaczyna tłumaczenie, jak porównać je z oryginałem i dokąd prowadzą odnośniki.

@@en-guide
**Purpose.** Describes the layout of the site and suggests reading paths depending on what you are looking for.

**When to use.** Before you start reading, or when you want to quickly find a specific source document.

**In practice.** You know where the overview ends and the documentation begins, how to check the raw source, and where links lead.

@@pl
## Układ strony

Każda strona oparta na pliku pstack ma stały układ:

1. **Omówienie** wyjaśnia, po co jest dany dokument, kiedy go użyć i co daje w praktyce.
2. **Tłumaczenie** zawiera pełną polską wersję dokumentu. W wersji angielskiej w tym miejscu znajduje się oryginalna dokumentacja.
3. **Oryginał** to zwijany blok z dosłowną treścią pliku z pstack 0.15.51. W razie rozbieżności rozstrzyga oryginał.

Polecenia, nazwy skilli i identyfikatory pozostają po angielsku. Przykładowe prompty w blokach kodu zachowano w oryginalnym brzmieniu, ponieważ są to polecenia, które można skopiować do agenta.

## Wybierz ścieżkę

| Chcesz | Zacznij od |
|---|---|
| Wykonać pierwsze zadanie | [Oficjalny przewodnik](site:guide/index), czytany po kolei od rozdziału o konfiguracji. |
| Zrozumieć budowę wtyczki | [Struktura plików](site:structure/physical), [architektura](site:structure/architecture) i [przebieg zadania](site:structure/lifecycle). |
| Przejrzeć wszystkie procesy pracy | [Playbooki](site:playbooks/index), [zasady](site:principles/index) i [skille narzędziowe](site:skills/index). |
| Sprawdzić dokładne reguły agenta | [poteto-mode](site:entry/poteto-mode) i [reguły dla subagentów](site:agents/worker). |
| Używać pstack w Claude Code | [pstack w Claude Code](site:entry/claude-code). |
| Zautomatyzować obsługę zgłoszeń ze Slacka | [Automatyzacja Benny](site:benny/index). |

## Nawigacja i wyszukiwanie

Przyciski **PL** i **EN** na górnym pasku przełączają tę samą stronę na drugi język. Wyszukiwarka działa lokalnie w przeglądarce. Możesz też przełączać jasny i ciemny motyw.

Odnośniki do dokumentów opisanych w tym serwisie prowadzą do odpowiedniej strony w wybranym języku. Odnośniki do pomocniczych skryptów, katalogów i innych plików, które nie mają osobnej strony, prowadzą do repozytorium pstack w serwisie GitHub.

## Terminologia

W polskich tekstach zachowano nazwy `playbook`, `skill`, `subagent`, `worktree`, `prompt`, `PR`, `commit` i `diff`. `Principle` tłumaczymy jako **zasada**, `root cause` jako **przyczyna źródłowa**, `blast radius` jako **zasięg skutków**, a `runtime evidence` jako **dowody z działania programu**.

## Zakres serwisu

Serwis zawiera pełny przewodnik po pstack 0.15.51: 115 stron po polsku i 115 stron po angielsku. Obejmuje wprowadzenie, opis struktury, punkty wejścia, agentów, oficjalny przewodnik, automatyzację Benny, wszystkie 22 [playbooki](site:playbooks/index), 24 [zasady](site:principles/index), 35 [skilli narzędziowych](site:skills/index) oraz [podsumowanie](site:takeaways).

@@en
## Page layout

Every page based on a pstack file has a consistent layout:

1. **Overview** explains the purpose of the document, when to use it, and what it provides in practice.
2. **Original documentation** presents the documentation from pstack. In the Polish version, this section contains a full translation.
3. **Raw source** is a collapsible block containing the verbatim file from pstack 0.15.51. If there is a discrepancy, the original takes precedence.

Commands, skill names, and identifiers remain in English in both languages.

## Choose a path

| You want to | Start with |
|---|---|
| Complete a first task | The [official guide](site:guide/index), read in order starting with setup. |
| Understand how the plugin is built | [File structure](site:structure/physical), [architecture](site:structure/architecture), and [task lifecycle](site:structure/lifecycle). |
| Browse all workflows | [Playbooks](site:playbooks/index), [principles](site:principles/index), and [tool skills](site:skills/index). |
| Check the agent's exact rules | [poteto-mode](site:entry/poteto-mode) and [worker rules](site:agents/worker). |
| Use pstack in Claude Code | [pstack in Claude Code](site:entry/claude-code). |
| Automate handling of Slack reports | [Benny automation](site:benny/index). |

## Navigation and search

The **PL** and **EN** buttons in the top bar switch the same page to the other language. Search runs locally in your browser. You can also switch between light and dark themes.

Links to documents covered by this site lead to the corresponding page in the selected language. Links to helper scripts, directories, and other files without a separate page lead to the pstack repository on GitHub.

## Terminology

The Polish texts retain the terms `playbook`, `skill`, `subagent`, `worktree`, `prompt`, `PR`, `commit`, and `diff`. `Principle` is translated as **zasada**, `root cause` as **przyczyna źródłowa**, `blast radius` as **zasięg skutków**, and `runtime evidence` as **dowody z działania programu**.

## Site coverage

The site contains the complete guide to pstack 0.15.51: 115 pages in Polish and 115 pages in English. It covers the introduction, structure, entry points, agents, official guide, Benny automation, all 22 [playbooks](site:playbooks/index), 24 [principles](site:principles/index), 35 [tool skills](site:skills/index), and [takeaways](site:takeaways).
