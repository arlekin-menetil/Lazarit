<script setup>
import { computed } from "vue"
import { useRoute } from "vue-router"

import ProductGallery from "@/components/product/ProductGallery.vue"
import ProductInfo from "@/components/product/ProductInfo.vue"
import ProductTabs from "@/components/product/ProductTabs.vue"

import { getProductBySlug } from "@/data/categories/products"
import {
  getRatingStats,
  getReviewsBySlug,
} from "@/data/productReviews"

/* ================= ROUTE ================= */
const route = useRoute()

/* ================= PRODUCT ================= */
const product = computed(() => {
  return getProductBySlug(route.params.slug)
})

/* ================= REVIEWS & RATING ================= */
const ratingStats = computed(() => {
  if (!product.value) {
    return { rating: 0, count: 0 }
  }

  return getRatingStats(product.value.slug)
})

const reviews = computed(() => {
  if (!product.value) return []
  return getReviewsBySlug(product.value.slug)
})
</script>

<template>
  <!-- PRODUCT FOUND -->
  <section v-if="product" class="product-page">

    <!-- HERO -->
    <div class="product-hero">

      <!-- GALLERY -->
      <ProductGallery
        :images="product.details?.images || []"
      />

      <!-- INFO -->
      <ProductInfo
        :product="product"
        :rating="ratingStats.rating"
        :reviews-count="ratingStats.count"
      />

    </div>

    <!-- TABS -->
    <ProductTabs
      :slug="product.slug"
      :description="product.details?.description"
      :specs="product.details?.specs"
      :reviews="reviews"
    />

  </section>

  <!-- PRODUCT NOT FOUND -->
  <section v-else class="product-not-found">
    <h2>Товар не найден</h2>
    <p>Возможно, ссылка устарела или товар удалён</p>
  </section>
</template>

<style scoped>
.product-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 60px 20px 100px;
}

/* HERO */
.product-hero {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 80px;
  align-items: start;
}

/* NOT FOUND */
.product-not-found {
  padding: 120px 20px;
  text-align: center;
  color: #64748b;
}

/* MOBILE */
@media (max-width: 900px) {
  .product-hero {
    grid-template-columns: 1fr;
    gap: 40px;
  }
}
</style>
