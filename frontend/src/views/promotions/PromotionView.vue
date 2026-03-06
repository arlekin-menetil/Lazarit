<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from "vue"
import { useRoute, useRouter } from "vue-router"
import {
  Calendar,
  ArrowLeft,
  CheckCircle,
  Clock,
  ShoppingCart,
  Heart,
} from "lucide-vue-next"

import { usePromotions } from "@/composable/usePromotions"
import { useCartStore } from "@/stores/cart"
import { useFavoritesStore } from "@/stores/favorites"
import { allProducts } from "@/data/categories/products"
import { productDetails } from "@/data/productDetails"
import { formatDate } from "@/utils/date"

/* ================= ROUTER ================= */
const route = useRoute()
const router = useRouter()

/* ================= STORES ================= */
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

onMounted(() => {
  cartStore.load?.()
  favoritesStore.load?.()
})

/* ================= TOAST ================= */
const toastMessage = ref("")
let toastTimer = null

const showToast = (msg) => {
  toastMessage.value = msg
  clearTimeout(toastTimer)
  toastTimer = setTimeout(() => {
    toastMessage.value = ""
  }, 1500)
}

/* ================= PROMOTION ================= */
const {
  promotion,
  loading,
  error,
  loadPromotion,
} = usePromotions()

watch(
  () => route.params.slug,
  (slug) => {
    if (!slug) {
      router.push("/promotions")
      return
    }
    loadPromotion(slug)
  },
  { immediate: true }
)

/* ================= IMAGE ================= */
const getImage = (product) => {
  const details = productDetails?.[product.slug]
  if (details?.images?.length) return details.images[0]
  if (product?.image) return product.image
  return "/img/placeholder-product.png"
}

/* ================= COUNTDOWN ================= */
const timeLeft = ref({ d: 0, h: 0, m: 0 })
let timer = null

const isExpired = computed(() => {
  if (!promotion.value?.endsAt) return false
  return new Date(promotion.value.endsAt).getTime() <= Date.now()
})

const updateCountdown = () => {
  if (!promotion.value?.endsAt) return

  const diff = new Date(promotion.value.endsAt).getTime() - Date.now()

  if (diff <= 0) {
    timeLeft.value = { d: 0, h: 0, m: 0 }
    clearInterval(timer)
    return
  }

  timeLeft.value = {
    d: Math.floor(diff / 86400000),
    h: Math.floor((diff / 3600000) % 24),
    m: Math.floor((diff / 60000) % 60),
  }
}

watch(
  () => promotion.value?.endsAt,
  (val) => {
    if (!val) return
    updateCountdown()
    clearInterval(timer)
    timer = setInterval(updateCountdown, 60000)
  },
  { immediate: true }
)

onUnmounted(() => {
  if (timer) clearInterval(timer)
})

/* ================= PRODUCTS ================= */

const promoProducts = computed(() => {
  if (!promotion.value) return []

  const promoSlugs = promotion.value.products || []
  const promoDiscount = promotion.value.discount || 0

  return allProducts
    .filter(p => promoSlugs.includes(p.slug))
    .map(p => {

      const productDiscount = p.promotions?.discount?.percent || 0
      const cashback = p.promotions?.cashback?.percent || 0

      const finalDiscount = promoDiscount || productDiscount

      const promoPrice = finalDiscount
        ? Math.round(p.price * (1 - finalDiscount / 100))
        : p.price

      return {
        ...p,
        originalPrice: p.price,
        promoPrice,
        hasDiscount: finalDiscount > 0,
        discountPercent: finalDiscount,
        cashbackPercent: cashback,
        isSale: p.flags?.is_sale || false,
      }
    })
})

/* ================= NAVIGATION ================= */

const goToCatalog = () => {
  const first = promoProducts.value[0]
  const category = first?.category || "all"

  router.push({
    name: "catalog-items",
    params: { category },
  })
}

/* ================= ACTIONS ================= */

const addToCart = (product) => {
  cartStore.add(product)
  showToast("Добавлено в корзину")
}

const toggleFavorite = (product) => {
  favoritesStore.toggle(product)
  showToast(
    favoritesStore.isFavorite(product.id)
      ? "Добавлено в избранное"
      : "Удалено из избранного"
  )
}
</script>

