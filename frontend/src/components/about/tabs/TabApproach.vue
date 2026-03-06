<script setup>
import {
  PackageSearch,
  Truck,
  CheckCircle,
  Shield,
  TrendingUp,
  Users,
  Briefcase,
  HeartHandshake,
} from "lucide-vue-next"

defineProps({
  approach: {
    type: Object,
    required: true,
  },
})

/* 🔥 ЛОКАЛЬНАЯ КАРТА ИКОНОК */
const iconMap = {
  PackageSearch,
  Truck,
  CheckCircle,
  Shield,
  TrendingUp,
  Users,
  Briefcase,
  HeartHandshake,
}
</script>

<template>
  <section class="about-section">
    <h2>{{ approach.title }}</h2>
    <p>{{ approach.description }}</p>

    <div class="approach-grid">
      <div
        v-for="item in approach.items"
        :key="item.title"
        class="approach-item"
      >
        <div class="approach-head">
          <component
            :is="iconMap[item.icon]"
            class="approach-icon"
          />
          <h3>{{ item.title }}</h3>
        </div>

        <p>{{ item.text }}</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   SECTION
====================== */
.about-section h2 {
  margin-top: 30px;
  margin-bottom: 14px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

.about-section > p {
  max-width: 760px;
  line-height: 1.65;
  color: #334155;
}

/* ======================
   GRID
====================== */
.approach-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 26px;
  margin-top: 28px;
}

/* ======================
   CARD — КАК RETURNS-STEPS
====================== */
.approach-item {
  padding: 26px 24px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.06);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.approach-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0, 0, 0, 0.12);
}

/* ======================
   HEADER
====================== */
.approach-head {
  display: flex;
  gap: 12px;
  align-items: center;
  margin-bottom: 10px;
}

.approach-icon {
  width: 22px;
  height: 22px;
  color: #2563eb;
  flex-shrink: 0;
}

.approach-item h3 {
  font-size: 16px;
  margin: 0;
  color: #0f172a;
}

/* ======================
   TEXT
====================== */
.approach-item p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

/* ======================
   DARK MODE — КАК RETURNS-STEPS
====================== */
:root.dark .about-section h2 {
  color: #e5e7eb;
}

:root.dark .about-section > p {
  color: #cbd5e1;
}

:root.dark .approach-item {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0, 0, 0, 0.45);
}

:root.dark .approach-item:hover {
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.55);
}

:root.dark .approach-item h3 {
  color: #e5e7eb;
}

:root.dark .approach-item p {
  color: #cbd5e1;
}

:root.dark .approach-icon {
  color: #3b82f6;
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 640px) {
  .approach-grid {
    grid-template-columns: 1fr;
  }
}
</style>
