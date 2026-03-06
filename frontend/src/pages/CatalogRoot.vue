<script setup>
import { computed } from "vue"
import { useRouter, useRoute } from "vue-router"
import { useCatalogLayout } from "@/composable/useCatalogLayout"
import { catalogHeroMap } from "@/data/catalogHeroMap"
import { allProducts } from "@/data/categories/products"

const router = useRouter()
const route = useRoute()

const { category, loading, error } = useCatalogLayout()

/* ===============================
   SHOW VITRINE ONLY ON ROOT
=============================== */
const isRoot = computed(() => route.name === "catalog-root")

/* ===============================
   HERO IMAGE
=============================== */
const getHeroImage = slug =>
  `url("${catalogHeroMap[slug] || catalogHeroMap.default}")`

/* ===============================
   NAVIGATION → ITEMS
=============================== */
const goToCatalog = ({ sub, brand } = {}) => {
  router.push({
    name: "catalog-items",
    params: {
      category: route.params.category
    },
    query: {
      ...(sub ? { sub } : {}),
      ...(brand ? { brand } : {})
    }
  })
}

/* ===============================
   CATEGORY CARD IMAGE
=============================== */
const getCategoryImage = (categorySlug, itemSlug) =>
  `url("/layout/${categorySlug}/${itemSlug}.jpg")`

/* ===============================
   AVAILABLE BRANDS (ALIGNED)
=============================== */
const availableBrands = computed(() => {
  const map = new Map()

  allProducts
    .filter(p => p.category === category.value?.slug)
    .forEach(p => {
      const slug = String(p.brand).toLowerCase()
      if (!map.has(slug)) {
        map.set(slug, {
          name: p.brand,
          slug
        })
      }
    })

  return [...map.values()]
})
</script>


<template>
  <section class="catalog-layout">

    <!-- LOADING -->
    <div v-if="loading" class="hero hero-loading">
      <p>Загрузка…</p>
    </div>

    <!-- ERROR -->
    <div v-else-if="error" class="hero hero-loading">
      <p>{{ error }}</p>
    </div>

    <!-- ROOT VITRINE -->
    <template v-else-if="category && isRoot">

      <!-- HERO -->
      <div
        class="hero hero-image"
        :style="{ backgroundImage: getHeroImage(category.slug) }"
      >
        <div class="hero-inner">
          <h1 class="hero-title">{{ category.title }}</h1>
          <p class="hero-desc">{{ category.description }}</p>
        </div>
      </div>

      <!-- COMPONENTS -->
      <div class="block">
        <h2 class="block-title">Комплектующие</h2>

        <div class="grid grid-big">
          <button
            v-for="item in category.components"
            :key="item.slug"
            class="card card-image"
            :style="{ backgroundImage: getCategoryImage(category.slug, item.slug) }"
            @click="goToCatalog({ sub: item.slug })"
          >
            <span class="card-title">
              {{ item.title }}
            </span>
          </button>
        </div>
      </div>

      <!-- BRANDS -->
      <div v-if="availableBrands.length" class="block">
        <h2 class="block-title">Бренды</h2>

        <div class="brands">
          <button
            v-for="brand in availableBrands"
            :key="brand.slug"
            class="brand-card"
            @click="goToCatalog({ brand: brand.slug })"
          >
            <span class="brand-name">
              {{ brand.name }}
            </span>
          </button>
        </div>
      </div>

    </template>

  </section>
</template>



<style scoped>
/* ================= ОСНОВА ================= */
.catalog-layout {
  max-width: 1280px;
  margin: 0 auto;
  padding: 24px 16px 96px;
  color: #0f172a;
}

:root.dark .catalog-layout {
  color: #e5e7eb;
}

/* ================= HERO ================= */
.hero {
  width: 100%;
  height: 520px;
  position: relative;

  border: 1px solid #e5e7eb;
  border-radius: 24px;
  box-shadow: 0 18px 42px rgba(0,0,0,0.10);
  overflow: hidden;
}

.hero-loading {
  display: flex;
  align-items: center;
  justify-content: center;
  background: #ffffff;
}

