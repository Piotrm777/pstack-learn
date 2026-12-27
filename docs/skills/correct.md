---
title: "correct"
description: "Skill narzędziowy correct z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# correct

<span class="doc-tag">Skill narzędziowy · <code>correct</code></span>

<GuideBox>

**Po co jest ten skill.** Zmienia repozytorium tak, aby agenci nie mogli powtarzać tych samych błędów. Preferuje zmiany architektury i typów przed automatycznymi kontrolami, testami i dokumentacją.

**Kiedy go użyć.** Za każdym razem, gdy poprawiasz agenta, zwłaszcza jeśli ten sam błąd wystąpił już co najmniej dwa razy. Wywołaj go poleceniem `/correct`.

**Co daje w praktyce.** Najczęstsze klasy błędów zostają usunięte w osobnych commitach, a każda nowa kontrola ma dowód, że wykrywa rzeczywisty błąd z przeszłości.

</GuideBox>

## Tłumaczenie

**Opis:** Znajdź błędy, które agenci stale powtarzają w tym repozytorium, i uniemożliw każdy z nich. Najpierw spróbuj architektury, potem typów, następnie reguły lintowania, której komunikat błędu wskazuje poprawkę, potem testu, a dokumentację napisz na końcu. Udowodnij, że każda kontrola kończy się niepowodzeniem na rzeczywistym błędzie z przeszłości. Powtarzaj to za każdym razem, gdy operator cię poprawi. Używaj dla `/correct`.

Operator stale poprawia agentów w tym repozytorium z powodu tych samych błędów. Zmień repozytorium tak, aby następny agent nie mógł ich popełnić.

Załóż, że każdy współtwórca jest agentem, który widzi tylko otwarte przez siebie pliki, kopiuje najbliższy przykład i wybiera najkrótszą drogę prowadzącą do kodu, który się kompiluje. Zaprojektuj repozytorium tak, aby zmiana, która wygląda na poprawną z perspektywy jednego pliku, była poprawna dla całego repozytorium.

### Znajdź klasy błędów {#find-the-mistake-classes}

Najpierw przeczytaj ostatnie commity, wycofania zmian, komentarze z przeglądów, pliki z instrukcjami dla agentów i komentarze wyjaśniające obejścia problemów. Pogrupuj błędy w klasy. Klasa się liczy, gdy wystąpiła dwukrotnie.

### Napraw każdą klasę na najwyższym działającym poziomie {#fix-each-class-at-the-highest-level-that-works}

1. **Wyeliminuj ją za pomocą architektury.** Przypisz każdemu elementowi stanu jednego właściciela, a każdemu zadaniu jeden obsługiwany sposób wykonania. Ukryj wewnętrzne elementy, aby błędny import kończył się niepowodzeniem. Zastąp listy synchronizowane ręcznie jednym źródłem prawdy. Usuń stare sposoby działania i martwy kod, który agent mógłby skopiować.
2. **Wymuś ją za pomocą typów, aby nie dało się zapisać nieprawidłowego stanu.** Jeśli błędny kod nadal się kompiluje, dodaj regułę lintowania lub kontrolę CI, której komunikat błędu wskazuje plik, typ lub funkcję, których należy użyć zamiast tego. Jeśli wzorzec jest już powszechny, kontrola ma kończyć się niepowodzeniem tylko wtedy, gdy zmiana dodaje kolejne jego wystąpienia.
3. **Testuj zachowanie.** Napraw lub usuń każdy test, który nadal przechodzi, gdy sprawdzane przez niego zachowanie przestaje działać, albo który kończy się niepowodzeniem, gdy zmieniają się tylko wewnętrzne elementy.
4. **Dokumentację lub reguły dla agentów napisz na końcu, tylko dla decyzji wymagających oceny.** Pominięcie ich przez agenta nie powoduje żadnego niepowodzenia.

### Napraw i udowodnij {#fix-and-prove}

Następnie napraw teraz najczęstsze klasy, po jednym commicie na każdą. Udowodnij, że każda nowa kontrola kończy się niepowodzeniem na rzeczywistym błędzie z przeszłości. Uruchamiaj to samo polecenie lokalnie i w CI. Wyjątki zapisuj w wierszu naruszającym regułę, podając powód, datę wygaśnięcia i zatwierdzenie przez człowieka.

### Utrzymuj tabelę reguł {#keep-the-rule-table}

Na koniec utrzymuj w pliku z instrukcjami dla agentów tabelę, która przypisuje każdej regule mechanizm wymuszający jej przestrzeganie. Gdy operator cię poprawi, napraw błąd i dodaj regułę. Jeśli reguła już istniała i nic nie wymusza jej przestrzegania, jest to powtórzenie błędu, więc w tej samej zmianie napraw go na najwyższym poziomie. Usuń regułę, gdy odpowiadający jej błąd nie może już wystąpić.

**Odpowiedź:** każda klasa wraz z dowodami, wybrany poziom oraz wyjaśnienie, dlaczego wyższy poziom nie zadziałał.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/correct/SKILL.md</div>

<<< @/sources/skills/correct/SKILL.md {md}

</details>
