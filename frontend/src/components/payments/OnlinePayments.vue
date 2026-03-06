<script setup>
import {
  CreditCard,
  Smartphone,
  QrCode,
  Landmark
} from "lucide-vue-next"

const methods = [
  {
    title: "Банковские карты",
    desc: "Uzcard, Humo, Visa, Mastercard — мгновенно и безопасно.",
    icon: CreditCard,
  },
  {
    title: "Payme",
    desc: "Оплата через приложение Payme.",
    icon: Smartphone,
  },
  {
    title: "Uzum Bank",
    desc: "Оплата через Uzum Bank и экосистему Uzum.",
    icon: Landmark,
  },
  {
    title: "QR-оплата",
    desc: "Оплата по QR-коду через мобильные приложения банков.",
    icon: QrCode,
  },
]
</script>

<template>
  <section class="payments-section">
    <h2 class="payments-title">
      Онлайн-оплата
    </h2>

    <div class="payments-grid">
      <div
        v-for="item in methods"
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
   ONLINE PAYMENTS
====================== */
.payments-section {
  margin-top: 24px;
}

/* TITLE */
.payments-title {
  font-size: 26px;
  font-weight: 600;
  margin-bottom: 24px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

/* GRID */
.payments-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 22px;
}

/* CARD — CONTENT STYLE */
.payment-card {
  display: flex;
  gap: 16px;
  padding: 22px 24px;
  border-radius: 20px;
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

/* ICON */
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
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #0f172a;
}

.payment-content p {
  font-size: 14px;
  line-height: 1.55;
  color: #334155;
}

/* DARK MODE */
:root.dark .payments-title {
  color: #e5e7eb;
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
</style>
