<script setup>
import SupportHero from "@/components/support/SupportHero.vue"
import SupportInfo from "@/components/support/SupportInfo.vue"
import SupportActions from "@/components/support/SupportActions.vue"
import SupportFAQ from "@/components/support/SupportFAQ.vue"
</script>

<template>
  <section>
    <SupportHero />

    <div class="max-w-7xl mx-auto px-4 space-y-16 py-12">
      <SupportInfo />
      <SupportActions />
      <SupportFAQ />
    </div>
  </section>
</template>
