<script setup lang="ts">
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'

const { page, lang } = useData()
const en = computed(() => lang.value === 'en-US')
const paths = computed(() => {
  let p = page.value.relativePath.replace(/^en\//, '')
  p = p.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '')
  return { pl: withBase('/' + p), en: withBase('/en/' + p) }
})
</script>

<template>
  <nav class="lang-switch" :aria-label="en ? 'Language' : 'Język'">
    <a :href="paths.pl" hreflang="pl-PL" lang="pl-PL" :aria-current="!en ? 'true' : undefined" title="Polski">PL</a>
    <a :href="paths.en" hreflang="en-US" lang="en-US" :aria-current="en ? 'true' : undefined" title="English">EN</a>
  </nav>
</template>
