<script setup>
import {
  Building2,
  User,
  Settings,
  Handshake
} from "lucide-vue-next"
import { RouterLink } from "vue-router"

const features = [
  {
    icon: Building2,
    title: "Для юридических лиц",
    desc: "Оплата по счёту с полным комплектом бухгалтерских и закрывающих документов.",
  },
  {
    icon: User,
    title: "Для физических лиц",
    desc: "Возможность оплатить заказ по счёту через банк или онлайн-кабинет.",
  },
  {
    icon: Settings,
    title: "Автозаполнение реквизитов",
    desc: "Достаточно указать ИНН — остальные данные подставятся автоматически.",
  },
  {
    icon: Handshake,
    title: "Персональный менеджер",
    desc: "Специалист свяжется с вами для подтверждения заказа и консультации.",
  },
]
</script>

<template>
  <section class="invoice-section">

    <!-- HEADER -->
    <div class="invoice-header">
      <span class="invoice-badge">
        ⭐ Рекомендуем для бизнеса
      </span>

      <h2 class="payments-title">
        Оплата по счёту
      </h2>

      <p class="payments-lead">
        Удобный способ оплаты для организаций и частных клиентов.
        Подходит для корпоративных закупок, опта и техники под заказ.
      </p>
    </div>

    <!-- FEATURES -->
    <div class="invoice-grid">
      <div
        v-for="item in features"
        :key="item.title"
        class="invoice-card"
      >
        <div class="invoice-icon">
          <component :is="item.icon" />
        </div>

        <div>
          <h3 class="invoice-title">
            {{ item.title }}
          </h3>
          <p class="invoice-desc">
            {{ item.desc }}
          </p>
        </div>
      </div>
    </div>

    <!-- CTA -->
    <div class="invoice-cta">
      <p class="invoice-cta-text">
        После оформления заказа счёт будет доступен в личном кабинете.
        Вы сможете отслеживать статус оплаты онлайн.
      </p>

      <RouterLink
        to="/business"
        class="invoice-btn"
      >
        Подробнее для бизнеса →
      </RouterLink>
    </div>

  </section>
</template>

<style scoped>
/* ======================
   INVOICE PAYMENTS
====================== */
.invoice-section {
  margin-top: 96px;
}

/* HEADER */
.invoice-header {
  max-width: 780px;
  margin-bottom: 40px;
}

.invoice-badge {
  display: inline-block;
  margin-bottom: 10px;
  padding: 6px 14px;
  font-size: 12px;
  font-weight: 600;
  color: #3b82f6;
  background: rgba(59,130,246,.12);
  border-radius: 999px;
}

.payments-title {
  font-size: 26px;
  margin-bottom: 12px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

.payments-lead {
  max-width: 680px;
  font-size: 15px;
  color: #334155;
  line-height: 1.6;
}

/* GRID */
.invoice-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 22px;
}

/* CARD — CONTENT STYLE */
.invoice-card {
  padding: 24px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.invoice-card:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15,23,42,.08);
}

/* ICON */
.invoice-icon {
  width: 44px;
  height: 44px;
  margin-bottom: 12px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(59,130,246,.1);
  color: #3b82f6;
}

.invoice-icon svg {
  width: 22px;
  height: 22px;
}

/* TEXT */
.invoice-title {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #0f172a;
}

.invoice-desc {
  font-size: 13px;
  line-height: 1.55;
  color: #334155;
}

/* CTA */
.invoice-cta {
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

.invoice-cta-text {
  font-size: 14px;
  color: #334155;
  max-width: 620px;
  line-height: 1.6;
}

.invoice-btn {
  padding: 11px 18px;
  border-radius: 12px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: white;
  font-weight: 600;
  text-decoration: none;
  white-space: nowrap;
  transition: all .25s ease;
}

.invoice-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 28px rgba(37,99,235,.45);
}

/* DARK MODE */
:root.dark .payments-title {
  color: #e5e7eb;
}

:root.dark .payments-lead,
:root.dark .invoice-desc,
:root.dark .invoice-cta-text {
  color: #cbd5e1;
}

:root.dark .invoice-card,
:root.dark .invoice-cta {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.4);
}

:root.dark .invoice-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .invoice-icon {
  background: rgba(59,130,246,.15);
  color: #60a5fa;
}

:root.dark .invoice-title {
  color: #e5e7eb;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .invoice-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .invoice-cta {
    flex-direction: column;
    align-items: flex-start;
  }
}

@media (max-width: 640px) {
  .invoice-grid {
    grid-template-columns: 1fr;
  }
}
</style>
