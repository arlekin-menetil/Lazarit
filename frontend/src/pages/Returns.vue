<template>
  <ReturnsHero />
  <main class="max-w-7xl mx-auto px-4 pb-24">
    <ReturnsSteps />
    <ReturnsConditions />
    <ReturnsDeliveryTable />
    <ReturnsVip />
    <ReturnsContacts v-model:open="feedbackOpen" />
  </main>
</template>

<script setup>
import ReturnsHero from "@/components/returns/ReturnsHero.vue"
import ReturnsSteps from "@/components/returns/ReturnsSteps.vue"
import ReturnsConditions from "@/components/returns/ReturnsConditions.vue"
import ReturnsDeliveryTable from "@/components/returns/ReturnsDeliveryTable.vue"
import ReturnsContacts from "@/components/returns/ReturnsContacts.vue"
import ReturnsVip from "@/components/returns/ReturnsVip.vue"
</script>
