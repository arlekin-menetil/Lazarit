<script setup>
import { CreditCard, Gift } from "lucide-vue-next"
import { RouterLink } from "vue-router"

const cards = [
  {
    icon: CreditCard,
    title: "Электронные подарочные карты",
    desc: "Мгновенная доставка на email. Удобно дарить и использовать онлайн.",
  },
  {
    icon: Gift,
    title: "Пластиковые карты",
    desc: "Физические подарочные карты, доступные в магазинах и при доставке.",
  },
]
</script>

<template>
  <section class="gift-section">

    <!-- HEADER -->
    <div class="gift-header">
      <h2 class="payments-title">
        Подарочные карты
      </h2>

      <p class="payments-lead">
        Универсальный подарок для любых случаев — дайте возможность
        выбрать технику и электронику по вкусу.
      </p>
    </div>

    <!-- CARDS -->
    <div class="gift-grid">
      <div
        v-for="item in cards"
        :key="item.title"
        class="gift-card"
      >
        <div class="gift-icon">
          <component :is="item.icon" />
        </div>

        <h3 class="gift-title">
          {{ item.title }}
        </h3>

        <p class="gift-desc">
          {{ item.desc }}
        </p>
      </div>
    </div>

    <!-- BENEFITS GRID -->
    <div class="gift-benefits">
      <div class="gift-benefit">
        Карты действуют на весь ассортимент Lazarit
      </div>
      <div class="gift-benefit">
        Можно использовать частично или полностью
      </div>
      <div class="gift-benefit">
        Подходят для онлайн-покупок и розничных магазинов
      </div>
      <div class="gift-benefit">
        Отличный вариант для подарка коллегам и близким
      </div>
    </div>

    <!-- CTA -->
    <div class="gift-cta">
      <RouterLink
        to="/catalog"
        class="gift-btn"
      >
        Перейти в каталог →
      </RouterLink>
    </div>

  </section>
</template>

<style scoped>
/* ======================
   GIFT CARD PAYMENTS
====================== */
.gift-section {
  margin-top: 96px;
}

/* HEADER */
.gift-header {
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
.gift-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
}

/* CARD — CONTENT STYLE */
.gift-card {
  padding: 28px 26px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.gift-card:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15,23,42,.08);
}

/* ICON */
.gift-icon {
  width: 48px;
  height: 48px;
  margin-bottom: 16px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(59,130,246,.1);
  color: #3b82f6;
}

.gift-icon svg {
  width: 24px;
  height: 24px;
}

/* TEXT */
.gift-title {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #0f172a;
}

.gift-desc {
  font-size: 14px;
  line-height: 1.55;
  color: #334155;
}

/* BENEFITS GRID */
.gift-benefits {
  margin-top: 32px;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}

.gift-benefit {
  position: relative;
  padding: 14px 16px 14px 44px;
  border-radius: 18px;
  border: 1px dashed #e2e8f0;
  background: transparent;
  font-size: 14px;
  line-height: 1.5;
  color: #334155;
  transition: border-color .2s ease, transform .2s ease, box-shadow .2s ease;
}

.gift-benefit::before {
  content: "✓";
  position: absolute;
  left: 16px;
  top: 14px;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: rgba(59,130,246,.15);
  color: #3b82f6;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
}

.gift-benefit:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 4px 12px rgba(15,23,42,.06);
}

/* CTA */
.gift-cta {
  margin-top: 36px;
  display: flex;
  justify-content: center;
}

.gift-btn {
  display: inline-block;
  padding: 12px 24px;
  border-radius: 14px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: white;
  font-weight: 600;
  text-decoration: none;
  transition: all .25s ease;
}

.gift-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(37,99,235,.45);
}

/* DARK MODE */
:root.dark .payments-title {
  color: #e5e7eb;
}

:root.dark .payments-lead,
:root.dark .gift-desc,
:root.dark .gift-benefit {
  color: #cbd5e1;
}

:root.dark .gift-card,
:root.dark .gift-benefit {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.4);
}

:root.dark .gift-card:hover,
:root.dark .gift-benefit:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .gift-icon {
  background: rgba(59,130,246,.15);
  color: #60a5fa;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .gift-grid {
    grid-template-columns: 1fr;
  }

  .gift-benefits {
    grid-template-columns: 1fr;
  }
}
</style>
