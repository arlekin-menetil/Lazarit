<script setup>
import { ref, computed, nextTick, onMounted } from "vue"
import { useRouter } from "vue-router"
import { ChevronLeft, ChevronRight, ShoppingCart, Heart } from "lucide-vue-next"
import { useFavoritesStore } from "@/stores/favorites"
import { useCartStore } from "@/stores/cart"
import { allProducts } from "@/data/categories/products"

/* ================= ROUTER ================= */
const router = useRouter()

/* ================= STORES ================= */
const favoritesStore = useFavoritesStore()
const cartStore = useCartStore()

onMounted(() => {
  favoritesStore.load?.()
  cartStore.load?.()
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

/* ================= IMAGE ================= */
const getImage = (item) => {
  if (item.details?.images?.length) {
    return item.details.images[0]
  }
  return item.image || "/img/placeholder-product.png"
}

/* ================= ITEMS (ONLY HITS) ================= */
const items = computed(() =>
  allProducts
    .filter(p => p.flags?.is_hit === true)
    .map(p => {
      const percent = p.promotions?.discount?.percent ?? null

      return {
        ...p,
        discount: percent,
        oldPrice: percent
          ? Math.round(p.price / (1 - percent / 100))
          : null
      }
    })
)

/* ================= ПЕРЕХОД В КАТАЛОГ ================= */
const goToAllHits = () => {
  router.push({
    name: "catalog-items",
    params: { category: "all" }, // 🔥 можешь заменить на нужную категорию
    query: { is_hit: "true" }
  })
}

/* ================= CAROUSEL ================= */
const container = ref(null)
const page = ref(0)
const visibleCards = 4
const pageWidth = ref(0)

const totalPages = computed(() =>
  Math.ceil(items.value.length / visibleCards)
)

onMounted(async () => {
  await nextTick()
  const card = container.value?.children[0]
  if (!card) return
  pageWidth.value = (card.offsetWidth + 20) * visibleCards
  scrollToPage()
})

const scrollToPage = () => {
  if (!container.value || !pageWidth.value) return
  container.value.scrollTo({
    left: page.value * pageWidth.value,
    behavior: "smooth"
  })
}

const goToPage = async (p) => {
  page.value = p
  await nextTick()
  scrollToPage()
}

const nextPage = () => {
  if (page.value < totalPages.value - 1) {
    goToPage(page.value + 1)
  }
}

const prevPage = () => {
  if (page.value > 0) {
    goToPage(page.value - 1)
  }
}

/* ================= ACTIONS ================= */
const toggleFavorite = (item) => {
  favoritesStore.toggle(item)
  showToast(
    favoritesStore.isFavorite(item.id)
      ? "Добавлено в избранное"
      : "Удалено из избранного"
  )
}

const addToCart = (item) => {
  cartStore.add(item)
  showToast("Добавлено в корзину")
}
</script>

<template>
  <section class="max-w-7xl mx-auto mt-12 relative select-none">

    <!-- HEADER -->
    <div class="flex items-center justify-between mb-4">
      <h2 class="text-xl font-semibold">Хиты продаж</h2>

      <!-- 🔥 DESKTOP BUTTON -->
      <button
        @click="goToAllHits"
        class="show-all-btn hidden sm:flex"
      >
        Показать все →
      </button>
    </div>

    <!-- LEFT ARROW -->
    <button @click="prevPage" class="arrow left-arrow">
      <ChevronLeft />
    </button>

    <!-- CAROUSEL -->
    <div ref="container" class="carousel">
      <div
        v-for="item in items"
        :key="item.id"
        class="card"
      >
        <div v-if="item.discount" class="discount-badge">
          -{{ item.discount }}%
        </div>

        <router-link
          :to="{ name: 'product', params: { slug: item.slug } }"
        >
          <img :src="getImage(item)" class="card-img" />
        </router-link>

        <p class="card-category">{{ item.category }}</p>

        <router-link
          :to="{ name: 'product', params: { slug: item.slug } }"
        >
          <h3 class="card-title">{{ item.title }}</h3>
        </router-link>

        <p class="card-desc">{{ item.brand }}</p>

        <div class="price-row">
          <div>
            <p v-if="item.oldPrice" class="old-price">
              {{ item.oldPrice.toLocaleString() }} сум
            </p>
            <p class="new-price">
              {{ item.price.toLocaleString() }} сум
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

    <!-- RIGHT ARROW -->
    <button @click="nextPage" class="arrow right-arrow">
      <ChevronRight />
    </button>

    <!-- DOTS -->
    <div class="indicators hidden sm:flex">
      <div
        v-for="i in totalPages"
        :key="i"
        class="dot"
        :class="{ active: page === i - 1 }"
        @click="goToPage(i - 1)"
      />
    </div>

    <!-- 🔥 MOBILE BUTTON -->
    <div class="mt-6 flex justify-center sm:hidden">
      <button
        @click="goToAllHits"
        class="show-all-btn mobile"
      >
        Показать все →
      </button>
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
/* ================= ОСНОВА ================= */
section {
  position: relative;
  color: #0f172a;
}

:root.dark section {
  color: #e5e7eb;
}

/* ================= CAROUSEL ================= */
.carousel {
  display: flex;
  gap: 20px;
  overflow: hidden;
}

/* ================= CARD ================= */
.card {
  flex: 0 0 auto;
  width: 290px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 18px;
  padding: 16px;
  position: relative;
  transition: 0.25s;
}

.card:hover {
  border-color: rgba(37,99,235,0.45);
  box-shadow: 0 0 22px rgba(37,99,235,0.18);
}

:root.dark .card {
  background: #131c28;
  border-color: #1f2736;
}

:root.dark .card:hover {
  border-color: rgba(59,130,246,0.55);
  box-shadow: 0 0 22px rgba(59,130,246,0.28);
}

.card-img {
  width: 100%;
  height: 230px;
  object-fit: contain;
}

.card-category { font-size: 14px; opacity: 0.6; }
.card-title { font-size: 18px; font-weight: 600; }
.card-desc { font-size: 14px; opacity: 0.7; margin: 6px 0 12px; }

/* ================= PRICE ================= */
.price-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.old-price {
  text-decoration: line-through;
  font-size: 14px;
  color: #94a3b8;
}

.new-price {
  font-size: 20px;
  font-weight: 700;
  color: #2563eb;
}

:root.dark .new-price {
  color: #3b82f6;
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
  color: #64748b;
  margin-top: 20px;

  transition:
    transform 0.25s ease,
    color 0.25s ease,
    filter 0.25s ease;
}

/* hover — БЕЗ свечения */
.icon:hover {
  transform: scale(1.08);
}

/* клик */
.icon:active {
  transform: scale(0.85);
}

/* ================= ACTIVE STATES ================= */

/* ❤️ избранное */
.icon.heart.active {
  color: #ef4444;
  filter:
    drop-shadow(0 0 6px rgba(239,68,68,0.65))
    drop-shadow(0 0 14px rgba(239,68,68,0.45));
}

/* 🛒 корзина */
.icon.cart.active {
  color: #2563eb;
  filter:
    drop-shadow(0 0 6px rgba(37,99,235,0.65))
    drop-shadow(0 0 14px rgba(37,99,235,0.45));
}

/* ================= DARK ================= */
:root.dark .icon {
  color: #cbd5e1;
}

:root.dark .icon.heart.active {
  color: #f87171;
  filter:
    drop-shadow(0 0 8px rgba(248,113,113,0.75));
}

:root.dark .icon.cart.active {
  color: #60a5fa;
  filter:
    drop-shadow(0 0 8px rgba(96,165,250,0.75));
}

/* ================= DISCOUNT BADGE ================= */
.discount-badge {
  position: absolute;
  top: 10px;
  left: 12px;
  padding: 4px 10px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  color: #fee2e2;
  background: linear-gradient(
    135deg,
    rgba(239,68,68,0.95),
    rgba(185,28,28,0.95)
  );
  box-shadow:
    0 0 12px rgba(239,68,68,0.45),
    inset 0 0 0 1px rgba(255,255,255,0.18);
}

/* ================= ARROWS (С ПОЯВЛЕНИЕМ) ================= */
.arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%) scale(0.9);

  width: 52px;
  height: 52px;
  border-radius: 50%;
  background: #ffffff;
  border: none;

  display: flex;
  align-items: center;
  justify-content: center;

  z-index: 10;
  cursor: pointer;

  /* 🔥 скрыты по умолчанию */
  opacity: 0;
  pointer-events: none;

  box-shadow:
    0 10px 25px rgba(0,0,0,0.18),
    inset 0 0 0 1px rgba(15,23,42,0.08);

  transition:
    opacity 0.25s ease,
    transform 0.25s ease,
    box-shadow 0.25s ease,
    background 0.25s ease;
}

