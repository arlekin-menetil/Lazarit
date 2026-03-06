<script setup>
import { computed } from "vue"
import { useRouter } from "vue-router"
import { useCartStore } from "@/stores/cart"

const router = useRouter()
const cart = useCartStore()

/* ================= TOTAL ================= */
const total = computed(() => {
  const value = Number(cart.totalAmount)
  return Number.isFinite(value) ? value : 0
})

/* ================= DISCOUNT ================= */
const discount = computed(() => {
  return cart.items.reduce((sum, item) => {
    const percent = item.promotions?.discount?.percent
    if (!percent) return sum

    const price = Number(item.price || 0)
    const itemDiscount = price * (percent / 100)

    return sum + itemDiscount * item.qty
  }, 0)
})

/* ================= FINAL TOTAL ================= */
const finalTotal = computed(() => {
  const result = total.value - discount.value
  return result > 0 ? result : 0
})

/* ================= CHECKOUT ================= */
const goToCheckout = () => {
  if (finalTotal.value === 0) return
  router.push({ name: "checkout" })
}
</script>

<template>
  <aside class="summary">
    <h3>Итого</h3>

    <div class="rows">

      <div class="row">
        <span>Товары</span>
        <span>{{ total.toLocaleString() }} сум</span>
      </div>

      <div
        v-if="discount > 0"
        class="row discount"
      >
        <span>Выгода</span>
        <span>−{{ discount.toLocaleString() }} сум</span>
      </div>

      <div class="divider"></div>

      <div class="row total">
        <span>К оплате</span>
        <span>{{ finalTotal.toLocaleString() }} сум</span>
      </div>

    </div>

    <button
      class="checkout"
      :disabled="finalTotal === 0"
      @click="goToCheckout"
    >
      Перейти к оформлению
    </button>

  </aside>
</template>

<style scoped>
/* твои стили оставляем без изменений */
.summary {
  padding: 24px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 14px 34px rgba(0, 0, 0, 0.08);
}

.summary h3 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 18px;
  color: #0f172a;
}

.rows {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.row {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
  color: #475569;
}

.discount {
  color: #16a34a;
  font-weight: 600;
}

.divider {
  height: 1px;
  background: #e5e7eb;
  margin: 8px 0;
}

.total {
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;
}

.checkout {
  width: 100%;
  height: 48px;
  margin-top: 22px;
  border-radius: 12px;
  border: none;

  background: #2563eb;
  color: #ffffff;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;

  transition:
    background .2s ease,
    transform .15s ease,
    box-shadow .2s ease;
}

.checkout:hover:not(:disabled) {
  background: #1d4ed8;
  transform: translateY(-1px);
  box-shadow: 0 10px 26px rgba(37, 99, 235, 0.35);
}

.checkout:disabled {
  background: #94a3b8;
  cursor: not-allowed;
  box-shadow: none;
}
</style>