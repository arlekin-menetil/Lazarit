<script setup>
import { Heart, ShoppingCart, BadgePercent } from "lucide-vue-next"

defineProps({
  product: {
    type: Object,
    required: true,
    /*
      {
        title: String,
        image: String,
        price: Number,
        oldPrice?: Number,
        badge?: String // "new" | "sale" | "hit"
      }
    */
  },
})
</script>

<template>
  <div class="product-card">
    <!-- BADGE -->
    <div
      v-if="product.badge"
      class="badge"
      :class="product.badge"
    >
      <BadgePercent v-if="product.badge === 'sale'" />
      <span>
        {{
          product.badge === 'new'
            ? 'Новинка'
            : product.badge === 'hit'
            ? 'Хит'
            : 'Выгодно'
        }}
      </span>
    </div>

    <!-- IMAGE -->
    <div class="image-wrap">
      <img
        :src="product.image"
        :alt="product.title"
      />
    </div>

    <!-- INFO -->
    <div class="info">
      <h3>{{ product.title }}</h3>

      <div class="price">
        <strong>{{ product.price.toLocaleString() }} сум</strong>
        <del v-if="product.oldPrice">
          {{ product.oldPrice.toLocaleString() }} сум
        </del>
      </div>
    </div>

    <!-- ACTIONS -->
    <div class="actions">
      <button class="icon-btn">
        <Heart />
      </button>
      <button class="buy-btn">
        <ShoppingCart />
        <span>В корзину</span>
      </button>
    </div>
  </div>
</template>

<style scoped>
/* ======================
   CARD
====================== */
.product-card {
  position: relative;
  padding: 18px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;

  display: flex;
  flex-direction: column;
  gap: 14px;

  transition: transform .25s ease, box-shadow .25s ease;
  box-shadow: 0 8px 22px rgba(0,0,0,.06);
}

.product-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,.12);
}

/* ======================
   BADGE
====================== */
.badge {
  position: absolute;
  top: 14px;
  left: 14px;
  display: flex;
  align-items: center;
  gap: 6px;

  padding: 6px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 500;
  color: #ffffff;
}

.badge.sale {
  background: #dc2626;
}

.badge.new {
  background: #16a34a;
}

.badge.hit {
  background: #2563eb;
}

.badge svg {
  width: 14px;
  height: 14px;
}

/* ======================
   IMAGE
====================== */
.image-wrap {
  height: 180px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.image-wrap img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

/* ======================
   INFO
====================== */
.info h3 {
  font-size: 14px;
  font-weight: 500;
  line-height: 1.4;
  color: #0f172a;
  margin-bottom: 6px;
}

.price {
  display: flex;
  align-items: center;
  gap: 10px;
}

.price strong {
  font-size: 16px;
  color: #0f172a;
}

.price del {
  font-size: 13px;
  color: #94a3b8;
}

/* ======================
   ACTIONS
====================== */
.actions {
  display: flex;
  gap: 10px;
  margin-top: auto;
}

.icon-btn {
  width: 42px;
  height: 42px;
  border-radius: 12px;
  border: 1px solid #dbe2ea;
  background: #ffffff;
  cursor: pointer;

  display: flex;
  align-items: center;
  justify-content: center;

  transition: background .25s ease, box-shadow .25s ease;
}

.icon-btn:hover {
  box-shadow: 0 6px 18px rgba(0,0,0,.12);
}

.buy-btn {
  flex: 1;
  border-radius: 12px;
  border: none;
  background: #2563eb;
  color: #ffffff;
  font-size: 14px;
  font-weight: 500;

  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;

  cursor: pointer;
  transition: background .25s ease;
}

.buy-btn:hover {
  background: #1d4ed8;
}

/* ======================
   DARK MODE
====================== */
:root.dark .product-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .info h3,
:root.dark .price strong {
  color: #e5e7eb;
}

:root.dark .price del {
  color: #94a3b8;
}

:root.dark .icon-btn {
  background: #0f172a;
  border-color: #1e293b;
}

:root.dark .icon-btn:hover {
  box-shadow: 0 8px 22px rgba(0,0,0,.45);
}
</style>