<script setup lang="ts">
import { useData } from 'vitepress'
const { lang } = useData()
</script>

<template>
  <div class="doc-note">
    <p>
      <strong>{{ lang === 'en-US' ? 'Preview version.' : 'Wersja poglądowa.' }}</strong>{{ ' ' }}
      {{ lang === 'en-US'
        ? 'The introduction, structure, entry points, agents, official guide, and Benny automation are available. The remaining playbooks, principles, and tool skills will be added in the next stages.'
        : 'Dostępne są wprowadzenie, opis struktury, punkty wejścia, agenci, oficjalny przewodnik i automatyzacja Benny. Pozostałe playbooki, zasady i skille narzędziowe zostaną dodane w kolejnych etapach.' }}
    </p>
    <p>
      {{ lang === 'en-US'
        ? 'Original pstack 0.15.51 © 2026 Lauren Tan, MIT license.'
        : 'Oryginalny pstack 0.15.51 © 2026 Lauren Tan, licencja MIT.' }}
    </p>
  </div>
</template>
