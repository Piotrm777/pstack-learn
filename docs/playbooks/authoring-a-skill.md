---
title: "Tworzenie skilla"
description: "Playbook Authoring a skill z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Tworzenie skilla

<span class="doc-tag">Playbook · <code>authoring-a-skill</code></span>

<GuideBox>

**Po co jest ten playbook.** Pomaga napisać nowy skill lub zmienić istniejący tak, aby zawierał tylko instrukcje wpływające na decyzje agenta.

**Kiedy go użyć.** Gdy agent wielokrotnie wykonuje ten sam proces pracy, którego nie opisuje żaden skill, albo gdy istniejące instrukcje wymagają poprawy.

**Co daje w praktyce.** Agent sprawdza metadane, istnienie plików i powiązania z innymi skillami. Usuwa powtórzenia i odsyła do innych skilli zamiast przepisywać ich treść.

</GuideBox>

## Tłumaczenie

### Authoring or modifying a skill {#authoring-or-modifying-a-skill}

**Ty odpowiadasz za sposób formułowania treści skilla.**

1. Użyj skilla **create-skill** (wbudowanego w Cursor skilla do tworzenia plików SKILL.md).
2. Przeprowadź walidację skilla: metadane na początku pliku (frontmatter) zawierają `name` i `description`, przywoływane pliki istnieją, a odnośniki między skillami prowadzą do właściwych miejsc.
3. Dodaj przypadki testowe, jeśli skill ma charakter strukturalny. Pomiń je, jeśli jest subiektywny.
4. Uruchom **Opening a PR**.

W razie wątpliwości usuń. Zachowaj tylko tekst, który zmienia decyzję. Powiedz, co zrobić, i pomiń uzasadnienie. Wyjaśniaj tylko wtedy, gdy reguła bez uzasadnienia jest niejasna. Dopasuj ton do zakresu. Wskazuj źródła strukturalne (typy, pliki README, konfigurację) zgodnie ze skillem zasady **encode-lessons-in-structure**. Odsyłaj do innych skilli przez ścieżki. Nie powtarzaj ich treści. Proces pracy, na który stale natrafiasz, a który nie został opisany → zaproponuj nowy skill.

**Odpowiedź:** podsumowanie skilla, kluczowe decyzje projektowe, uwagi dotyczące walidacji.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/authoring-a-skill.md</div>

<<< @/sources/skills/poteto-mode/playbooks/authoring-a-skill.md {md}

</details>

Zobacz też: [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure), [Protokół lenistwa](/principles/laziness-protocol).
