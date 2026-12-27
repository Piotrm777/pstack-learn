<script setup lang="ts">
import { useData } from 'vitepress'
const { lang } = useData()
</script>

<template>
  <aside class="guide-box">
    <div class="guide-box__title">{{ lang === 'en-US' ? 'Overview' : 'Omówienie' }}</div>
    <slot />
  </aside>
</template>
