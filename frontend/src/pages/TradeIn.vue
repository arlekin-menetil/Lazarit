<script setup>
import TradeInHero from "@/components/tradein/TradeInHero.vue"
import TradeInSteps from "@/components/tradein/TradeInSteps.vue"
import TradeInCalculator from "@/components/tradein/TradeInCalculator.vue"
import TradeInBenefits from "@/components/tradein/TradeInBenefits.vue"
import TradeInFAQ from "@/components/tradein/TradeInFAQ.vue"
</script>

<template>
  <main class="tradein-page">
    <TradeInHero />
    <TradeInSteps />
    <TradeInCalculator />
    <TradeInBenefits />
    <TradeInFAQ />
  </main>
</template>

<style scoped>
.tradein-page {
  color: #e5e7eb;
}
</style>
