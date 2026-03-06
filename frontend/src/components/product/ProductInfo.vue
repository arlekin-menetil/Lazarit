<script setup>
import { ref, computed } from "vue"
import { Heart, ShoppingCart, Star } from "lucide-vue-next"
import { useCartStore } from "@/stores/cart"
import { useFavoritesStore } from "@/stores/favorites"

/* ================= PROPS ================= */
const props = defineProps({
  product: {
    type: Object,
    required: true,
  },
  rating: {
    type: Number,
    default: 0,
  },
  reviewsCount: {
    type: Number,
    default: 0,
  },
})

/* ================= STORES ================= */
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

/* ================= BASIC ================= */
const title = computed(() => props.product?.title || "")

/* ================= PRICE LOGIC ================= */

const basePrice = computed(() => props.product?.price || 0)

const discountPercent = computed(() =>
  props.product?.promotions?.discount?.percent || 0
)

const hasDiscount = computed(() => discountPercent.value > 0)

const finalPrice = computed(() => {
  if (!hasDiscount.value) return basePrice.value
  return Math.round(
    basePrice.value -
    (basePrice.value * discountPercent.value) / 100
  )
})

const savings = computed(() =>
  hasDiscount.value
    ? basePrice.value - finalPrice.value
    : 0
)

/* ================= CASHBACK ================= */

const cashbackPercent = computed(() =>
  props.product?.promotions?.cashback?.percent || 0
)

const hasCashback = computed(() => cashbackPercent.value > 0)

const cashbackAmount = computed(() =>
  hasCashback.value
    ? Math.round((finalPrice.value * cashbackPercent.value) / 100)
    : 0
)

/* ================= INSTALLMENT ================= */

const installmentMonths = computed(() =>
  props.product?.promotions?.deal?.months || 0
)

const hasInstallment = computed(() =>
  installmentMonths.value > 0
)

/* ================= FORMATTERS ================= */

const formattedBasePrice = computed(() =>
  basePrice.value.toLocaleString() + " сум"
)

const formattedFinalPrice = computed(() =>
  finalPrice.value.toLocaleString() + " сум"
)

const formattedSavings = computed(() =>
  savings.value.toLocaleString() + " сум"
)

const formattedCashback = computed(() =>
  cashbackAmount.value.toLocaleString() + " сум"
)

/* ================= RATING ================= */

const userRating = ref(0)
const hoverRating = ref(0)

const displayRating = computed(() => {
  if (hoverRating.value) return hoverRating.value
  if (userRating.value) return userRating.value
  return Math.round(props.rating)
})

/* ================= FAVORITES & CART ================= */

const isFavorite = computed(() =>
  favoritesStore.isFavorite(props.product.id)
)

const inCart = computed(() =>
  cartStore.inCart(props.product.id)
)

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

/* ================= ACTIONS ================= */

const toggleFavorite = () => {
  const wasFavorite = favoritesStore.isFavorite(props.product.id)

  favoritesStore.toggle(props.product)

  showToast(
    wasFavorite
      ? "Удалено из избранного"
      : "Добавлено в избранное"
  )
}

const addToCart = () => {
  if (!cartStore.inCart(props.product.id)) {
    cartStore.add(props.product)
    showToast("Добавлено в корзину")
  }
}

const setRating = (value) => {
  userRating.value = value
  showToast(`Вы поставили ${value} из 5`)
}
</script>

<template>
  <div class="product-info">

    <!-- TITLE -->
    <h1 class="title">
      {{ title }}
    </h1>

    <!-- ⭐ RATING -->
    <div class="rating">
      <div class="stars">
        <Star
          v-for="i in 5"
          :key="i"
          class="star"
          :class="{ active: i <= displayRating }"
          @mouseenter="hoverRating = i"
          @mouseleave="hoverRating = 0"
          @click="setRating(i)"
        />
      </div>

      <span class="rating-text">
        {{ displayRating }} · {{ reviewsCount }} отзывов
      </span>
    </div>

    <!-- 💰 PRICE BLOCK -->
    <div class="price-wrapper">

      <!-- Старая цена -->
      <div
        v-if="hasDiscount"
        class="old-price"
      >
        {{ formattedBasePrice }}
      </div>

      <!-- Финальная цена -->
      <div class="final-price">
        {{ formattedFinalPrice }}
      </div>

      <!-- Экономия -->
      <div
        v-if="hasDiscount"
        class="savings"
      >
        Экономия {{ formattedSavings }}
      </div>

      <!-- Бейджи -->
      <div class="promo-badges">

        <span
          v-if="hasDiscount"
          class="badge sale"
        >
          -{{ discountPercent }}%
        </span>

        <span
          v-if="hasCashback"
          class="badge cashback"
        >
          Кэшбек {{ cashbackPercent }}% · {{ formattedCashback }}
        </span>

        <span
          v-if="hasInstallment"
          class="badge installment"
        >
          {{ installmentMonths }} мес 0%
        </span>

      </div>

    </div>

    <!-- ACTIONS -->
    <div class="actions">
      <button
        class="btn primary"
        @click="addToCart"
        :disabled="inCart"
      >
        <ShoppingCart />
        {{ inCart ? "В корзине" : "Добавить в корзину" }}
      </button>

      <button
        class="btn icon favorite"
        :class="{ active: isFavorite }"
        @click="toggleFavorite"
        title="В избранное"
      >
        <Heart />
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
/* ===== WRAPPER ===== */
.product-info {
  max-width: 520px;
}

