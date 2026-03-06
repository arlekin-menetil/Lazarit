<script setup>
import { ref, computed, nextTick, onMounted } from "vue"
import { useRouter, useRoute } from "vue-router"
import { ChevronLeft, ChevronRight } from "lucide-vue-next"
import { brandsByCategory } from "@/data/brands/brands"

const router = useRouter()
const route = useRoute()

/* ================= BRANDS ================= */
const brands = computed(() => {
  const map = new Map()

  Object.values(brandsByCategory).forEach(list => {
    list.forEach(brand => {
      if (brand.popular && !map.has(brand.slug)) {
        map.set(brand.slug, brand)
      }
    })
  })

  return Array.from(map.values())
})

/* ================= ACTIVE BRAND ================= */
/* 🔥 ВАЖНО: route.query.brand */
const activeBrand = computed(() => {
  if (!route.query.brand) return null

  // может быть массив (если мультивыбор)
  return Array.isArray(route.query.brand)
    ? route.query.brand[0]
    : route.query.brand
})

/* ================= CATEGORY ================= */
const getValidCategory = () => {
  if (route.params.category) return route.params.category
  return Object.keys(brandsByCategory)[0]
}

/* ================= NAVIGATION ================= */
const goToBrand = (brand) => {
  router.push({
    name: "catalog-items",
    params: {
      category: getValidCategory()
    },
    query: {
      brand: brand.slug.toLowerCase() // ✅ ИМЕННО brand
    }
  })
}

/* ================= CAROUSEL ================= */
const container = ref(null)
const page = ref(0)
const visibleCards = 6
const pageWidth = ref(0)

const totalPages = computed(() =>
  Math.ceil(brands.value.length / visibleCards)
)

onMounted(async () => {
  await nextTick()
  const card = container.value?.children[0]
  if (!card) return
  pageWidth.value = (card.offsetWidth + 20) * visibleCards
})

const scrollToPage = () => {
  container.value?.scrollTo({
    left: page.value * pageWidth.value,
    behavior: "smooth"
  })
}

const goToPage = (p) => {
  page.value = p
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
</script>


<template>
  <section class="brands-section max-w-7xl mx-auto relative select-none">

    <div class="header">
      <h2>Популярные бренды</h2>
    </div>

    <!-- ARROWS -->
    <button class="arrow left" @click="prevPage">
      <ChevronLeft />
    </button>

    <button class="arrow right" @click="nextPage">
      <ChevronRight />
    </button>

    <!-- CAROUSEL -->
    <div ref="container" class="carousel">
      <div
        v-for="brand in brands"
        :key="brand.slug"
        class="brand-card"
        :class="{ active: activeBrand === brand.slug }"
        @click="goToBrand(brand)"
      >
        {{ brand.name }}
      </div>
    </div>

    <!-- DOTS -->
    <div class="dots">
      <span
        v-for="i in totalPages"
        :key="i"
        :class="['dot', { active: page === i - 1 }]"
        @click="goToPage(i - 1)"
      />
    </div>

  </section>
</template>

<style scoped>

/* ================= SECTION ================= */
.brands-section {
  margin-top: 48px;
  padding-top: 24px;
  padding-bottom: 64px;
  color: #0f172a;
  position: relative;
}

:root.dark .brands-section {
  color: #e5e7eb;
}

/* ================= HEADER ================= */
.header {
  margin-bottom: 20px;
  padding: 0 24px;
}

/* ================= CAROUSEL ================= */
.carousel {
  display: flex;
  gap: 20px;
  overflow: hidden;
  scroll-behavior: smooth;
  padding-top: 16px;
  padding-bottom: 32px;
}

/* ================= CARD ================= */
.brand-card {
  flex: 0 0 auto;
  width: 180px;
  height: 90px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 14px;

  display: flex;
  align-items: center;
  justify-content: center;

  font-weight: 600;
  cursor: pointer;

  transition: all .25s ease;
}

.brand-card:hover {
  transform: translateY(-6px);
  border-color: rgba(59,130,246,.45);
  box-shadow:
    0 14px 36px rgba(59,130,246,.28),
    0 0 0 1px rgba(59,130,246,.25);
}

/* 🔥 ACTIVE BRAND */
.brand-card.active {
  background: #2563eb;
  color: #ffffff;
  border-color: #2563eb;
  box-shadow: 0 12px 30px rgba(37,99,235,.35);
}

:root.dark .brand-card {
  background: #1a2433;
  border-color: #2a3242;
}

:root.dark .brand-card.active {
  background: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}

/* ================= ARROWS ================= */
.arrow {
  position: absolute;
  top: 100px;

  width: 52px;
  height: 52px;
  border-radius: 50%;
  background: #ffffff;
  border: none;

  display: flex;
  align-items: center;
  justify-content: center;

  cursor: pointer;
  z-index: 10;

  opacity: 0;
  pointer-events: none;

  box-shadow:
    0 10px 25px rgba(0,0,0,.18),
    inset 0 0 0 1px rgba(15,23,42,.08);

  transform: scale(0.9);
  transition: .25s ease;
}

.brands-section:hover .arrow {
  opacity: 1;
  pointer-events: auto;
  transform: scale(1);
}

.arrow svg {
  width: 22px;
  height: 22px;
  color: #0f172a;
}

.left { left: -26px; }
.right { right: -26px; }

:root.dark .arrow {
  background: #020617;
}
:root.dark .arrow svg {
  color: #ffffff;
}

/* ================= DOTS ================= */
.dots {
  margin-top: 24px;
  display: flex;
  justify-content: center;
  gap: 10px;
}

.dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: rgba(100,116,139,.35);
  cursor: pointer;
}

.dot.active {
  background: #3b82f6;
  transform: scale(1.4);
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .carousel {
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    padding-left: calc((100% - 180px) / 2);
    padding-right: calc((100% - 180px) / 2);
  }

  .brand-card {
    scroll-snap-align: center;
  }

  .arrow,
  .dots {
    display: none;
  }
}

</style>
