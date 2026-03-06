<script setup>
import BonusesHero from "@/components/bonuses/BonusesHero.vue"
import BonusesStats from "@/components/bonuses/BonusesStats.vue"
import BonusesHowEarn from "@/components/bonuses/BonusesHowEarn.vue"
import BonusesLevels from "@/components/bonuses/BonusesLevels.vue"
import BonusesHowSpend from "@/components/bonuses/BonusesHowSpend.vue"
</script>

<template>
  <main class="bonuses-page">
    <BonusesHero />
    <BonusesStats />
    <BonusesHowEarn />
    <BonusesLevels />
    <BonusesHowSpend />
  </main>
</template>

<style scoped>
.bonuses-page {
  color: #e5e7eb;
}
</style>
