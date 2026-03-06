<script setup>
import { computed } from "vue"
import { useRoute } from "vue-router"

import CatalogSidebar from "@/components/catalog/CatalogSidebar.vue"
import ProductList from "@/components/catalog/ProductList.vue"

const route = useRoute()

/* ===============================
   HELPERS
=============================== */
const humanize = (value) => {
  if (!value) return ""
  return value
    .replaceAll("-", " ")
    .replace(/\b\w/g, (l) => l.toUpperCase())
}

/* ===============================
   TITLE
=============================== */
const title = computed(() => {
  return (
    humanize(route.query.sub) ||
    humanize(route.params.category) ||
    "Каталог товаров"
  )
})
</script>

<template>
  <section class="catalog-page">
    <div class="catalog-container">

      <h1 class="catalog-title">
        {{ title }}
      </h1>

      <div class="catalog-layout">

        <!-- SIDEBAR -->
        <aside class="catalog-sidebar">
          <CatalogSidebar />
        </aside>

        <!-- PRODUCT LIST -->
        <main class="catalog-content">
          <ProductList />
        </main>

      </div>
    </div>
  </section>
</template>


<style scoped>
/* ===============================
   PAGE
=============================== */
.catalog-page {
  min-height: 100vh;
  background: #ffffff;
  color: #111827;
}

:root.dark .catalog-page {
  background: #0d1520;
  color: #ffffff;
}

/* ===============================
   CONTAINER
=============================== */
.catalog-container {
  max-width: 1600px;
  margin: 0 auto;
  padding: 24px 16px 32px;
}

/* ===============================
   TITLE
=============================== */
.catalog-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 24px;
}

/* ===============================
   LAYOUT
=============================== */
.catalog-layout {
  display: flex;
  gap: 24px;
}

/* ===============================
   SIDEBAR
=============================== */
.catalog-sidebar {
  width: 260px;
  flex-shrink: 0;
}

/* ===============================
   CONTENT
=============================== */
.catalog-content {
  flex: 1;
  min-width: 0;
}

/* ===============================
   RESPONSIVE
=============================== */
@media (max-width: 1024px) {
  .catalog-layout {
    flex-direction: column;
  }

  .catalog-sidebar {
    width: 100%;
  }
}

@media (max-width: 640px) {
  .catalog-container {
    padding: 16px 12px 24px;
  }

  .catalog-title {
    font-size: 20px;
    margin-bottom: 16px;
  }
}
</style>