<template>
  <div v-if="loading" class="container mt-10">
    Загрузка акции…
  </div>

  <div v-else-if="error" class="container mt-10">
    Акция не найдена
  </div>

  <section v-else-if="promotion" class="promo-page">

    <!-- BACK -->
    <div class="container mt-6">
      <button class="back-btn" @click="router.push('/promotions')">
        <ArrowLeft class="w-4 h-4" />
        Все акции
      </button>
    </div>

    <!-- HERO -->
    <div class="promo-hero">
      <img :src="promotion.image" class="promo-bg" />
      <div class="promo-gradient"></div>

      <div class="container hero-inner">
        <div class="promo-hero-row">
          <div class="hero-left">
            <h1>{{ promotion.title }}</h1>
            <p class="subtitle">{{ promotion.subtitle }}</p>
          </div>

          <div class="hero-right">
            <div class="period">
              <Calendar />
              <span>До {{ formatDate(promotion.endsAt) }}</span>
            </div>

            <div class="countdown">
              <Clock />
              <strong v-if="!isExpired">
                Осталось {{ timeLeft.d }}д {{ timeLeft.h }}ч {{ timeLeft.m }}м
              </strong>
              <strong v-else class="expired">
                Акция завершена
              </strong>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- BODY -->
    <div class="container promo-body">

      <!-- DESCRIPTION -->
      <section class="promo-section center">
        <h2>Описание акции</h2>
        <p>{{ promotion.description }}</p>
      </section>

      <!-- CONDITIONS -->
      <section class="promo-section center">
        <h2>Условия</h2>

        <div class="conditions-grid">
          <div
            v-for="c in promotion.conditions"
            :key="c"
            class="condition-card"
          >
            <CheckCircle />
            <span>{{ c }}</span>
          </div>
        </div>
      </section>

      <!-- PRODUCTS -->
      <section class="promo-section center">
        <h2>Товары по акции</h2>

        <div class="carousel">

          <div
            v-for="item in promoProducts"
            :key="item.id"
            class="card"
          >

            <!-- BADGES -->
            <div class="badges">

              <div
                v-if="item.hasDiscount"
                class="badge discount"
              >
                -{{ item.discountPercent }}%
              </div>

              <div
                v-if="item.cashbackPercent"
                class="badge cashback"
              >
                Кэшбэк {{ item.cashbackPercent }}%
              </div>

              <div
                v-if="item.isSale && !item.hasDiscount"
                class="badge sale"
              >
                Выгодно
              </div>

            </div>

            <!-- IMAGE -->
            <router-link :to="`/product/${item.slug}`">
              <img :src="getImage(item)" class="card-img" />
            </router-link>

            <p class="card-category">
              {{ item.category }}
            </p>

            <!-- TITLE -->
            <router-link :to="`/product/${item.slug}`">
              <h3 class="card-title">
                {{ item.title }}
              </h3>
            </router-link>

            <p class="card-desc">
              {{ item.sub }}
            </p>

            <!-- PRICE -->
            <div class="price-row">

              <div class="price-column">
                <p class="new-price">
                  {{ item.promoPrice.toLocaleString() }} сум
                </p>

                <p
                  v-if="item.hasDiscount"
                  class="old-price"
                >
                  {{ item.originalPrice.toLocaleString() }} сум
                </p>
              </div>

              <div class="icons-inline">
                <Heart
                  class="icon heart"
                  :class="{ active: favoritesStore.isFavorite(item.id) }"
                  @click.stop="toggleFavorite(item)"
                />
                <ShoppingCart
                  class="icon cart"
                  :class="{ active: cartStore.inCart(item.id) }"
                  @click.stop="addToCart(item)"
                />
              </div>

            </div>

          </div>

        </div>

        <!-- 🔥 КНОПКА ПЕРЕХОДА В КАТАЛОГ -->
        <div class="catalog-wrapper">
          <button
            class="catalog-btn"
            @click="goToCatalog"
          >
            Смотреть все товары в каталоге
          </button>
        </div>

      </section>

    </div>

    <!-- TOAST -->
    <transition name="fade">
      <div v-if="toastMessage" class="toast">
        {{ toastMessage }}
      </div>
    </transition>

  </section>
</template>

<style scoped>

/* ================= BASE ================= */
.container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 20px;
}

/* ================= BUTTONS ================= */
.back-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px;
  border-radius: 14px;
  font-size: 14px;
  font-weight: 600;
  color: #ffffff;
  background: linear-gradient(135deg, #3b82f6, #2563eb);
  border: 1px solid rgba(255,255,255,.18);
  box-shadow: 0 8px 22px rgba(37,99,235,.35);
  cursor: pointer;
  transition: all .2s ease;
}

.back-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 32px rgba(37,99,235,.45);
}

/* ================= HERO ================= */
.promo-hero {
  position: relative;
  height: 440px;
  max-width: 1600px;
  margin: 24px auto 72px;
  border-radius: 32px;
  overflow: hidden;
  box-shadow: 0 30px 80px rgba(0,0,0,.45);
  display: flex;
  align-items: center;
  color: #ffffff;
}

