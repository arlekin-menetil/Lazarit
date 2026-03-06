<script setup>
// Payments page (Uzbekistan)

import PaymentsHero from "@/components/payments/PaymentsHero.vue"
import OnlinePayments from "@/components/payments/OnlinePayments.vue"
import OnDeliveryPayments from "@/components/payments/OnDeliveryPayments.vue"
import InvoicePayments from "@/components/payments/InvoicePayments.vue"
import CreditPayments from "@/components/payments/CreditPayments.vue"
import BonusPayments from "@/components/payments/BonusPayments.vue"
import GiftCardPayments from "@/components/payments/GiftCardPayments.vue"
</script>

<template>
  <section class="about-page">

    <!-- HERO -->
    <PaymentsHero />

    <!-- CONTENT -->
    <div class="container about-content">

      <!-- Онлайн-оплата -->
      <OnlinePayments />

      <!-- Оплата при получении -->
      <OnDeliveryPayments />

      <!-- Кредит / рассрочка -->
      <CreditPayments />

      <!-- Оплата по счёту (⭐ ключевой блок) -->
      <InvoicePayments />

      <!-- Бонусы и лояльность -->
      <BonusPayments />

      <!-- Подарочные карты -->
      <GiftCardPayments />

    </div>
  </section>
</template>
