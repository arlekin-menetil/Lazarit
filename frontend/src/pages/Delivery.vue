<script setup>
import DeliveryHero from "@/components/delivery/DeliveryHero.vue"
import DeliveryMethods from "@/components/delivery/DeliveryMethods.vue"
import DeliveryZones from "@/components/delivery/DeliveryZones.vue"
import DeliveryConditions from "@/components/delivery/DeliveryConditions.vue"
import DeliveryFAQ from "@/components/delivery/DeliveryFAQ.vue"
</script>

<template>
  <section>
    <DeliveryHero />

    <div class="max-w-7xl mx-auto px-4 space-y-16 py-12">
      <DeliveryMethods />
      <DeliveryZones />
      <DeliveryConditions />
      <DeliveryFAQ />
    </div>
  </section>
</template>
