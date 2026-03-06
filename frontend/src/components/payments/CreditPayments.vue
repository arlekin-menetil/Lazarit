<script setup>
import {
  CalendarClock,
  Landmark,
  Zap
} from "lucide-vue-next"

const partners = [
  {
    title: "Рассрочка без переплат",
    desc: "Оформляйте покупку в рассрочку на удобный срок без скрытых комиссий.",
    icon: CalendarClock,
  },
  {
    title: "Банковские партнёры",
    desc: "Мы сотрудничаем с надёжными банками и платёжными сервисами Узбекистана.",
    icon: Landmark,
  },
  {
    title: "Быстрое оформление",
    desc: "Заполнение заявки занимает всего несколько минут, решение — онлайн.",
    icon: Zap,
  },
]
</script>

<template>
  <section class="payments-section">
    <h2 class="payments-title">
      Кредит и рассрочка
    </h2>

    <p class="payments-lead">
      Покупайте технику сейчас и оплачивайте позже — удобные условия
      кредитования и рассрочки доступны онлайн.
    </p>

    <div class="payments-grid three-cols">
      <div
        v-for="item in partners"
        :key="item.title"
        class="payment-card"
      >
        <div class="payment-icon">
          <component :is="item.icon" />
        </div>

        <div class="payment-content">
          <h3>{{ item.title }}</h3>
          <p>{{ item.desc }}</p>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   PAYMENTS SECTION
====================== */
.payments-section {
  margin-top: 72px;
}

/* TITLE */
.payments-title {
  font-size: 24px;
  margin-bottom: 12px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

.payments-lead {
  max-width: 680px;
  margin-bottom: 28px;
  font-size: 15px;
  color: #334155;
  line-height: 1.6;
}

/* GRID */
.payments-grid {
  display: grid;
  gap: 24px;
}

.payments-grid.three-cols {
  grid-template-columns: repeat(3, 1fr);
}

/* CARD — CONTENT STYLE */
.payment-card {
  display: flex;
  align-items: flex-start;
  gap: 18px;
  padding: 26px 28px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.payment-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
  transform: translateY(-2px);
}

/* ICON — СИНЯЯ */
.payment-icon {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6; /* blue-500 */
  flex-shrink: 0;
}

.payment-icon svg {
  width: 22px;
  height: 22px;
}

/* CONTENT */
.payment-content h3 {
  margin-bottom: 6px;
  font-size: 16px;
  font-weight: 600;
  color: #0f172a;
}

.payment-content p {
  font-size: 14px;
  color: #334155;
  line-height: 1.55;
}

/* DARK MODE */
:root.dark .payments-title {
  color: #e5e7eb;
}

:root.dark .payments-lead {
  color: #cbd5e1;
}

:root.dark .payment-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.4);
}

:root.dark .payment-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.6);
}

:root.dark .payment-icon {
  background: rgba(59, 130, 246, 0.15);
  color: #60a5fa; /* blue-400 */
}

:root.dark .payment-content h3 {
  color: #e5e7eb;
}

:root.dark .payment-content p {
  color: #cbd5e1;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .payments-grid.three-cols {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .payments-grid.three-cols {
    grid-template-columns: 1fr;
  }
}
</style>
