<script setup>
import GuaranteeHero from "@/components/guarantee/GuaranteeHero.vue"
import GuaranteeInfo from "@/components/guarantee/GuaranteeInfo.vue"
import GuaranteeSeller from "@/components/guarantee/GuaranteeSeller.vue"
import GuaranteeExceptions from "@/components/guarantee/GuaranteeExceptions.vue"
import GuaranteeFooterNote from "@/components/guarantee/GuaranteeFooterNote.vue"
</script>

<template>
  <main class="guarantee-page">
    <GuaranteeHero />
    <GuaranteeInfo />
    <GuaranteeSeller />
    <GuaranteeExceptions />
    <GuaranteeFooterNote />
  </main>
</template>

<style scoped>
.guarantee-page {
  color: #0f172a;
}

:root.dark .guarantee-page {
  color: #e5e7eb;
}
</style>
