<script setup>
import { ref, computed } from "vue"
import { useRouter } from "vue-router"
import { ChevronLeft, ChevronRight } from "lucide-vue-next"
import { allProducts } from "@/data/categories/products"

const router = useRouter()

/* ================= SLIDER ================= */
const slider = ref(null)

/* ================= IMAGE RESOLVER ================= */
const getImage = (item) => {
  if (item?.details?.images?.length) {
    return item.details.images[0]
  }
  if (item?.image) {
    return item.image
  }
  return "/img/placeholder-product.png"
}

/* ================= DATA ================= */
/* 🔥 теперь считаем "выгодными" правильно */
const promoProducts = computed(() =>
  allProducts
    .filter(p =>
      p.flags?.is_sale ||
      p.promotions?.discount?.percent ||
      p.promotions?.cashback?.percent
    )
    .slice(0, 8)
)

/* ================= SCROLL ================= */
const scroll = (dir) => {
  if (!slider.value) return

  slider.value.scrollBy({
    left: dir * 300,
    behavior: "smooth"
  })
}

/* ================= NAVIGATION ================= */

/* 🔥 Переход по SLUG */
const goToProduct = (slug) => {
  router.push({
    name: "product",
    params: { slug }
  })
}

/* 🔥 Переход в каталог с фильтром */
const goToCatalog = () => {
  router.push({
    name: "catalog-items",
    params: { category: "all" },
    query: { is_sale: "true" }
  })
}
</script>

<template>
  <section class="promo-section max-w-7xl mx-auto mt-16 select-none">

    <!-- HEADER -->
    <div class="header">
      <h2 class="text-xl font-semibold">Покупайте выгодно</h2>

      <router-link
        :to="{
          name: 'catalog-items',
          params: { category: 'all' },
          query: { is_sale: 'true' }
        }"
        class="show-all hidden sm:flex"
      >
        Смотреть все →
      </router-link>
    </div>

    <!-- WRAPPER -->
    <div class="promo-wrapper">

      <!-- ← -->
      <button class="arrow left hidden sm:flex" @click="scroll(-1)">
        <ChevronLeft />
      </button>

      <!-- → -->
      <button class="arrow right hidden sm:flex" @click="scroll(1)">
        <ChevronRight />
      </button>

      <!-- CAROUSEL -->
      <div ref="slider" class="promo-carousel">
        <div
          v-for="item in promoProducts"
          :key="item.id"
          class="promo-card"
          @click="goToProduct(item.slug)"
        >
          <img :src="getImage(item)" class="promo-img" />
          <p class="promo-title">{{ item.title }}</p>
        </div>
      </div>

    </div>

    <!-- MOBILE -->
    <div class="mt-6 flex justify-center sm:hidden">
      <router-link
        :to="{
          name: 'catalog-items',
          params: { category: 'all' },
          query: { is_sale: 'true' }
        }"
        class="show-all mobile"
      >
        Смотреть все →
      </router-link>
    </div>

  </section>
</template>

<style scoped>

/* ================= SECTION ================= */
.promo-section {
  color: #0f172a;
}
:root.dark .promo-section {
  color: #e5e7eb;
}

/* ================= HEADER ================= */
.header {
  margin-bottom: 16px;
  padding: 0 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

/* ================= WRAPPER ================= */
.promo-wrapper {
  position: relative;
}

/* ================= CAROUSEL ================= */
.promo-carousel {
  display: flex;
  gap: 20px;
  overflow: hidden;
  scroll-behavior: smooth;
  padding-top: 16px;
  padding-bottom: 32px;
}

/* ================= CARD ================= */
.promo-card {
  flex: 0 0 auto;
  width: 260px;
  background: #ffffff;
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid #e5e7eb;
  cursor: pointer;

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.promo-card:hover {
  transform: translateY(-6px);
  border-color: rgba(59,130,246,.45);
  box-shadow:
    0 14px 36px rgba(59,130,246,.28),
    0 0 0 1px rgba(59,130,246,.25);
}

:root.dark .promo-card {
  background: #1a2433;
  border-color: #2a3242;
}

/* ================= IMAGE BLOCK ================= */
.promo-card img {
  display: block;
}

/* 🔥 ОБНОВЛЕННАЯ ЛОГИКА КАРТИНКИ */
.promo-img {
  width: 100%;
  height: 190px;

  object-fit: contain;          /* 🔥 не обрезает */
  object-position: center;      /* 🔥 центрирует */

  background: #f8fafc;          /* аккуратный фон */
  padding: 12px;
}

:root.dark .promo-img {
  background: #111827;
}

/* ================= TITLE ================= */
.promo-title {
  padding: 14px 14px 16px;
  font-size: 15px;
  font-weight: 500;
  line-height: 1.3;
}

/* ================= ARROWS ================= */
.arrow {
  position: absolute;
  top: 110px;

  width: 52px;
  height: 52px;
  border-radius: 50%;

  background: #ffffff;
  border: none;
  cursor: pointer;

  display: flex;
  align-items: center;
  justify-content: center;

  color: #0f172a;

  opacity: 0;
  pointer-events: none;
  z-index: 10;

  box-shadow:
    0 10px 25px rgba(0,0,0,.18),
    inset 0 0 0 1px rgba(15,23,42,.08);

  transform: scale(.9);
  transition: .25s ease;
}

.arrow svg {
  width: 22px;
  height: 22px;
}

/* ПОЯВЛЕНИЕ */
.promo-wrapper:hover .arrow {
  opacity: 1;
  pointer-events: auto;
  transform: scale(1);
}

/* HOVER */
.arrow:hover {
  box-shadow:
    0 16px 36px rgba(0,0,0,.25),
    0 0 0 3px rgba(59,130,246,.25);
}

/* POSITIONS */
.left { left: -26px; }
.right { right: -26px; }

/* 🌙 DARK */
:root.dark .arrow {
  background: #020617;
  color: #3b82f6;
}

/* ================= SHOW ALL ================= */
.show-all {
  color: #2563eb;
  text-decoration: none;
  transition: .2s;
}

.show-all:hover {
  transform: translateX(2px);
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .promo-carousel {
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    padding-left: calc((100% - 260px) / 2);
    padding-right: calc((100% - 260px) / 2);
  }

  .promo-card {
    scroll-snap-align: center;
  }

  .arrow {
    display: none;
  }
}

</style>
