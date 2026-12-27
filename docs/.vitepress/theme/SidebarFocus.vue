<script setup lang="ts">
import { nextTick, onBeforeUnmount, onMounted, watch } from 'vue'
import { useRoute } from 'vitepress'

const route = useRoute()
let timer: ReturnType<typeof setTimeout> | undefined

function reveal() {
  if (window.innerWidth < 960) return
  const sidebar = document.querySelector<HTMLElement>('.VPSidebar')
  const active = sidebar?.querySelector<HTMLElement>('.VPSidebarItem.is-link.is-active > .item > a')
  if (!sidebar || !active) return
  const nav = document.querySelector<HTMLElement>('.VPNav')
  const top = Math.max(sidebar.getBoundingClientRect().top, nav?.getBoundingClientRect().bottom || 0)
  const bottom = sidebar.getBoundingClientRect().bottom
  const link = active.getBoundingClientRect()
  if (!link.height) return
  if (link.top < top + 16 || link.bottom > bottom - 16) {
    sidebar.scrollTop += link.top - top - (bottom - top) / 3
  }
}

async function schedule() {
  await nextTick()
  clearTimeout(timer)
  timer = setTimeout(reveal, 100)
}

onMounted(schedule)
watch(() => route.path, schedule)
onBeforeUnmount(() => clearTimeout(timer))
</script>

<template><span hidden aria-hidden="true"></span></template>
