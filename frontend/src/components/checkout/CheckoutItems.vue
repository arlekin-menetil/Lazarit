<script setup>
import { useCartStore } from "@/stores/cart"

const cart = useCartStore()

/* ================= FORMAT PRICE ================= */
const formatPrice = (value) => {
  return Number(value || 0).toLocaleString()
}

/* ================= NORMALIZED IMAGE ================= */
const getImage = (item) => {
  if (item?.details?.images?.length) {
    return item.details.images[0]
  }
  return item?.image || "/img/placeholder-product.png"
}

/* ================= NORMALIZED NAME ================= */
const getName = (item) => {
  return item?.name || item?.title || "Без названия"
}

/* ================= QTY INPUT ================= */
const onQtyInput = (item, event) => {
  let value = Number(event.target.value)

  if (Number.isNaN(value) || value < 1) {
    value = 1
  }

  item.qty = value
  cart.save()
}
</script>

<template>
  <section class="checkout-items">
    <h3 class="section-title">Ваш заказ</h3>

    <div
      v-for="item in cart.items"
      :key="item.id"
      class="checkout-item"
    >
      <!-- IMAGE -->
      <img
        :src="getImage(item)"
        :alt="getName(item)"
      />

      <!-- INFO -->
      <div class="info">
        <h4>{{ getName(item) }}</h4>
        <span>{{ formatPrice(item.price) }} сум</span>
      </div>

      <!-- QTY -->
      <div class="qty">
        <button
          class="qty-btn"
          @click="cart.decrement(item.id)"
        >
          −
        </button>

        <input
          class="qty-input"
          type="number"
          min="1"
          :value="item.qty"
          @input="onQtyInput(item, $event)"
        />

        <button
          class="qty-btn"
          @click="cart.add(item)"
        >
          +
        </button>
      </div>

      <!-- SUM -->
      <div class="sum">
        {{ formatPrice(item.price * item.qty) }} сум
      </div>

      <!-- REMOVE -->
      <button
        class="remove"
        @click="cart.remove(item.id)"
      >
        ✕
      </button>
    </div>
  </section>
</template>

<style scoped>
.checkout-items {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.section-title {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 8px;
}

/* ================= CARD ================= */
.checkout-item {
  display: grid;
  grid-template-columns: 72px 1fr auto auto auto;
  align-items: center;
  gap: 16px;
  padding: 16px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  transition: transform .2s ease, box-shadow .2s ease;
}

.checkout-item:hover {
  transform: translateY(-1px);
  box-shadow: 0 14px 34px rgba(0, 0, 0, 0.08);
}

/* ================= IMAGE ================= */
img {
  width: 72px;
  height: 72px;
  object-fit: cover;
  border-radius: 12px;
}

/* ================= INFO ================= */
.info h4 {
  margin: 0 0 4px;
  font-size: 15px;
  font-weight: 600;
  color: #0f172a;
}

.info span {
  font-size: 14px;
  color: #475569;
}

/* ================= QTY (СКОПИРОВАНО ИЗ КОРЗИНЫ) ================= */
.qty {
  display: flex;
  align-items: center;
  gap: 6px;
  background: #f1f5f9;
  padding: 6px;
  border-radius: 12px;
}

.qty-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid #dbe2ea;
  background: #ffffff;
  cursor: pointer;

  display: flex;
  align-items: center;
  justify-content: center;

  font-size: 18px;
  line-height: 1;
  color: #0f172a;

  transition: background .15s ease, transform .1s ease;
}

.qty-btn:hover {
  background: #e5e7eb;
}

.qty-btn:active {
  transform: scale(0.96);
}

.qty-input {
  width: 44px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid #dbe2ea;
  background: #ffffff;
  text-align: center;
  font-size: 14px;
  font-weight: 600;
  color: #0f172a;
}

.qty-input::-webkit-outer-spin-button,
.qty-input::-webkit-inner-spin-button {
  -webkit-appearance: none;
  margin: 0;
}

.qty-input:focus {
  outline: none;
  border-color: #2563eb;
}

/* ================= SUM ================= */
.sum {
  font-weight: 600;
  color: #0f172a;
  white-space: nowrap;
}

/* ================= REMOVE ================= */
.remove {
  background: transparent;
  border: none;
  cursor: pointer;
  font-size: 16px;
  color: #94a3b8;
  transition: color .2s ease;
}

.remove:hover {
  color: #ef4444;
}

/* ================= DARK ================= */
:root.dark .checkout-item {
  background: #0f172a;
  border-color: #1e293b;
}

:root.dark .info h4,
:root.dark .sum {
  color: #e5e7eb;
}

:root.dark .info span {
  color: #cbd5e1;
}

:root.dark .qty {
  background: #020617;
}

:root.dark .qty-btn,
:root.dark .qty-input {
  background: #1e293b;
  border-color: #334155;
  color: #e5e7eb;
}

:root.dark .qty-btn:hover {
  background: #334155;
}

:root.dark .remove {
  color: #64748b;
}

:root.dark .remove:hover {
  color: #f87171;
}
/* ======================
   MOBILE ADAPTATION
====================== */
@media (max-width: 768px) {
  .checkout-item {
    grid-template-columns: 64px 1fr;
    grid-template-areas:
      "img info"
      "img qty"
      "sum remove";
    gap: 12px;
    padding: 14px;
  }

  img {
    grid-area: img;
    width: 64px;
    height: 64px;
  }

  .info {
    grid-area: info;
  }

  .info h4 {
    font-size: 14px;
  }

  .info span {
    font-size: 13px;
  }

  .qty {
    grid-area: qty;
    justify-self: start;
  }

  .sum {
    grid-area: sum;
    font-size: 15px;
  }

  .remove {
    grid-area: remove;
    justify-self: end;
  }
}
</style>