<script setup>
import OfferHero from "@/components/public-offer/OfferHero.vue"
import OfferInfoBox from "@/components/public-offer/OfferInfoBox.vue"
import OfferAccordion from "@/components/public-offer/OfferAccordion.vue"
import OfferNote from "@/components/public-offer/OfferNote.vue"
</script>

<template>
  <OfferHero />
  <main class="offer-page">
    <OfferInfoBox />
    <OfferAccordion />
    <OfferNote />
  </main>
</template>

<style scoped>
.offer-page {
  max-width: 1280px;
  margin: 0 auto;
  padding: 24px;
}
</style>
