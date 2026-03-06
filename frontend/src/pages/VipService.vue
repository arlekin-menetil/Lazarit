<script setup>
import VipHero from "@/components/vip/VipHero.vue"
import VipHowWorks from "@/components/vip/VipHowWorks.vue"
import VipPriceTable from "@/components/vip/VipPriceTable.vue"
import VipFaq from "@/components/vip/VipFaq.vue"
</script>

<template>
  <main class="vip-page">
    <VipHero />
    <VipHowWorks />
    <VipPriceTable />
    <VipFaq />
  </main>
</template>

<style scoped>
.vip-page {
  color: #e5e7eb;
}
</style>
