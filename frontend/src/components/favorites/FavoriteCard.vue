<script setup>
import { computed } from "vue"
import { Heart } from "lucide-vue-next"
import { useFavoritesStore } from "@/stores/favorites"

const props = defineProps({
  product: {
    type: Object,
    required: true
  }
})

const favorites = useFavoritesStore()

/* ================= IMAGE ================= */
const getImage = (item) => {
  if (item?.details?.images?.length) {
    return item.details.images[0]
  }
  return item?.image || "/img/placeholder-product.png"
}

/* ================= NORMALIZED FIELDS ================= */
const productName = computed(() => {
  return props.product?.name || props.product?.title || "Без названия"
})

const productSlug = computed(() => {
  return props.product?.slug || props.product?.id
})
</script>

<template>
  <div class="favorite-card">
    
    <!-- CARD CLICK -->
    <router-link
      :to="`/product/${productSlug}`"
      class="card-link"
    >
      <img
        :src="getImage(product)"
        :alt="productName"
        class="image"
      />

      <div class="info">
        <h3 class="title">
          {{ productName }}
        </h3>

        <div class="price">
          {{ product.price?.toLocaleString?.() || product.price }} сум
        </div>
      </div>
    </router-link>

    <!-- ACTION -->
    <button
      class="remove"
      @click.prevent="favorites.remove(product.id)"
    >
      <Heart class="icon" />
      Убрать
    </button>

  </div>
</template>

<style scoped>
/* ======================
   CARD
====================== */
.favorite-card {
  display: flex;
  flex-direction: column;
  padding: 16px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 10px 26px rgba(0, 0, 0, 0.06);
  transition:
    transform .2s ease,
    box-shadow .2s ease;
}

.favorite-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.12);
}

/* ======================
   LINK AREA
====================== */
.card-link {
  text-decoration: none;
  color: inherit;
  flex: 1;
}

/* ======================
   IMAGE
====================== */
.image {
  width: 100%;
  height: 160px;
  object-fit: contain;
  margin-bottom: 14px;
}

/* ======================
   INFO
====================== */
.info {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.title {
  font-size: 14px;
  font-weight: 600;
  color: #0f172a;
  line-height: 1.3;
}

.price {
  font-size: 16px;
  font-weight: 700;
  color: #0f172a;
}

/* ======================
   REMOVE BUTTON
====================== */
.remove {
  margin-top: 14px;
  padding: 10px 12px;
  border-radius: 12px;
  border: 1px solid #fecaca;
  background: #fff1f2;
  color: #dc2626;

  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;

  font-size: 14px;
  font-weight: 600;
  cursor: pointer;

  transition:
    background .15s ease,
    color .15s ease,
    border-color .15s ease;
}

.remove:hover {
  background: #fee2e2;
  border-color: #fca5a5;
}

.icon {
  width: 16px;
  height: 16px;
  fill: currentColor;
}

/* ======================
   DARK MODE
====================== */
:root.dark .favorite-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.45);
}

:root.dark .title,
:root.dark .price {
  color: #e5e7eb;
}

:root.dark .remove {
  background: rgba(239, 68, 68, 0.12);
  border-color: rgba(239, 68, 68, 0.3);
  color: #f87171;
}

:root.dark .remove:hover {
  background: rgba(239, 68, 68, 0.2);
}
</style>