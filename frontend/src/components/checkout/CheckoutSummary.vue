<script setup>
import { computed } from "vue"
import { useCartStore } from "@/stores/cart"

const emit = defineEmits(["confirm"])

const cart = useCartStore()

/* ================= TOTAL ================= */
const total = computed(() => {
  return Number(cart.totalAmount || 0)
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

/* ================= FORMAT ================= */
const format = (value) => {
  return Number(value || 0).toLocaleString()
}

/* ================= CONFIRM ================= */
const confirmOrder = () => {
  if (finalTotal.value === 0) return
  emit("confirm")
}
</script>

<template>
  <aside class="summary">
    <h3>Ваш заказ</h3>

    <!-- ITEMS -->
    <div class="items">
      <div
        v-for="item in cart.items"
        :key="item.id"
        class="item"
      >
        <span class="name">
          {{ item.title }} × {{ item.qty }}
        </span>

        <span class="price">
          {{ format(item.price * item.qty) }} сум
        </span>
      </div>
    </div>

    <div class="divider"></div>

    <!-- DISCOUNT -->
    <div
      v-if="discount > 0"
      class="row discount"
    >
      <span>Выгода</span>
      <span>−{{ format(discount) }} сум</span>
    </div>

    <!-- TOTAL -->
    <div class="total">
      <span>Итого</span>
      <span>{{ format(finalTotal) }} сум</span>
    </div>

    <!-- BUTTON -->
    <button
      class="confirm"
      :disabled="finalTotal === 0"
      @click="confirmOrder"
    >
      Подтвердить заказ
    </button>
  </aside>
</template>

<style scoped>
.summary {
  padding: 28px;
  border-radius: 20px;
  border: 1px solid #e5e7eb;
  background: #ffffff;
  box-shadow: 0 16px 40px rgba(0,0,0,0.06);
  position: sticky;
  top: 120px;
}

h3 {
  margin-bottom: 20px;
  font-weight: 600;
  font-size: 18px;
}

/* ITEMS */
.items {
  display: flex;
  flex-direction: column;
  gap: 12px;
  font-size: 14px;
}

.item {
  display: flex;
  justify-content: space-between;
  gap: 10px;
}

.name {
  color: #475569;
}

.price {
  font-weight: 600;
}

/* DIVIDER */
.divider {
  height: 1px;
  background: #e5e7eb;
  margin: 18px 0;
}

/* DISCOUNT */
.discount {
  display: flex;
  justify-content: space-between;
  font-weight: 600;
  color: #16a34a;
  margin-bottom: 10px;
}

/* TOTAL */
.total {
  display: flex;
  justify-content: space-between;
  font-weight: 700;
  font-size: 18px;
}

/* BUTTON */
.confirm {
  margin-top: 22px;
  width: 100%;
  height: 50px;
  border-radius: 14px;
  border: none;
  background: linear-gradient(135deg,#2563eb,#1d4ed8);
  color: #fff;
  font-weight: 600;
  font-size: 15px;
  cursor: pointer;
  transition: .2s ease;
}

.confirm:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(37,99,235,0.4);
}

.confirm:disabled {
  background: #94a3b8;
  cursor: not-allowed;
  box-shadow: none;
}

/* DARK */
:root.dark .summary {
  background: #0f172a;
  border-color: #1e293b;
}

:root.dark .name {
  color: #cbd5e1;
}

:root.dark .price,
:root.dark .total {
  color: #e5e7eb;
}

:root.dark .divider {
  background: #1e293b;
}
</style>