:root.dark .hero {
  border-color: #1e293b;
  box-shadow: 0 20px 46px rgba(0,0,0,0.45);
}

/* ===== HERO IMAGE ===== */
.hero-image {
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.hero-image::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    to right,
    rgba(0,0,0,0.55),
    rgba(0,0,0,0.25),
    rgba(0,0,0,0.05)
  );
  border-radius: inherit;
  z-index: 1;
}

/* ===== HERO CONTENT (ВНИЗУ) ===== */
.hero-inner {
  position: absolute;
  bottom: 0;
  left: 0;

  z-index: 2;
  padding: 56px;
  max-width: 720px;
}

/* ================= TEXT ================= */
.hero-title {
  max-width: 720px;
  font-size: 38px;
  font-weight: 600;
  line-height: 1.15;
  color: #ffffff;
}

.hero-desc {
  margin-top: 16px;
  max-width: 720px;
  font-size: 16px;
  line-height: 1.65;
  color: #e5e7eb;
}

/* ================= BLOCK ================= */
.block {
  margin-top: 72px;
}

.block-title {
  font-size: 22px;
  font-weight: 600;
  margin-bottom: 28px;
  color: #020617;
}

:root.dark .block-title {
  color: #f8fafc;
}

/* ================= GRID ================= */
.grid {
  display: grid;
  gap: 24px;
}

.grid-big {
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
}

/* ================= COMPONENT CARD ================= */
.card {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 20px;
  padding: 26px 24px 28px;
  min-height: 170px;

  display: flex;
  align-items: flex-end;

  font-weight: 500;
  cursor: pointer;
  color: #020617;

  transition: transform .25s ease, box-shadow .25s ease;
}

.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 14px 34px rgba(0,0,0,0.14);
}

.card-title {
  font-size: 16px;
  font-weight: 600;
}

/* ================= CARD IMAGE ================= */
.card-image {
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  position: relative;
}

.card-image::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    to top,
    rgba(0,0,0,0.55),
    rgba(0,0,0,0.2),
    transparent
  );
  border-radius: inherit;
}

.card-image .card-title {
  position: relative;
  z-index: 1;
  color: #ffffff;
  text-shadow: 0 2px 8px rgba(0,0,0,.6);
}

:root.dark .card {
  background-color: #0f172a;
  border-color: #1e293b;
  color: #e5e7eb;
}

/* ================= BRANDS ================= */
.brands {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 22px;
}

.brand-card {
  min-height: 96px;
  padding: 22px;

  display: flex;
  align-items: center;
  justify-content: center;

  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);

  cursor: pointer;
  transition: transform .25s ease, box-shadow .25s ease;
}

.brand-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

.brand-name {
  font-size: 15px;
  font-weight: 600;
  color: #0f172a;
}

:root.dark .brand-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .brand-name {
  color: #e5e7eb;
}

/* ================= TABLET ================= */
@media (max-width: 1024px) {
  .catalog-layout {
    padding: 20px 16px 80px;
  }

  .hero {
    height: 420px;
  }

  .hero-inner {
    padding: 48px 40px;
  }

  .hero-title {
    font-size: 34px;
  }

  .hero-desc {
    font-size: 15px;
  }

  .grid-big {
    grid-template-columns: repeat(3, 1fr);
  }

  .brands {
    grid-template-columns: repeat(3, 1fr);
  }
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .catalog-layout {
    padding: 16px 12px 64px;
  }

  .hero {
    height: 320px;
  }

  .hero-inner {
    padding: 28px 20px;
  }

  .hero-title {
    font-size: 26px;
  }

  .hero-desc {
    font-size: 14px;
  }

  .block {
    margin-top: 48px;
  }

  .block-title {
    font-size: 18px;
    margin-bottom: 20px;
  }

  .grid-big {
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
  }

  .card {
    min-height: 140px;
    padding: 18px;
  }

  .card-title {
    font-size: 14px;
  }

  .brands {
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
  }

  .brand-card {
    min-height: 72px;
    padding: 14px;
  }

  .brand-name {
    font-size: 14px;
  }
}
</style>