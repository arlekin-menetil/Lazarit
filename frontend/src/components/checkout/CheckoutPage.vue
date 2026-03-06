<script setup>
import CheckoutItems from "./CheckoutItems.vue"
import CheckoutForm from "./CheckoutForm.vue"
import CheckoutPayment from "./CheckoutPayment.vue"
import CheckoutSummary from "./CheckoutSummary.vue"
</script>

<template>
  <section class="checkout-page">
    <h1>Оформление заказа</h1>

    <div class="checkout-container">

      <!-- LEFT COLUMN -->
      <div class="checkout-products">
        <CheckoutItems />
      </div>

      <!-- RIGHT COLUMN -->
      <div class="checkout-sidebar">
        <CheckoutForm />
        <CheckoutPayment />
        <CheckoutSummary />
      </div>

    </div>
  </section>
</template>

<style scoped>
.checkout-page {
  padding: 48px 20px;
  max-width: 1400px;
  margin: 0 auto;
}

h1 {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 32px;
}

.checkout-container {
  display: grid;
  grid-template-columns: 1.4fr .9fr;
  gap: 40px;
}

.checkout-sidebar {
  display: flex;
  flex-direction: column;
  gap: 24px;
  position: sticky;
  top: 120px;
}

@media (max-width: 1024px) {
  .checkout-container {
    grid-template-columns: 1fr;
  }

  .checkout-sidebar {
    position: static;
  }
}
</style>