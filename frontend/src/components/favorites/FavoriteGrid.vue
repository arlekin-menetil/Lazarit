<script setup>
import { useFavoritesStore } from "@/stores/favorites"
import FavoriteCard from "./FavoriteCard.vue"

const favorites = useFavoritesStore()
</script>

<template>
  <section class="favorites-grid">
    <FavoriteCard
      v-for="item in favorites.favorites"
      :key="item.id"
      :product="item"
    />
  </section>
</template>

<style scoped>
/* ======================
   GRID WRAPPER
====================== */
.favorites-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}

/* ======================
   BREAKPOINTS
====================== */
@media (max-width: 1280px) {
  .favorites-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 900px) {
  .favorites-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 520px) {
  .favorites-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }
}
</style>