/* ===== TITLE ===== */
.title {
  font-size: 28px;
  font-weight: 600;
  color: #111827;
}

:root.dark .title {
  color: #ffffff;
}

/* ===== RATING ===== */
.rating {
  margin-top: 14px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.stars {
  display: flex;
  gap: 6px;
}

.star {
  width: 22px;
  height: 22px;
  cursor: pointer;
  color: #d1d5db;
  transition: color .15s ease, transform .15s ease;
}

.star:hover {
  transform: scale(1.15);
}

.star.active {
  color: #fbbf24;
}

.rating-text {
  font-size: 14px;
  color: #64748b;
}

/* ================= PRICE BLOCK ================= */

.price-wrapper {
  margin-top: 28px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.old-price {
  font-size: 16px;
  color: #94a3b8;
  text-decoration: line-through;
}

.final-price {
  font-size: 32px;
  font-weight: 700;
  color: #111827;
}

:root.dark .final-price {
  color: #ffffff;
}

.savings {
  font-size: 14px;
  font-weight: 600;
  color: #16a34a;
}

/* ===== PROMO BADGES ===== */

.promo-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 8px;
}

.badge {
  font-size: 12px;
  font-weight: 600;
  padding: 6px 10px;
  border-radius: 8px;
}

.badge.sale {
  background: #fee2e2;
  color: #dc2626;
}

.badge.cashback {
  background: #dcfce7;
  color: #16a34a;
}

.badge.installment {
  background: #e0f2fe;
  color: #0284c7;
}

/* ===== DARK BADGES ===== */

:root.dark .badge.sale {
  background: #7f1d1d;
  color: #fecaca;
}

:root.dark .badge.cashback {
  background: #14532d;
  color: #bbf7d0;
}

:root.dark .badge.installment {
  background: #0c4a6e;
  color: #bae6fd;
}

/* ================= ACTIONS ================= */

.actions {
  margin-top: 32px;
  display: flex;
  gap: 14px;
}

/* ===== BUTTON BASE ===== */

.btn {
  display: flex;
  align-items: center;
  gap: 10px;
  height: 54px;
  padding: 0 22px;
  border-radius: 14px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  border: none;
  transition: all .2s ease;
}

/* ===== PRIMARY ===== */

.btn.primary {
  background: #2563eb;
  color: #ffffff;
}

.btn.primary:hover {
  background: #1d4ed8;
  transform: translateY(-2px);
}

.btn.primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

/* ===== ICON BUTTON ===== */

.btn.icon {
  width: 60px;
  height: 54px;
  justify-content: center;
  background: #f1f5f9;
  color: #475569;
}

.btn.icon svg {
  width: 34px;
  height: 34px;
  transition: transform .2s ease, color .2s ease;
}

/* ===== FAVORITE ===== */

.btn.icon.favorite.active {
  color: #ef4444;
}

.btn.icon.favorite.active svg {
  transform: scale(1.15);
  filter: drop-shadow(0 0 8px rgba(239,68,68,.55));
}

.btn.icon.favorite:hover svg {
  transform: scale(1.1);
}

/* ===== DARK MODE BUTTONS ===== */

:root.dark .btn.icon {
  background: #1f2937;
  color: #cbd5e1;
}

:root.dark .btn.icon.favorite.active {
  color: #f87171;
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
  font-weight: 600;
  z-index: 1000;
  box-shadow: 0 12px 30px rgba(0,0,0,.35);
}

:root.dark .toast {
  background: #1e293b;
}

/* ===== TOAST ANIMATION ===== */

.toast-enter-active,
.toast-leave-active {
  transition: all .25s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(20px);
}
</style>
