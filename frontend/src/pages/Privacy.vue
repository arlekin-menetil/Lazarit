<script setup>
import PrivacyHeader from "@/components/privacy/PrivacyHeader.vue"
import PrivacyIntro from "@/components/privacy/PrivacyIntro.vue"
import PrivacyAccordion from "@/components/privacy/PrivacyAccordion.vue"
import PrivacyNotice from "@/components/privacy/PrivacyNotice.vue"
</script>

<template>
  <main class="privacy-page">
    <PrivacyHeader />
    <PrivacyIntro />
    <PrivacyAccordion />
    <PrivacyNotice />
  </main>
</template>

<style scoped>
.privacy-page {
  color: #e5e7eb;
}
</style>
