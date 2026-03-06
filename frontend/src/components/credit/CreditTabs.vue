<script setup>
import { CreditCard, Percent, Layers } from "lucide-vue-next"

const items = [
  {
    title: "Кредит",
    icon: CreditCard,
    text: "Подходит для покупки техники и электроники с возможностью выбрать удобный срок и ежемесячный платёж.",
    list: [
      "Сумма — до установленного лимита банка",
      "Срок — до 36 месяцев",
      "Оформление онлайн и в магазине",
      "Быстрое предварительное решение",
    ],
  },
  {
    title: "Рассрочка",
    icon: Percent,
    text: "Покупка без переплаты — оплата равными частями без процентов и скрытых комиссий.",
    list: [
      "0% переплаты",
      "Фиксированные ежемесячные платежи",
      "Доступно на выбранные товары",
      "Простое оформление",
    ],
  },
  {
    title: "Частями (BNPL)",
    icon: Layers,
    text: "Современный способ оплаты — разделите стоимость покупки на несколько частей без классического кредита.",
    list: [
      "Без кредитного договора",
      "Оплата частями",
      "Минимум данных",
      "Мгновенное подтверждение",
    ],
  },
]
</script>

<template>
  <section class="credit-blocks">
    <div class="grid">
      <div
        v-for="item in items"
        :key="item.title"
        class="card"
      >
        <div class="card-head">
          <div class="icon">
            <component :is="item.icon" />
          </div>
          <h3>{{ item.title }}</h3>
        </div>

        <p class="desc">
          {{ item.text }}
        </p>

        <ul class="list">
          <li v-for="p in item.list" :key="p">
            {{ p }}
          </li>
        </ul>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   SECTION
====================== */
.credit-blocks {
  max-width: 1280px;
  margin: 120px auto;
  padding: 0 24px;
}

/* GRID */
.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px;
}

/* CARD */
.card {
  padding: 32px;
  border-radius: 26px;

  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 2px 6px rgba(15,23,42,.06);

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.card:hover {
  transform: translateY(-4px);
  border-color: #3b82f6;
  box-shadow: 0 22px 46px rgba(15,23,42,.14);
}

/* HEADER */
.card-head {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 14px;
}

.icon {
  width: 48px;
  height: 48px;
  border-radius: 14px;

  background: rgba(37,99,235,.12);
  color: #2563eb;

  display: flex;
  align-items: center;
  justify-content: center;
}

.icon svg {
  width: 24px;
  height: 24px;
}

.card h3 {
  font-size: 20px;
  font-weight: 700;
  color: #020617;
}

/* TEXT */
.desc {
  font-size: 15px;
  line-height: 1.6;
  color: #475569;
  margin-bottom: 18px;
}

/* LIST */
.list {
  padding: 0;
  margin: 0;
  list-style: none;
  display: grid;
  gap: 8px;
}

.list li {
  position: relative;
  padding-left: 20px;
  font-size: 14px;
  color: #334155;
}

.list li::before {
  content: "✓";
  position: absolute;
  left: 0;
  top: 0;
  color: #3b82f6;
  font-weight: 700;
}

/* DARK MODE */
:root.dark .card {
  border-color: #1f2937;
  box-shadow: 0 2px 6px rgba(0,0,0,.45);
}

:root.dark .card:hover {
  border-color: #3b82f6;
  box-shadow: 0 26px 60px rgba(0,0,0,.7);
}

:root.dark .card h3 {
  color: #ffffff;
}

:root.dark .desc {
  color: #cbd5e1;
}

:root.dark .list li {
  color: #94a3b8;
}

:root.dark .icon {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}

/* RESPONSIVE */
@media (max-width: 1024px) {
  .grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .grid {
    grid-template-columns: 1fr;
  }

  .card {
    padding: 26px;
  }
}
</style>