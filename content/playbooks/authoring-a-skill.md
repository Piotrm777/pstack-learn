@@pl-guide
**Po co jest ten playbook.** Pomaga napisać nowy skill lub zmienić istniejący tak, aby zawierał tylko instrukcje wpływające na decyzje agenta.

**Kiedy go użyć.** Gdy agent wielokrotnie wykonuje ten sam proces pracy, którego nie opisuje żaden skill, albo gdy istniejące instrukcje wymagają poprawy.

**Co daje w praktyce.** Agent sprawdza metadane, istnienie plików i powiązania z innymi skillami. Usuwa powtórzenia i odsyła do innych skilli zamiast przepisywać ich treść.

@@en-guide
**Purpose.** Helps write a new skill or change an existing one so that it contains only instructions that affect the agent's decisions.

**When to use it.** When an agent repeatedly follows the same workflow that no skill describes, or when existing instructions need correcting.

**What it gives you.** The agent checks metadata, the existence of files, and links to other skills. It removes repetition and points to other skills instead of restating their content.

@@pl
### Authoring or modifying a skill

**Ty odpowiadasz za sposób formułowania treści skilla.**

1. Użyj skilla **create-skill** (wbudowanego w Cursor skilla do tworzenia plików SKILL.md).
2. Przeprowadź walidację skilla: metadane na początku pliku (frontmatter) zawierają `name` i `description`, przywoływane pliki istnieją, a odnośniki między skillami prowadzą do właściwych miejsc.
3. Dodaj przypadki testowe, jeśli skill ma charakter strukturalny. Pomiń je, jeśli jest subiektywny.
4. Uruchom **Opening a PR**.

W razie wątpliwości usuń. Zachowaj tylko tekst, który zmienia decyzję. Powiedz, co zrobić, i pomiń uzasadnienie. Wyjaśniaj tylko wtedy, gdy reguła bez uzasadnienia jest niejasna. Dopasuj ton do zakresu. Wskazuj źródła strukturalne (typy, pliki README, konfigurację) zgodnie ze skillem zasady **encode-lessons-in-structure**. Odsyłaj do innych skilli przez ścieżki. Nie powtarzaj ich treści. Proces pracy, na który stale natrafiasz, a który nie został opisany → zaproponuj nowy skill.

**Odpowiedź:** podsumowanie skilla, kluczowe decyzje projektowe, uwagi dotyczące walidacji.

@@pl-after
Zobacz też: [Zapisuj wnioski w strukturze](site:principles/encode-lessons-in-structure), [Protokół lenistwa](site:principles/laziness-protocol).

@@en-after
See also: [Encode Lessons in Structure](site:principles/encode-lessons-in-structure), [Laziness Protocol](site:principles/laziness-protocol).

