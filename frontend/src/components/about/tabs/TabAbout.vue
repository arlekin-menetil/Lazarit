<script setup>
import WhyChooseUs from "@/components/about/WhyChooseUs.vue"

defineProps({
  about: {
    type: Object,
    required: true,
  },
})
</script>

<template>
  <section class="about-section">
    <h2>{{ about.title }}</h2>

    <p
      v-for="(p, i) in about.description"
      :key="i"
    >
      {{ p }}
    </p>

    <WhyChooseUs :items="about.why" />
  </section>
</template>

<style scoped>
/* ======================
   CONTENT (LIGHT MODE)
====================== */
.about-section h2 {
  margin-top: 30px;
  margin-bottom: 14px;
  letter-spacing: -0.01em;
  color: #0f172a;          /* ✅ тёмный заголовок */
}

.about-section p {
  max-width: 1200px;
  line-height: 1.65;
  margin-bottom: 15px;
  color: #334155;          /* ✅ читаемый текст */
}

/* ======================
   DARK MODE
====================== */
:root.dark .about-section h2 {
  color: #e5e7eb;
}

:root.dark .about-section p {
  color: #cbd5e1;
}
</style>
