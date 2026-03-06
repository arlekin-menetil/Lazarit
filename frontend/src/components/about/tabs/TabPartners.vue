<script setup>
defineProps({
  partners: {
    type: Object,
    required: true,
  },
})
</script>

<template>
  <section class="about-section partners-section">
    <h2>{{ partners.title }}</h2>

    <p
      v-for="(p, i) in partners.intro"
      :key="i"
      class="partners-intro"
    >
      {{ p }}
    </p>

    <div class="partners-grid">
      <div
        v-for="partner in partners.list"
        :key="partner.name"
        class="partner-card"
      >
        <span class="partner-name">{{ partner.name }}</span>
        <span class="partner-desc">{{ partner.description }}</span>
      </div>
    </div>

    <p class="partners-footer">
      {{ partners.footer }}
    </p>
  </section>
</template>

<style scoped>
/* ======================
   SECTION
====================== */
.partners-section {
  margin-top: 0;
}

.partners-section h2 {
  margin-top: 30px;
  margin-bottom: 14px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

/* ======================
   TEXT
====================== */
.partners-intro {
  max-width: 820px;
  margin-bottom: 16px;
  line-height: 1.65;
  color: #334155;
}

.partners-footer {
  max-width: 820px;
  margin-top: 28px;
  font-size: 14px;
  line-height: 1.65;
  color: #64748b;
}

/* ======================
   GRID
====================== */
.partners-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 22px;
  margin-top: 28px;
}

/* ======================
   CARD — КАК RETURNS / APPROACH
====================== */
.partner-card {
  padding: 18px 22px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.06);
  transition: transform 0.25s ease, box-shadow 0.25s ease;

  display: flex;
  flex-direction: column;
  gap: 6px;
}

.partner-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0, 0, 0, 0.12);
}

/* ======================
   NAME / DESC
====================== */
.partner-name {
  font-size: 16px;
  font-weight: 600;
  line-height: 1.3;
  color: #0f172a;
}

.partner-desc {
  font-size: 13px;
  line-height: 1.45;
  color: #475569;
}

/* ======================
   DARK MODE
====================== */
:root.dark .partners-section h2 {
  color: #e5e7eb;
}

:root.dark .partners-intro {
  color: #cbd5e1;
}

:root.dark .partners-footer {
  color: #94a3b8;
}

:root.dark .partner-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0, 0, 0, 0.45);
}

:root.dark .partner-card:hover {
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.55);
}

:root.dark .partner-name {
  color: #e5e7eb;
}

:root.dark .partner-desc {
  color: #cbd5e1;
}
</style>
