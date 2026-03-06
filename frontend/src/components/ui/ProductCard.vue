<script setup>
import { ref, computed } from "vue"
import { Heart, ShoppingCart, BadgePercent, Clock } from "lucide-vue-next"
import { useCartStore } from "@/stores/cart"
import { useFavoritesStore } from "@/stores/favorites"

/* ================= PROPS ================= */
const props = defineProps({
  product: {
    type: Object,
    required: true
  }
})

/* ================= STORES ================= */
const cart = useCartStore()
const favorites = useFavoritesStore()

/* ================= IMAGE ================= */
const mainImage = computed(() => {
  return (
    props.product?.details?.images?.[0] ||
    props.product?.image ||
    "/img/placeholder-product.png"
  )
})

/* ================= ROUTE LINK ================= */
const productLink = computed(() => {
  if (!props.product?.slug) return null
  return {
    name: "product",
    params: { slug: String(props.product.slug) }
  }
})

/* ================= CART ================= */
const inCart = computed(() =>
  cart.inCart(props.product?.id)
)

const addCart = () => {
  cart.add(props.product)
  showToast("Добавлено в корзину")
}

/* ================= FAVORITES (🔥 FIX) ================= */
const isFavorite = computed(() =>
  favorites.isFavorite(props.product?.id)
)

const toggleFavorite = () => {
  favorites.toggle(props.product)

  showToast(
    isFavorite.value
      ? "Удалено из избранного"
      : "Добавлено в избранное"
  )
}

/* ================= TOAST ================= */
const toastText = ref("")
const toastVisible = ref(false)
let toastTimer = null

const showToast = (text) => {
  toastText.value = text
  toastVisible.value = true

  clearTimeout(toastTimer)
  toastTimer = setTimeout(() => {
    toastVisible.value = false
  }, 1600)
}

/* ================= PROMO ================= */
const discountPercent = computed(() => {
  if (props.product?.promo?.discountPercent) {
    return props.product.promo.discountPercent
  }

  if (props.product?.oldPrice && props.product?.price) {
    return Math.round(
      ((props.product.oldPrice - props.product.price) / props.product.oldPrice) * 100
    )
  }

  return null
})

const timeLeft = computed(() => {
  if (!props.product?.promo?.endsAt) return null

  const diff = new Date(props.product.promo.endsAt) - Date.now()
  if (diff <= 0) return null

  const h = Math.floor(diff / 3600000)
  const m = Math.floor((diff % 3600000) / 60000)

  return `${h}ч ${m}м`
})
</script>

<template>
  <div class="product-wrapper">

    <!-- CARD -->
    <router-link
      v-if="productLink"
      :to="productLink"
      class="product-link"
    >
      <div class="product-card">

        <!-- BADGES -->
        <div class="badges">
          <span v-if="product.flags?.isNew" class="badge new">Новинка</span>
          <span v-if="product.flags?.isHit" class="badge hit">Хит</span>

          <span v-if="discountPercent" class="badge sale">
            <BadgePercent />
            -{{ discountPercent }}%
          </span>
        </div>

<!-- IMAGE -->
<div class="product-image">
  <img
    :src="mainImage"
    :alt="product.title"
    loading="lazy"
  />
</div>


        <!-- MAIN -->
        <div class="product-main">
          <span class="product-type">{{ product.category }}</span>
          <h3 class="product-title">{{ product.title }}</h3>

          <ul v-if="product.specs" class="product-specs">
            <li v-if="product.specs.cpu"><span>Процессор:</span> {{ product.specs.cpu }}</li>
            <li v-if="product.specs.display"><span>Экран:</span> {{ product.specs.display }}</li>
            <li v-if="product.specs.memory"><span>Память:</span> {{ product.specs.memory }}</li>
            <li v-if="product.specs.camera"><span>Камера:</span> {{ product.specs.camera }}</li>
          </ul>

          <div v-if="timeLeft" class="promo-timer">
            <Clock />
            <span>До конца: {{ timeLeft }}</span>
          </div>
        </div>

        <!-- PRICE -->
        <div class="product-side">
          <div class="current">{{ product.price }} сум</div>
          <div v-if="product.oldPrice" class="old">{{ product.oldPrice }} сум</div>
        </div>

      </div>
    </router-link>

    <!-- ACTIONS -->
    <div class="product-actions">
      <button
        type="button"
        class="icon-btn favorite"
        :class="{ active: isFavorite }"
        @click.stop="toggleFavorite"
      >
        <Heart />
      </button>

      <button
        type="button"
        class="icon-btn primary"
        :class="{ active: inCart }"
        @click.stop="addCart"
      >
        <ShoppingCart />
      </button>
    </div>

    <!-- TOAST -->
    <transition name="toast">
      <div v-if="toastVisible" class="toast">
        {{ toastText }}
      </div>
    </transition>

  </div>