.arrow svg {
  width: 22px;
  height: 22px;
  color: #0f172a;
}

/* 🔥 появление при наведении */
section:hover .arrow {
  opacity: 1;
  pointer-events: auto;
  transform: translateY(-50%) scale(1);
}

.arrow:hover {
  transform: translateY(-50%) scale(1.08);
  background: #f8fafc;
  box-shadow:
    0 16px 36px rgba(0,0,0,0.25),
    0 0 0 3px rgba(37,99,235,0.25);
}

:root.dark .arrow {
  background: #020617;
}

:root.dark .arrow svg {
  color: #ffffff;
}

.left-arrow { left: -26px; }
.right-arrow { right: -26px; }

/* ================= DOTS ================= */
.indicators {
  margin-top: 16px;
  display: flex;
  justify-content: center;
  gap: 10px;
}

.dot {
  width: 12px;
  height: 12px;
  background: rgba(100,116,139,0.35);
  border-radius: 50%;
  cursor: pointer;
}

.dot.active {
  background: #2563eb;
  transform: scale(1.35);
}

:root.dark .dot.active {
  background: #3b82f6;
}

/* ================= TOAST ================= */
.toast {
  position: fixed;
  top: 20px;
  right: 20px;
  background: #ffffff;
  color: #0f172a;
  padding: 12px 18px;
  border-radius: 12px;
  font-size: 14px;
  z-index: 9999;
  box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}

:root.dark .toast {
  background: #1e293b;
  color: #ffffff;
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .carousel {
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    padding-left: calc((100% - 290px) / 2);
    padding-right: calc((100% - 290px) / 2);
    gap: 0;
  }

  .card {
    scroll-snap-align: center;
    margin: 0 10px;
  }

  .arrow,
  .indicators {
    display: none !important;
  }
}
</style>