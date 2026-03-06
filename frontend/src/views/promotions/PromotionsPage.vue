<script setup>
import { ref, computed, onMounted } from "vue"

import PromoCard from "@/components/promotions/PromotionCard.vue"
import PromotionFilter from "@/components/promotions/PromotionFilter.vue"
import { usePromotions } from "@/composable/usePromotions"

/* =====================
   DATA
===================== */
const {
  promotions,
  loading,
  error,
  loadPromotions,
} = usePromotions()

/* =====================
   FILTERS
===================== */
const activeFilters = ref([])

/* =====================
   LOAD
===================== */
onMounted(loadPromotions)

/* =====================
   COMPUTED
===================== */
const filteredPromotions = computed(() => {
  if (!Array.isArray(promotions.value)) return []

  let list = [...promotions.value]

  /* фильтр по типу акции */
  if (activeFilters.value.length) {
    list = list.filter(p =>
      activeFilters.value.includes(p.type)
    )
  }

  /* сортировка: сначала те, что заканчиваются раньше */
  return list.sort((a, b) => {
    if (!a.endsAt) return 1
    if (!b.endsAt) return -1
    return new Date(a.endsAt) - new Date(b.endsAt)
  })
})
</script>

<template>
  <section class="container promo-page">
    <h1 class="page-title">Акции</h1>

    <div class="promo-layout">
      <!-- FILTER -->
      <PromotionFilter v-model="activeFilters" />

      <!-- LIST -->
      <div class="promo-list">
        <!-- LOADING -->
        <div v-if="loading" class="promo-state">
          Загрузка акций...
        </div>

        <!-- ERROR -->
        <div v-else-if="error" class="promo-state">
          Ошибка загрузки акций
        </div>

        <!-- CARDS -->
        <template v-else-if="filteredPromotions.length">
          <PromoCard
            v-for="promo in filteredPromotions"
            :key="promo.id || promo.slug"
            :promo="promo"
          />
        </template>

        <!-- EMPTY -->
        <div v-else class="promo-state">
          Акции по выбранным фильтрам не найдены
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* =====================
   LAYOUT
===================== */
.promo-page {
  padding: 40px 0 100px;
}

.page-title {
  font-size: 28px;
  font-weight: 800;
  margin-bottom: 28px;
}

/* =====================
   GRID
===================== */
.promo-layout {
  display: grid;
  grid-template-columns: 260px 1fr;
  gap: 32px;
  align-items: flex-start;
}

/* =====================
   LIST
===================== */
.promo-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(420px, 1fr));
  gap: 24px;
}

/* =====================
   STATES
===================== */
.promo-state {
  grid-column: 1 / -1;

  min-height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;

  font-size: 15px;
  font-weight: 500;
  color: #fff;

  background: rgba(15, 23, 42, 0.55);
  backdrop-filter: blur(10px);

  border: 1px solid rgba(255,255,255,.2);
  border-radius: 18px;

  box-shadow:
    0 10px 28px rgba(0,0,0,.4),
    inset 0 1px 0 rgba(255,255,255,.2);

  text-shadow: 0 2px 6px rgba(0,0,0,.6);
}

/* =====================
   MOBILE
===================== */
@media (max-width: 900px) {
  .promo-layout {
    grid-template-columns: 1fr;
  }

  .promo-list {
    grid-template-columns: 1fr;
  }

  .promo-state {
    min-height: 260px;
  }
}
</style>
