---
title: "Wznowienie sesji"
description: "Playbook Session pickup z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Wznowienie sesji

<span class="doc-tag">Playbook · <code>session-pickup</code></span>

<GuideBox>

**Po co jest ten playbook.** Pozwala nowemu agentowi przejąć wcześniej rozpoczętą pracę na podstawie zapisanych śladów. Agent korzysta z poprzednich ustaleń zamiast zaczynać od nowa.

**Kiedy go użyć.** Gdy wracasz do przerwanego zadania, chcesz kontynuować pracę innego agenta albo przeanalizować nieudane uruchomienie.

**Co daje w praktyce.** Agent odczytuje wcześniejszą rozmowę i stan Git, oddziela wykonane zadania od pozostałych i przekazuje resztę do odpowiedniego playbooka. Odziedziczone twierdzenia sprawdza na rzeczywistym wyniku.

</GuideBox>

## Tłumaczenie

### Session pickup {#session-pickup}

**Ty odpowiadasz za punkt wznowienia. Przeczytaj ślady poprzedniej pracy, nie wykonuj jej ponownie.**

1. Znajdź ślady poprzedniej pracy. Może to być lokalna transkrypcja w katalogu `agent-transcripts/` aktywnego obszaru roboczego (prompt systemowy podaje tę ścieżkę. Nie wyszukuj plików wzorcem w `~/.cursor/projects/*/`, ponieważ przekracza to granice obszarów roboczych i odczytuje prywatne czaty z niepowiązanych projektów), adres URL agenta w chmurze albo wypchnięta gałąź. Najpierw przeczytaj przegląd metadanych i ostatnie wiadomości, a następnie przejrzyj wcześniejszą część w poszukiwaniu momentów podejmowania decyzji. Długą transkrypcję przeanalizuj za pomocą subagenta, a w głównym wątku zachowaj skróconą oś czasu (skill **principle-guard-the-context-window**). Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
2. Odtwórz stan pracy. Gałąź i worktree (osobny katalog roboczy Git), to, co już wprowadzono (`git log`, `git diff` względem bazy), otwarte zadania i podjęte decyzje. Ślady poprzedniej pracy są miarodajnymi danymi wejściowymi. Nie ulegaj skłonności do wyprowadzania ich od nowa.
3. Porównaj pracę wykonaną z pozostałą. Zestaw to, co dostarczono, z tym, co zaplanowano, wskaż punkt wznowienia i nie uruchamiaj ponownie poprzedniego sposobu odtworzenia błędu ani nie wykonuj ponownie ukończonej pracy. Przejście w stylu „zweryfikuję wszystko od zera” oznacza, że traktujesz ślady poprzedniej pracy jako niewiarygodne, choć są miarodajne.
4. Skieruj pozostałą pracę do odpowiedniego playbooka i wybierz werdykt: kontynuuj wykonywanie, dostarcz gotową rekomendację, zatwierdź lub zmień wcześniejszy wniosek albo przeprowadź analizę nieudanego uruchomienia. Playbook wznawiania sesji kończy się tutaj. Za resztę odpowiada playbook, do którego skierowano pracę.
5. Zweryfikuj odziedziczone twierdzenia względem pierwotnego celu na rzeczywistym artefakcie (skill **principle-prove-it-works**). Wcześniejsza deklaracja poprzedniego agenta o powodzeniu nie jest dowodem.

**Odpowiedź:** gdzie zatrzymał się poprzedni agent, co przejąłeś, a co wykonałeś ponownie (najlepiej nic), punkt wznowienia i wynik.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/session-pickup.md</div>

<<< @/sources/skills/poteto-mode/playbooks/session-pickup.md {md}

</details>

Zobacz też: [Bezpieczne wstrzymanie pracy](/playbooks/pause-safely), [Udowodnij, że działa](/principles/prove-it-works), [Chroń okno kontekstu](/principles/guard-the-context-window).
