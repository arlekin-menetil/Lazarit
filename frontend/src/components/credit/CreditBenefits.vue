<script setup>
import {
  Clock,
  IdCard,
  Store,
  Wallet,
  Percent,
  Calendar
} from "lucide-vue-next"

const benefits = [
  { text: "Оформление за несколько минут", icon: Clock },
  { text: "Нужен только паспорт", icon: IdCard },
  { text: "Доступно онлайн и в магазине", icon: Store },
  { text: "Сумма до 30 млн сум", icon: Wallet },
  { text: "Переплата от 0 сум в месяц", icon: Percent },
  { text: "Срок до 36 месяцев", icon: Calendar },
]
</script>

<template>
  <section class="benefits">
    <div class="benefits-grid">
      <div
        v-for="b in benefits"
        :key="b.text"
        class="benefit-card"
      >
        <div class="benefit-icon">
          <component :is="b.icon" />
        </div>

        <span class="benefit-text">
          {{ b.text }}
        </span>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   BENEFITS
====================== */
.benefits {
  max-width: 1280px;
  margin: 100px auto 72px;
  padding: 0 24px;
}

/* GRID — 3 В РЯД */
.benefits-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* CARD */
.benefit-card {
  display: flex;
  align-items: center;
  gap: 18px;

  padding: 28px 30px;
  border-radius: 24px;

  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 2px 6px rgba(15,23,42,.06);

  font-size: 16px;
  font-weight: 500;
  color: #020617;

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.benefit-card:hover {
  transform: translateY(-4px);
  border-color: #3b82f6;
  box-shadow: 0 18px 40px rgba(15,23,42,.14);
}

/* ICON */
.benefit-icon {
  width: 48px;
  height: 48px;
  border-radius: 14px;

  background: rgba(37,99,235,.12);
  color: #2563eb;

  display: flex;
  align-items: center;
  justify-content: center;

  flex-shrink: 0;
}

.benefit-icon svg {
  width: 24px;
  height: 24px;
}

/* TEXT */
.benefit-text {
  line-height: 1.45;
}

/* DARK MODE */
:root.dark .benefit-card {
  border-color: #1f2937;
  color: #e5e7eb;
  box-shadow: 0 2px 6px rgba(0,0,0,.45);
}

:root.dark .benefit-card:hover {
  border-color: #3b82f6;
  box-shadow: 0 22px 54px rgba(0,0,0,.65);
}

:root.dark .benefit-icon {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}

/* TABLET */
@media (max-width: 1024px) {
  .benefits-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* MOBILE */
@media (max-width: 640px) {
  .benefits-grid {
    grid-template-columns: 1fr;
  }

  .benefit-card {
    padding: 24px;
    font-size: 15px;
  }

  .benefit-icon {
    width: 44px;
    height: 44px;
  }
}
</style>