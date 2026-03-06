<script setup>
import { computed } from "vue"
import { useCartStore } from "@/stores/cart"

import CartEmpty from "@/components/cart/CartEmpty.vue"
import CartItems from "@/components/cart/CartItems.vue"
import CartSummary from "@/components/cart/CartSummary.vue"
/*import CartCheckout from "@/components/cart/CartCheckout.vue"*/

const cartStore = useCartStore()
const isEmpty = computed(() => cartStore.items.length === 0)
</script>

<template>
  <section class="cart-page">
    <!-- EMPTY -->
    <CartEmpty v-if="isEmpty" />

    <!-- CONTENT -->
    <div v-else class="cart-layout">
      <!-- LEFT COLUMN -->
      <CartItems />

      <!-- RIGHT COLUMN -->
      <aside class="cart-right">
        <!-- sticky ONLY summary -->
        <div class="cart-summary-sticky">
          <CartSummary />
        </div>

        <!-- normal flow -->
        <CartCheckout />
      </aside>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   PAGE
====================== */
.cart-page {
  margin-top: 32px;
  padding-bottom: 64px; /* 🔥 чтобы не прилипало к футеру */
}

/* ======================
   GRID
====================== */
.cart-layout {
  display: grid;
  grid-template-columns: 1fr 380px;
  gap: 32px;
  align-items: start;
}

/* ======================
   RIGHT COLUMN
====================== */
.cart-right {
  display: flex;
  flex-direction: column;
  gap: 24px;
  align-self: stretch; /* 🔥 важно */
}

/* ======================
   STICKY SUMMARY
====================== */
.cart-summary-sticky {
  position: sticky;
  top: 24px;
}

/* ======================
   MOBILE
====================== */
@media (max-width: 1024px) {
  .cart-layout {
    grid-template-columns: 1fr;
  }

  .cart-right {
    margin-top: 32px;
  }

  .cart-summary-sticky {
    position: static;
  }
}
</style>