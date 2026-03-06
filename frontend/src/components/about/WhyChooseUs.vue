<script setup>
import {
  ShieldCheck,
  BadgeCheck,
  Wallet,
  LayoutGrid,
  Headset,
  Lock,
} from "lucide-vue-next"

const Icons = {
  ShieldCheck,
  BadgeCheck,
  Wallet,
  LayoutGrid,
  Headset,
  Lock,
}

defineProps({
  items: {
    type: Array,
    required: true,
  },
})
</script>

<template>
  <div class="why">
    <h2>Почему выбирают Lazarit</h2>

    <div class="why-grid">
      <div
        v-for="item in items"
        :key="item.title"
        class="why-card"
      >
        <!-- HEADER -->
        <div class="why-head">
          <component
            v-if="Icons[item.icon]"
            :is="Icons[item.icon]"
            class="why-icon"
          />
          <h3>{{ item.title }}</h3>
        </div>

        <p>{{ item.text }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* ======================
   WHY
====================== */
.why {
  margin-top: 64px;
}

.why h2 {
  margin-bottom: 28px;
}

/* ======================
   GRID (НЕ ТРОГАЕМ)
====================== */
.why-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
}

/* ======================
   CARD (размеры те же)
====================== */
.why-card {
  padding: 26px 24px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  transition: transform .25s ease, box-shadow .25s ease;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);
}

.why-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

/* 🌙 DARK */
:root.dark .why-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .why-card:hover {
  box-shadow: 0 18px 40px rgba(0,0,0,0.55);
}

/* ======================
   HEADER (иконка + текст)
====================== */
.why-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.why-icon {
  width: 28px;
  height: 28px;
  color: #2563eb;
  flex-shrink: 0;
}

:root.dark .why-icon {
  color: #3b82f6;
}

.why-head h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
  color: #0f172a;
}

:root.dark .why-head h3 {
  color: #e5e7eb;
}

/* ======================
   TEXT
====================== */
.why-card p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

:root.dark .why-card p {
  color: #cbd5e1;
}

/* ======================
   ADAPTIVE (НЕ ТРОГАЕМ)
====================== */
@media (max-width: 1024px) {
  .why-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .why-grid {
    grid-template-columns: 1fr;
  }
}
</style>
