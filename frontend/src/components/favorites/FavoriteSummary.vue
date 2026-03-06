<script setup>
import { computed, onMounted, ref } from "vue"
import { useFavoritesStore } from "@/stores/favorites"

import FavoriteGrid from "@/components/favorites/FavoriteGrid.vue"
import FavoriteEmpty from "@/components/favorites/FavoriteEmpty.vue"
import FavoriteClearModal from "@/components/favorites/FavoriteClearModal.vue"
import FavoriteToast from "@/components/favorites/FavoriteToast.vue"
import FavoriteSummary from "@/components/favorites/FavoriteSummary.vue"

const favorites = useFavoritesStore()

const showModal = ref(false)
const showToast = ref(false)

onMounted(() => {
  favorites.load()
})

const isEmpty = computed(() => favorites.count === 0)

const confirmClear = () => {
  favorites.clear()
  showModal.value = false
  showToast.value = true
}
</script>

<template>
  <section class="favorites-page container py-8">
    <!-- TITLE -->
    <h1 class="page-title">Избранное</h1>

    <!-- EMPTY STATE (ВСЕГДА ПО ЦЕНТРУ) -->
    <div v-if="isEmpty" class="empty-wrapper">
      <FavoriteEmpty />
    </div>

    <!-- CONTENT -->
    <div v-else class="layout">
      <!-- LEFT -->
      <div class="content">
        <FavoriteGrid />
      </div>

      <!-- RIGHT -->
      <FavoriteSummary @clear="showModal = true" />
    </div>

    <!-- MODAL -->
    <FavoriteClearModal
      v-if="showModal"
      @confirm="confirmClear"
      @cancel="showModal = false"
    />

    <!-- TOAST -->
    <FavoriteToast
      v-if="showToast"
      @close="showToast = false"
    />
  </section>
</template>

<style scoped>
/* ======================
   PAGE
====================== */
.favorites-page {
  position: relative;
  min-height: calc(100vh - 160px); /* стабильное центрирование */
}

.page-title {
  font-size: 28px;
  font-weight: 600;
  margin-bottom: 32px;
  color: #0f172a;
}

/* ======================
   EMPTY STATE CENTER
====================== */
.empty-wrapper {
  min-height: 60vh;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* ======================
   LAYOUT (WHEN NOT EMPTY)
====================== */
.layout {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 24px;
}

@media (max-width: 1024px) {
  .layout {
    grid-template-columns: 1fr;
  }
}

/* ======================
   DARK MODE
====================== */
:root.dark .page-title {
  color: #e5e7eb;
}
</style>