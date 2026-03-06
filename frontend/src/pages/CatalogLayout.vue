<script setup>
import { useRoute } from "vue-router"
const route = useRoute()
</script>

<template>
  <section class="catalog-layout">
    <router-view :key="route.fullPath" />
  </section>
</template>

<style scoped>
.catalog-layout {
  padding: 24px 16px 96px;
}
</style>
