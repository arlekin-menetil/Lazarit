<script setup>
import LegalHero from "@/components/legal/LegalHero.vue"
import LegalText from "@/components/legal/LegalText.vue"
import LegalAccordion from "@/components/legal/LegalAccordion.vue"
</script>

<template>
  <main class="legal-page">
    <LegalHero />

    <section class="content container">
      <LegalText />
      <LegalAccordion />
    </section>
  </main>
</template>

<style scoped>
.legal-page {
  padding-bottom: 120px;
}

/* УБРАЛИ ОГРАНИЧЕНИЕ ШИРИНЫ */
.content {
  margin: 0 auto;
}
</style>
