---
title: "Przebieg zadania w dziesięciu krokach"
description: "Przebieg zadania w dziesięciu krokach"
---

# Przebieg zadania w dziesięciu krokach

<GuideBox>

**Po co jest.** Pokazuje na jednym przykładzie, jak zadanie przechodzi od `/poteto-mode` przez playbook, skille i zasady do zweryfikowanego PR.

**Kiedy użyć.** Gdy znasz już poszczególne elementy pstack i chcesz zobaczyć, jak współpracują podczas rzeczywistej pracy.

**Co daje w praktyce.** Na każdym etapie wiesz, co robi agent, który plik określa jego działanie i jaki dowód kończy dany etap.

</GuideBox>

## Przykładowe zadanie

Użytkownik wysyła prompt:

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

Poniższe dziesięć kroków łączy instrukcje [`poteto-mode`](/entry/poteto-mode) z playbookiem [Naprawa błędu](/playbooks/bug-fix). Inne playbooki mają inną kolejność, ale większość kończy się weryfikacją i otwarciem PR.

<FlowDiagram name="lifecycle" />

## Przebieg

| Krok | Co robi agent | Źródło instrukcji | Wynik |
|---|---|---|---|
| 1 | Odbiera zadanie. Użytkownik wybiera `/poteto-mode` z menu `/` przed wpisaniem treści. | `poteto-mode/SKILL.md` | Skill dołączony do wiadomości. |
| 2 | Powtarza cel użytkownika i najmniejszą zmianę, która go spełnia. Czyta indeks zasad. | Sekcje Non-negotiables i Principles | Jasno określony cel, od którego zaczynają się instrukcje dla subagentów, PR i raport. |
| 3 | Wybiera playbook Bug fix i kopiuje jego kroki do listy zadań. | `playbooks/bug-fix.md` | Lista kroków widoczna dla użytkownika. |
| 4 | Sam odtwarza błąd w odpowiednim interfejsie. | Bug fix, krok 1 | Zapisany przebieg zakończony błędem. |
| 5 | Formułuje hipotezy i wyklucza je za pomocą dowodów z działania programu. Sprawdza historię przez `why`. | Bug fix, krok 2; [Fix Root Causes](/principles/fix-root-causes) | Potwierdzona przyczyna źródłowa. |
| 6 | Planuje poprawkę. Jeśli poprawka przekracza granicę funkcji, używa `architect`. | Bug fix, krok 3 | Określony zakres poprawki. |
| 7 | Deleguje implementację nowemu `poteto-agent`. Subagent najpierw czyta `worker.md` i `poteto-mode`. | [`poteto-agent`](/agents/poteto-agent), [`worker.md`](/agents/worker) | Zmiana w kodzie, której diff przegląda agent prowadzący. |
| 8 | Ponownie sprawdza ten sam przypadek w tym samym interfejsie. | Bug fix, krok 4; Prove It Works | Dowód, że błąd już nie występuje. |
| 9 | Układa commity: najpierw test zakończony niepowodzeniem, potem poprawka. Przed commitem czyści kod, a przed przeglądem komentarze. | Bug fix, krok 5; `tdd`, `/deslop`, `no-comments` | Uporządkowana historia zmian. |
| 10 | Otwiera PR i odpowiada użytkownikowi, podając przyczynę, poprawkę i wyniki weryfikacji. | Opening a PR | Gotowy do przeglądu PR i raport. |

## Gdzie praca może się zatrzymać

- **Nie da się odtworzyć błędu.** Agent próbuje odtworzyć czynnik wyzwalający, zawęzić warunki lub dodać instrumentację. Zwraca się do użytkownika dopiero po wykorzystaniu dostępnych możliwości.
- **Dowody obalają hipotezę.** Agent wycofuje zmiany wynikające z tej hipotezy.
- **Wynik weryfikacji jest nierozstrzygający.** Nie oznacza to zaliczenia. Agent zgłasza taki wynik.
- **Działanie jest nieodwracalne.** Agent zatrzymuje się przed wdrożeniem, usunięciem danych, wymuszonym wypchnięciem zmian do współdzielonej gałęzi lub wysłaniem wiadomości do klienta.
- **Użytkownik rozpoczyna inne zadanie.** Zwrot „new task” powoduje ponowne wybranie playbooka.

## Co dzieje się po otwarciu PR

Otwarcie PR nie oznacza scalenia. Playbook Babysit doprowadza PR do gotowości do scalenia, rozwiązując konflikty i obsługując komentarze, w tym [komentarze Bugbota](/entry/bugbot-triage). Playbook Shipping zleca niezależną weryfikację i dopiero wtedy scala zmiany. Więcej informacji zawiera rozdział [Weryfikacja i dostarczanie zmian](/guide/06-verify-and-ship).
