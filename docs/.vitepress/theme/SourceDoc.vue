<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'
import bugfix from '../../sources/bug-fix.md?raw'
import rootCauses from '../../sources/fix-root-causes.md?raw'

const props = defineProps<{ name: 'bug-fix' | 'fix-root-causes' }>()
const { lang } = useData()
const sources = {
  'bug-fix': { text: bugfix, path: 'skills/poteto-mode/playbooks/bug-fix.md' },
  'fix-root-causes': { text: rootCauses, path: 'skills/principle-fix-root-causes/SKILL.md' }
}
const source = computed(() => sources[props.name])
</script>

<template>
  <details v-if="lang !== 'en-US'" class="source-doc">
    <summary>
      <span>Oryginał angielski — pstack 0.15.51</span>
      <span class="source-doc__toggle" aria-hidden="true"></span>
    </summary>
    <div class="source-doc__body">
      <div class="source-doc__path">{{ source.path }}</div>
      <pre lang="en" tabindex="0"><code>{{ source.text }}</code></pre>
    </div>
  </details>
  <details v-else class="source-doc">
    <summary>
      <span>Raw source file — pstack 0.15.51</span>
      <span class="source-doc__toggle" aria-hidden="true"></span>
    </summary>
    <div class="source-doc__body">
      <div class="source-doc__path">{{ source.path }}</div>
      <pre lang="en" tabindex="0"><code>{{ source.text }}</code></pre>
    </div>
  </details>
</template>