.promo-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: brightness(.75);
  z-index: 0;
}

.promo-gradient {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(
    90deg,
    rgba(0,0,0,.85) 0%,
    rgba(0,0,0,.65) 50%,
    transparent 100%
  );
}

.hero-inner {
  position: relative;
  z-index: 2;
  width: 100%;
}

.promo-hero-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 40px;
}

.hero-left h1 {
  font-size: 42px;
  font-weight: 800;
  margin-bottom: 10px;
}

.subtitle {
  font-size: 16px;
  opacity: .95;
  max-width: 520px;
}

.hero-right {
  display: flex;
  flex-direction: column;
  gap: 14px;
  text-align: right;
}

.period,
.countdown {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 15px;
}

.countdown strong {
  font-size: 20px;
  font-weight: 700;
}

.expired {
  color: #ef4444;
}

/* ================= CATALOG BUTTON ================= */
.catalog-wrapper {
  margin-top: 40px;
  display: flex;
  justify-content: center;
}

.catalog-btn {
  padding: 14px 28px;
  border-radius: 16px;
  font-weight: 600;
  font-size: 15px;
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  color: white;
  border: none;
  cursor: pointer;
  transition: all .25s ease;
  box-shadow: 0 12px 28px rgba(37,99,235,.35);
}

.catalog-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 18px 40px rgba(37,99,235,.45);
}

/* ================= BODY ================= */
.promo-body {
  display: flex;
  flex-direction: column;
  gap: 48px;
  padding-bottom: 120px;
}

.promo-section {
  background: rgba(15,22,33,.96);
  border: 1px solid #1f2a3a;
  border-radius: 28px;
  padding: 40px;
  box-shadow: 0 18px 40px rgba(0,0,0,.25);
}

.promo-section.center {
  text-align: center;
}

/* ================= CONDITIONS ================= */
.conditions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
}

.condition-card {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 18px;
  border-radius: 18px;
  background: #0f172a;
  border: 1px solid #1f2a3a;
}

/* ================= PRODUCTS ================= */
.carousel {
  display: flex;
  gap: 28px;
  justify-content: center;
  flex-wrap: wrap;
}

/* ================= CARD ================= */
.card {
  width: 290px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 18px;
  padding: 16px;
  position: relative;
  transition: all .25s ease;
}

.card:hover {
  transform: translateY(-6px);
  box-shadow: 0 0 34px rgba(37,99,235,.25);
}

/* ================= BADGES ================= */
.badges {
  position: absolute;
  top: 12px;
  left: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  z-index: 5;
}

.badge {
  padding: 4px 10px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  color: white;
}

.badge.discount {
  background: #ef4444;
}

.badge.cashback {
  background: #10b981;
}

.badge.sale {
  background: #f59e0b;
}

/* ================= CARD CONTENT ================= */
.card-img {
  width: 100%;
  height: 220px;
  object-fit: contain;
}

.card-category {
  font-size: 13px;
  opacity: .6;
}

.card-title {
  font-size: 18px;
  font-weight: 600;
  margin-top: 6px;
}

.card-desc {
  font-size: 14px;
  opacity: .7;
  margin: 6px 0 12px;
}

/* ================= PRICE ================= */
.price-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price-column {
  display: flex;
  flex-direction: column;
}

.new-price {
  font-size: 20px;
  font-weight: 700;
  color: #2563eb;
}

.old-price {
  font-size: 14px;
  color: #9ca3af;
  text-decoration: line-through;
}

/* ================= ICONS ================= */
.icons-inline {
  display: flex;
  gap: 12px;
}

.icon {
  width: 22px;
  height: 22px;
  cursor: pointer;
  transition: all .25s ease;
  color: #64748b;
}

.icon:hover {
  transform: scale(1.15);
}

.icon.heart.active {
  color: #ef4444;
}

.icon.cart.active {
  color: #2563eb;
}

/* ================= MOBILE ================= */
@media (max-width: 768px) {

  .promo-hero {
    height: auto;
    padding: 60px 0;
  }

  .promo-hero-row {
    flex-direction: column;
    align-items: flex-start;
    gap: 20px;
  }

  .hero-right {
    text-align: left;
  }

  .carousel {
    flex-wrap: nowrap;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
  }

  .card {
    scroll-snap-align: center;
    min-width: 290px;
  }
}

/* ================= LIGHT ================= */
:root:not(.dark) .promo-section,
:root:not(.dark) .condition-card {
  background: #ffffff;
  border-color: #e5e7eb;
}

</style>
