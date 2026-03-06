<script setup>
import { ref, computed, watch } from "vue"
import ProductCard from "@/components/ui/ProductCard.vue"
import { allProducts } from "@/data/categories/products"
import { useCatalogFilters } from "@/composable/useCatalogFilters"
import { useFavoritesStore } from "@/stores/favorites"
import { useCartStore } from "@/stores/cart"

/* ================= STORES ================= */
const favoritesStore = useFavoritesStore()
const cartStore = useCartStore()

/* ================= FILTERS ================= */
const { filters } = useCatalogFilters()

/* ================= CONST ================= */
const PER_PAGE = 8
const MAX_VISIBLE = 32

/* ================= STATE ================= */
const visibleCount = ref(PER_PAGE)
const currentPage = ref(1)
const isPaginating = ref(false)

/* ================= FILTERED PRODUCTS ================= */
const filteredProducts = computed(() => {
  const {
    category,
    sub,
    brands = [],
    search,
    price = {},
    flags = {}
  } = filters.value || {}

  return allProducts.filter(p => {

    /* CATEGORY (🔥 FIX FOR "all") */
    if (category && category !== "all" && p.category !== category)
      return false

    /* SUB */
    if (sub && p.sub !== sub)
      return false

    /* BRANDS */
    if (
      brands.length &&
      !brands.includes(String(p.brand).toLowerCase())
    )
      return false

    /* SEARCH */
    if (
      search &&
      !p.title?.toLowerCase().includes(search.toLowerCase())
    )
      return false

    /* PRICE */
    if (price.from != null && p.price < price.from)
      return false

    if (price.to != null && p.price > price.to)
      return false

    /* FLAGS */
    if (flags.is_hit  && !p.flags?.is_hit)
      return false

    if (flags.is_new  && !p.flags?.is_new)
      return false

    if (flags.is_sale && !p.flags?.is_sale)
      return false

    if (flags.is_gift && !p.flags?.is_gift)
      return false

    return true
  })
})

/* ================= RESET PAGINATION ================= */
watch(
  () => filters.value,
  () => {
    visibleCount.value = PER_PAGE
    currentPage.value = 1
    isPaginating.value = false
  },
  { deep: true }
)

/* ================= PAGINATION ================= */
const visibleProducts = computed(() =>
  filteredProducts.value.slice(0, visibleCount.value)
)

const paginationEnabled = computed(
  () => visibleCount.value >= MAX_VISIBLE
)

const totalPages = computed(() =>
  Math.ceil(visibleProducts.value.length / PER_PAGE)
)

const paginatedProducts = computed(() => {
  if (!paginationEnabled.value || !isPaginating.value) {
    return visibleProducts.value
  }

  const start = (currentPage.value - 1) * PER_PAGE
  return visibleProducts.value.slice(start, start + PER_PAGE)
})

/* ================= ACTIONS ================= */
const showMore = () => {
  if (visibleCount.value < MAX_VISIBLE) {
    visibleCount.value += PER_PAGE
  }
}

const changePage = (page) => {
  isPaginating.value = true
  currentPage.value = page
}

/* ================= STORE ACTIONS ================= */
const onAddToFavorites = (product) => {
  favoritesStore.toggle(product)
}

const onAddToCart = (product) => {
  cartStore.add(product)
}
</script>

<template>
  <div class="product-list">

    <TransitionGroup name="fade-slide" tag="div" class="product-grid">
      <ProductCard
        v-for="p in paginatedProducts"
        :key="p.id"
        :product="p"
        @add-to-favorites="onAddToFavorites"
        @add-to-cart="onAddToCart"
      />
    </TransitionGroup>

    <div
      v-if="!paginatedProducts.length"
      class="text-center text-gray-500 py-10"
    >
      Ничего не найдено
    </div>

    <div
      v-if="visibleCount < MAX_VISIBLE && filteredProducts.length > visibleCount"
      class="show-more-wrapper"
    >
      <button class="show-more" @click="showMore">
        Показать ещё
      </button>
    </div>

    <div
      v-if="paginationEnabled && totalPages > 1"
      class="pagination"
    >
      <button
        v-for="page in totalPages"
        :key="page"
        class="page-btn"
        :class="{ active: page === currentPage && isPaginating }"
        @click="changePage(page)"
      >
        {{ page }}
      </button>
    </div>

  </div>
</template>

<style scoped>
/* =====================================================
   GRID
===================================================== */
.product-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

@media (max-width: 1023px) {
  .product-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .product-grid {
    grid-template-columns: 1fr;
  }
}

/* =====================================================
   ANIMATION
===================================================== */
.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all .35s ease;
}
.fade-slide-enter-from {
  opacity: 0;
  transform: translateY(12px);
}
.fade-slide-leave-to {
  opacity: 0;
  transform: translateY(-12px);
}

/* =====================================================
   SHOW MORE
===================================================== */
.show-more-wrapper {
  display: flex;
  justify-content: center;
  margin-top: 28px;
}

.show-more {
  padding: 12px 28px;
  border-radius: 14px;
  background: #2563eb;
  color: #ffffff;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: all .2s ease;
}

.show-more:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

/* =====================================================
   PAGINATION (FIXED COLORS)
===================================================== */
.pagination {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-top: 28px;
}

.page-btn {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  border: 1px solid #e5e7eb;
  background: #ffffff;
  font-size: 14px;
  font-weight: 600;
  color: #475569;
  cursor: pointer;
  transition: all .2s ease;
}

.page-btn:hover {
  background: #f1f5f9;
  border-color: #cbd5f5;
  color: #2563eb;
}

.page-btn.active {
  background: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}

/* DARK MODE */
:root.dark .page-btn {
  background: #0b1220;
  border-color: #1f2a3a;
  color: #cbd5e1;
}

:root.dark .page-btn:hover {
  background: #111827;
  color: #60a5fa;
}

:root.dark .page-btn.active {
  background: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}

/* =====================================================
   TOAST
===================================================== */
.toast {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  padding: 12px 20px;
  border-radius: 14px;
  font-weight: 600;
  color: #ffffff;
  z-index: 100;
}

.toast.success {
  background: #16a34a;
}

.toast.info {
  background: #2563eb;
}

.toast-enter-active,
.toast-leave-active {
  transition: all .3s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translate(-50%, 10px);
}
</style>