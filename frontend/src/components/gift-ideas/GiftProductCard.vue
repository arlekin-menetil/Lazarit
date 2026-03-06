<script setup>
import GiftProductCard from "./GiftProductCard.vue"

defineProps({
  products: {
    type: Array,
    required: true,
  },
})
</script>

<template>
  <section class="gift-products">
    <h2>Популярные подарки</h2>

    <div class="products-grid">
      <GiftProductCard
        v-for="item in products"
        :key="item.title"
        :product="item"
      />
    </div>

    <div class="more">
      <button class="more-btn">
        Показать ещё
      </button>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   WRAPPER
====================== */
.gift-products {
  margin-top: 64px;
}

.gift-products h2 {
  margin-bottom: 28px;
}

/* ======================
   GRID
====================== */
.products-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 22px;
}

/* ======================
   MORE
====================== */
.more {
  display: flex;
  justify-content: center;
  margin-top: 36px;
}

.more-btn {
  padding: 12px 26px;
  border-radius: 14px;
  border: 1px solid #dbe2ea;
  background: #ffffff;
  font-size: 14px;
  font-weight: 500;
  color: #0f172a;
  cursor: pointer;

  transition: box-shadow .25s ease, transform .25s ease;
}

.more-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 10px 26px rgba(0,0,0,.14);
}

/* ======================
   DARK MODE
====================== */
:root.dark .more-btn {
  background: #0f172a;
  border-color: #1e293b;
  color: #e5e7eb;
}

:root.dark .more-btn:hover {
  box-shadow: 0 14px 34px rgba(0,0,0,.5);
}

/* ======================
   ADAPTIVE (НЕ ТРОГАЕМ)
====================== */
@media (max-width: 1024px) {
  .products-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .products-grid {
    grid-template-columns: 1fr;
  }
}
</style>