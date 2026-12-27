---
title: "Bezpieczne wstrzymanie pracy"
description: "Playbook Pause safely z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Bezpieczne wstrzymanie pracy

<span class="doc-tag">Playbook · <code>pause-safely</code></span>

<GuideBox>

**Po co jest ten playbook.** Zatrzymuje pracę agenta w bezpiecznym miejscu i zapisuje wszystko, czego potrzebuje inny agent, aby ją wznowić bez wcześniejszego kontekstu.

**Kiedy go użyć.** Tylko wtedy, gdy wyraźnie poprosisz o wstrzymanie pracy. Nie działa, gdy każesz agentowi kontynuować.

**Co daje w praktyce.** Agent kończy bieżący krok albo się z niego wycofuje, zapisuje niezatwierdzone zmiany w jednym commicie i tworzy notatkę z dalszymi krokami. Samo wstrzymanie nie powoduje otwarcia nowego PR ani wypchnięcia zmian.

</GuideBox>

## Tłumaczenie

### Pause safely {#pause-safely}

**Ty odpowiadasz za czyste zatrzymanie pracy. Zostaw punkt kontrolny, od którego agent zaczynający bez kontekstu może wznowić pracę.** Stosuj wyłącznie na wyraźne polecenie. Przy poleceniach „keep going”, „going to bed, keep going” lub „don't stop” nie wstrzymuj pracy.

1. Zatrzymaj się na bezpiecznej granicy. Zakończ bieżący niepodzielny krok albo się z niego wycofaj. Nie zaczynaj niczego nowego i anuluj wszystkie zagnieżdżone subagenty.
2. Nie podejmuj żadnych nieodwracalnych działań w celu wstrzymania pracy. Nie twórz PR i nie wypychaj zmian, chyba że już wcześniej je utworzyłeś lub wypchnąłeś.
3. Zabezpiecz pracę trwale. Zatwierdź niezapisane w commitach edycje jako jeden czytelny commit `wip:` na bieżącej gałęzi, aby nic nie zginęło. Jeśli drzewo plików jest w stanie błędnym, napisz o tym w jednej linii w treści commita.
4. Zapisz notatkę do wznowienia poza kontekstem rozmowy. Uwzględnij intencję, to, co robiłeś, postęp i to, co zweryfikowano, bieżący stan, następne kroki, kluczowe pliki i pułapki. Gdy powodem jest kompresja kontekstu, zapisz notatkę do pliku takiego jak `/tmp/<slug>-resume.md`. Jeśli istnieje zapis z show-me-your-work, wskaż go zamiast go powielać.

**Odpowiedź:** w którym miejscu pętli jesteś, co znajduje się na dysku, a co nadal tylko w twoim kontekście (ścieżki, bez wklejania diffów), jakie commity zrobiłeś i czy drzewo plików jest czyste oraz jakie będzie pierwsze działanie po wznowieniu. To wstrzymanie pracy, a nie raport końcowy.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/pause-safely.md</div>

<<< @/sources/skills/poteto-mode/playbooks/pause-safely.md {md}

</details>

Zobacz też: [Wznowienie sesji](/playbooks/session-pickup), [Praca autonomiczna](/playbooks/autonomous-run).
