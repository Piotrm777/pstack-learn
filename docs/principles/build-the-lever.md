---
title: "Zbuduj narzędzie"
description: "Zasada Build the Lever z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Zbuduj narzędzie

<span class="doc-tag">Zasada · <code>principle-build-the-lever</code></span>

<GuideBox>

**Po co jest ta zasada.** Zamienia ręczną pracę w małe narzędzie, które wykonuje zadanie albo sprawdza jego wynik. Recenzent może uruchomić to narzędzie ponownie.

**Kiedy jej użyć.** Przy każdej nietrywialnej edycji, migracji, analizie lub kontroli, nawet jeśli zadanie występuje tylko raz.

**Co daje w praktyce.** Aby zmienić sposób wywoływania API, agent najpierw ręcznie poprawia jeden plik. Potem pisze skrypt, sprawdza go na tym samym pliku i dopiero wtedy przetwarza pozostałe.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj do każdej nietrywialnej pracy, nie tylko do pracy masowej: edycji, migracji, analiz, kontroli. Zbuduj narzędzie, które wykona tę pracę lub udowodni jej poprawność (codemod, skrypt, generator albo skill, według którego postępują twoje subagenty), zamiast pracować ręcznie. Narzędzie jest artefaktem, który recenzent może uruchomić ponownie.

### Build the Lever — zbuduj narzędzie {#build-the-lever}

Gdy praca nie jest trywialna, zbuduj narzędzie, które ją wykona (codemod, czyli skrypt automatycznie przekształcający kod, skrypt, generator lub kontrolę możliwą do ponownego uruchomienia), zamiast robić to ręcznie. Kryterium jest trywialność, a nie powtarzalność. Pomijaj narzędzie tylko przy kilku oczywistych edycjach.

- Pierwszą część wykonaj ręcznie, następnie zbuduj narzędzie i udowodnij jego działanie, uruchamiając je ponownie na tej części. Spraw, aby ponowne uruchamianie było bezpieczne.
- Deterministyczne narzędzie jest lepsze niż rozdzielenie pracy między agentów. Gdy jednak rozdzielasz pracę, zapisz sposób wykonania, kontrakt weryfikacji i ograniczenia jako jeden skill, który wykonawcy czytają i którego nie mogą edytować.
- Zastosowanie tej zasady daje w wyniku plik. Brak skryptu, codemodu, generatora lub skilla dla wykonawców w diffie oznacza, że jej nie zastosowałeś. Zatwierdź go commitem, gdy praca będzie trwała dłużej niż sesja.
- Zbuduj najmniejszy skrypt, który wykonuje zadanie lub udowadnia jego poprawność, nigdy framework.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-build-the-lever/SKILL.md</div>

<<< @/sources/skills/principle-build-the-lever/SKILL.md {md}

</details>

Zobacz też: [Twórz operacje idempotentne](/principles/make-operations-idempotent), [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure).
