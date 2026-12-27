---
title: "Czym jest pstack"
description: "Czym jest pstack"
---

# Czym jest pstack

<GuideBox>

**Po co jest.** Wyjaśnia, czym jest pstack i jaki problem rozwiązuje: agentów piszących dużo kodu, którego nikt nie sprawdził.

**Kiedy użyć.** Gdy pierwszy raz poznajesz pstack i chcesz zrozumieć, od czego zacząć.

**Co daje w praktyce.** Wiesz, że codzienna praca zaczyna się od `/poteto-mode`, a pozostałe skille agent dobiera sam. Znasz też ograniczenia: część funkcji działa tylko w Cursorze, a kilka narzędzi wymaga osobnej wtyczki.

</GuideBox>

## Mniej kodu, więcej dowodów

pstack to wtyczka autorstwa Lauren Tan, opublikowana na licencji MIT. Zawiera skille, czyli pliki instrukcji, których autorka używa do codziennej pracy z agentami programistycznymi. Ten serwis opisuje wersję **0.15.51**.

Według [README pstack](/entry/readme) celem wtyczki jest pisanie mniejszej ilości kodu lepszej jakości. Dopiero gdy można zaufać jednemu agentowi, że napisze kod możliwy do zweryfikowania, warto uruchamiać wielu agentów równolegle.

## Z czego składa się pstack

| Element | Liczba | Rola |
|---|---|---|
| Punkt wejścia | 1 | `/poteto-mode` odbiera zadanie i wybiera sposób pracy. |
| Playbooki | 22 | Określają kolejność kroków dla konkretnych rodzajów zadań, na przykład naprawy błędu lub dostarczenia zmian. |
| [Skille narzędziowe](/skills/) | 35 | Wykonują określone czynności: wyjaśniają kod, projektują rozwiązanie, uruchamiają pracę równoległą lub porządkują tekst. |
| Zasady | 24 | Określają, jak agent ma podejmować decyzje, na przykład usuwać przyczynę źródłową zamiast ukrywać objaw. |

W katalogu `skills/` znajduje się 60 skilli: `poteto-mode`, 24 zasady i 35 skilli narzędziowych. Wtyczka zawiera też definicje dwóch subagentów, oficjalny przewodnik w dziesięciu rozdziałach i nieaktywną automatyzację [Benny](/benny/).

## Jak wygląda pierwsze zadanie

1. Zainstaluj wtyczkę poleceniem `/add-plugin pstack`.
2. Uruchom `/setup-pstack`, wybierz budżet rozumowania i modele.
3. Wybierz `/poteto-mode` z menu `/` i opisz cel oraz sposób sprawdzenia wyniku.

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

W tym przykładzie agent wybiera playbook [Naprawa błędu](/playbooks/bug-fix). Najpierw odtwarza błąd, potem szuka przyczyny, deleguje implementację i ponownie sprawdza ten sam przypadek.

## Gdzie działa pstack

pstack powstał dla Cursora. Adapter opisany na stronie [pstack w Claude Code](/entry/claude-code) pozwala używać tych samych skilli w Claude Code. Funkcje dostępne tylko w Cursorze, takie jak Cursor Automations, są tam pomijane.

Niektóre polecenia wymieniane przez `poteto-mode` nie należą do pstack: `/deslop`, `control-ui` i `control-cli` znajdują się we wtyczce `cursor-team-kit`.

## Co dalej

- [Jak czytać ten przewodnik](/intro/how-to-read)
- [Architektura czterech warstw](/structure/architecture)
- [Oficjalny przewodnik](/guide/)
