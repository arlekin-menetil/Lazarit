<script setup>
import { computed, onMounted, ref } from "vue"
import { useFavoritesStore } from "@/stores/favorites"

import FavoriteEmpty from "@/components/favorites/FavoriteEmpty.vue"
import FavoriteGrid from "@/components/favorites/FavoriteGrid.vue"
import FavoriteClearModal from "@/components/favorites/FavoriteClearModal.vue"
import FavoriteToast from "@/components/favorites/FavoriteToast.vue"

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

      <!-- RIGHT SUMMARY -->
      <aside class="summary">
        <div class="summary-card">
          <div class="row">
            <span>Товаров в избранном</span>
            <strong>{{ favorites.count }}</strong>
          </div>

          <div class="row status">
            <span>Статус</span>
            <span class="ok">В наличии</span>
          </div>

          <button class="clear-btn" @click="showModal = true">
            Очистить избранное
          </button>
        </div>
      </aside>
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
  min-height: calc(100vh - 160px);
}

.page-title {
  font-size: 28px;
  font-weight: 600;
  margin-bottom: 32px;
  color: #0f172a;
}

/* ======================
   EMPTY CENTER
====================== */
.empty-wrapper {
  min-height: 60vh;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* ======================
   LAYOUT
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
   SUMMARY — LIGHT MODE
====================== */
.summary-card {
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 20px;
  padding: 20px;
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.08);
}

.row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 14px;
  color: #475569;
  font-size: 14px;
}

.status .ok {
  color: #16a34a;
  font-weight: 600;
}

/* ======================
   CLEAR BUTTON — LIGHT
====================== */
.clear-btn {
  width: 100%;
  margin-top: 18px;
  padding: 12px;
  border-radius: 14px;

  background: #fee2e2;
  color: #b91c1c;
  border: none;

  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease, transform 0.12s ease;
}

.clear-btn:hover {
  background: #fecaca;
}

.clear-btn:active {
  transform: scale(0.97);
}

/* ======================
   DARK MODE
====================== */
:root.dark .page-title {
  color: #e5e7eb;
}

:root.dark .summary-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
}

:root.dark .row {
  color: #cbd5e1;
}

:root.dark .status .ok {
  color: #22c55e;
}

:root.dark .clear-btn {
  background: rgba(239, 68, 68, 0.15);
  color: #f87171;
}

:root.dark .clear-btn:hover {
  background: rgba(239, 68, 68, 0.25);
}
</style>