<script setup>
import {
  Smartphone,
  CreditCard,
  Crown
} from "lucide-vue-next"

const cards = [
  {
    title: "Электронная",
    icon: Smartphone,
    text: "Цифровая карта с мгновенным доступом после оплаты. Не требует доставки и подходит для онлайн-покупок и сервисов."
  },
  {
    title: "Классическая",
    icon: CreditCard,
    text: "Физическая карта с доставкой. Изготавливается в течение 2–5 рабочих дней и подходит для повседневного использования."
  },
  {
    title: "Платиновая",
    icon: Crown,
    text: "Премиальная карта с расширенными возможностями, повышенными лимитами и приоритетной поддержкой."
  }
]
</script>

<template>
  <div class="cards">
    <h2>Типы карт</h2>

    <div class="cards-grid">
      <div
        v-for="item in cards"
        :key="item.title"
        class="cards-card"
      >
        <!-- HEADER -->
        <div class="cards-head">
          <component
            :is="item.icon"
            class="cards-icon"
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
   SECTION
====================== */
.cards {
  margin-top: 64px;
}

.cards h2 {
  margin-bottom: 28px;
}

/* ======================
   GRID — 1:1 why-grid
====================== */
.cards-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
}

/* ======================
   CARD — 1:1 why-card
====================== */
.cards-card {
  padding: 26px 24px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  transition: transform .25s ease, box-shadow .25s ease;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);
}

.cards-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

/* 🌙 DARK */
:root.dark .cards-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .cards-card:hover {
  box-shadow: 0 18px 40px rgba(0,0,0,0.55);
}

/* ======================
   HEADER — 1:1 why-head
====================== */
.cards-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.cards-icon {
  width: 28px;
  height: 28px;
  color: #2563eb;
  flex-shrink: 0;
}

:root.dark .cards-icon {
  color: #3b82f6;
}

.cards-head h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
  color: #0f172a;
}

:root.dark .cards-head h3 {
  color: #e5e7eb;
}

/* ======================
   TEXT — 1:1
====================== */
.cards-card p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

:root.dark .cards-card p {
  color: #cbd5e1;
}

/* ======================
   ADAPTIVE — 1:1
====================== */
@media (max-width: 1024px) {
  .cards-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .cards-grid {
    grid-template-columns: 1fr;
  }
}
</style>