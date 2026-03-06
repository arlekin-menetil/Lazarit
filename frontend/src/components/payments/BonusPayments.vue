<script setup>
import {
  Gift,
  CreditCard,
  Star
} from "lucide-vue-next"

import { useAuthModalStore } from "@/stores/authModal"

/* ================= AUTH MODAL ================= */
const authModal = useAuthModalStore()

/* ================= DATA ================= */
const bonuses = [
  {
    icon: Gift,
    title: "Начисление бонусов",
    desc: "Получайте бонусы за покупки и используйте их для оплаты следующих заказов.",
  },
  {
    icon: CreditCard,
    title: "Оплата бонусами",
    desc: "Частично оплачивайте покупки накопленными бонусами прямо на сайте.",
  },
  {
    icon: Star,
    title: "Эксклюзивные предложения",
    desc: "Специальные акции и персональные предложения для участников программы.",
  },
]
</script>

<template>
  <section class="bonus-section">

    <!-- HEADER -->
    <div class="bonus-header">
      <h2 class="payments-title">
        Программа лояльности
      </h2>

      <p class="payments-lead">
        Совершайте покупки и получайте бонусы, которые можно использовать
        для оплаты товаров и участия в специальных акциях.
      </p>
    </div>

    <!-- GRID -->
    <div class="bonus-grid">
      <div
        v-for="item in bonuses"
        :key="item.title"
        class="bonus-card"
      >
        <div class="bonus-icon">
          <component :is="item.icon" />
        </div>

        <h3 class="bonus-title">
          {{ item.title }}
        </h3>

        <p class="bonus-desc">
          {{ item.desc }}
        </p>
      </div>
    </div>

    <!-- CTA -->
    <div class="bonus-cta">
      <p class="bonus-cta-text">
        Бонусы доступны зарегистрированным пользователям.
        Управляйте бонусным балансом в личном кабинете.
      </p>

      <button
        class="bonus-btn"
        @click="authModal.show('register')"
      >
        Стать участником →
      </button>
    </div>

  </section>
</template>

<style scoped>
/* ======================
   BONUS PAYMENTS
====================== */
.bonus-section {
  margin-top: 96px;
}

/* HEADER */
.bonus-header {
  max-width: 760px;
  margin-bottom: 40px;
}

.payments-title {
  font-size: 26px;
  margin-bottom: 12px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

.payments-lead {
  font-size: 15px;
  line-height: 1.6;
  color: #334155;
}

/* GRID */
.bonus-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
}

/* CARD */
.bonus-card {
  padding: 26px 24px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);
  text-align: center;
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.bonus-card:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15,23,42,.08);
}

/* ICON */
.bonus-icon {
  width: 48px;
  height: 48px;
  margin: 0 auto 14px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(59,130,246,.1);
  color: #3b82f6;
}

.bonus-icon svg {
  width: 24px;
  height: 24px;
}

/* TEXT */
.bonus-title {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #0f172a;
}

.bonus-desc {
  font-size: 13px;
  line-height: 1.55;
  color: #334155;
}

/* CTA */
.bonus-cta {
  margin-top: 36px;
  padding: 24px 28px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: linear-gradient(
    180deg,
    rgba(59,130,246,.08),
    rgba(37,99,235,.05)
  );
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.bonus-cta-text {
  font-size: 14px;
  color: #334155;
  max-width: 620px;
  line-height: 1.6;
}

.bonus-btn {
  padding: 11px 18px;
  border-radius: 12px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: white;
  font-weight: 600;
  border: none;
  cursor: pointer;
  white-space: nowrap;
  transition: all .25s ease;
}

.bonus-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 28px rgba(37,99,235,.45);
}

/* DARK MODE */
:root.dark .payments-title {
  color: #e5e7eb;
}

:root.dark .payments-lead,
:root.dark .bonus-desc,
:root.dark .bonus-cta-text {
  color: #cbd5e1;
}

:root.dark .bonus-card,
:root.dark .bonus-cta {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.4);
}

:root.dark .bonus-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .bonus-icon {
  background: rgba(59,130,246,.15);
  color: #60a5fa;
}

:root.dark .bonus-title {
  color: #e5e7eb;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .bonus-grid {
    grid-template-columns: 1fr;
  }

  .bonus-cta {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>