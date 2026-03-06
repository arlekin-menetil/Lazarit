<script setup>
import CreditHero from "@/components/credit/CreditHero.vue"
import CreditBenefits from "@/components/credit/CreditBenefits.vue"
import CreditTabs from "@/components/credit/CreditTabs.vue"
import CreditSteps from "@/components/credit/CreditSteps.vue"
import CreditBanks from "@/components/credit/CreditBanks.vue"
</script>

<template>
  <section class="credit-page">
    <CreditHero />
    <CreditBenefits />
    <CreditTabs />
    <CreditSteps />
    <CreditBanks />
  </section>
</template>

<style scoped>
.credit-page {
  padding-bottom: 120px;
}
</style>