</template>

<style scoped>
/* ================= BASE ================= */
.product-link {
  text-decoration: none;
  color: inherit;
  display: block;
}

.product-wrapper {
  position: relative;
}

/* ================= CARD ================= */
.product-card {
  display: flex;
  gap: 20px;
  padding: 18px;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  background: #ffffff;
  transition: .2s;
}

.product-card:hover {
  background: #f8fafc;
  transform: translateY(-1px);
}

:root.dark .product-card {
  background: #0f1621;
  border-color: #1f2a3a;
}

/* ================= BADGES ================= */
.badges {
  position: absolute;
  top: 12px;
  left: 12px;
  display: flex;
  gap: 6px;
}

.badge {
  padding: 4px 8px;
  font-size: 11px;
  border-radius: 999px;
  color: #fff;
  font-weight: 600;
  display: flex;
  gap: 4px;
  align-items: center;
}

.badge.new { background: #2563eb; }
.badge.hit { background: #16a34a; }
.badge.sale { background: #dc2626; }

/* ================= IMAGE ================= */
.product-image {
  width: 140px;
  height: 140px;
  border-radius: 12px;
  background: #f1f5f9;
  border: 1px solid #e5e7eb;
  overflow: hidden;              /* 🔴 важно */
}

.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;             /* 🔥 заполняет контейнер */
  object-position: center;
  display: block;
}

:root.dark .product-image {
  background: #111827;
  border-color: #1f2a3a;
}

/* ================= MAIN ================= */
.product-main {
  flex: 1;
}

.product-type {
  font-size: 11px;
  color: #64748b;
}

.product-title {
  font-size: 16px;
  font-weight: 600;
  margin-top: 4px;
  color: #111827;
}

:root.dark .product-title {
  color: #e5e7eb;
}

/* ================= SPECS ================= */
.product-specs {
  margin-top: 10px;
  font-size: 13px;
  color: #475569;
}

.product-specs span {
  color: #111827;
}

:root.dark .product-specs {
  color: #94a3b8;
}

:root.dark .product-specs span {
  color: #cbd5e1;
}

/* ================= TIMER ================= */
.promo-timer {
  margin-top: 8px;
  font-size: 12px;
  color: #dc2626;
  display: flex;
  gap: 6px;
}

/* ================= PRICE ================= */
.product-side {
  min-width: 150px;
  text-align: right;
}

.current {
  font-size: 18px;
  font-weight: 700;
  color: #2563eb;
}

.old {
  font-size: 13px;
  text-decoration: line-through;
  color: #64748b;
}

/* ================= ACTIONS ================= */
.product-actions {
  position: absolute;
  right: 18px;
  bottom: 18px;
  display: flex;
  gap: 12px;
}

.icon-btn {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  background: #ffffff;
  color: #475569;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: .2s;
}

.icon-btn svg {
  width: 34px;
  height: 34px;
}

.icon-btn:hover {
  background: #f1f5f9;
}

:root.dark .icon-btn {
  background: #0b1220;
  border-color: #1f2a3a;
  color: #cbd5e1;
}

.icon-btn.favorite.active {
  color: #ef4444;
  border-color: #ef4444;
}

.icon-btn.primary.active {
  background: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}

/* ================= TOAST ================= */
.toast {
  position: fixed;
  right: 24px;
  top: 90px;
  background: #111827;
  color: #ffffff;
  padding: 12px 18px;
  border-radius: 12px;
  z-index: 1000;
}

:root.dark .toast {
  background: #1e293b;
}

/* ================= MOBILE ================= */
@media (max-width: 768px) {
  .product-card {
    flex-direction: column;
  }

  .product-image {
    width: 100%;
    height: 180px;
  }
}
</style>