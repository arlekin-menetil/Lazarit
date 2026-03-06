<script setup>
import { ref, computed, watch } from "vue"
import { stores as allStores } from "@/components/stores/stores.data"

import StoresHero from "@/components/stores/StoresHero.vue"
import StoresFilters from "@/components/stores/StoresFilters.vue"
import StoresList from "@/components/stores/StoresList.vue"
import StoresMap from "@/components/stores/StoresMap.vue"

const mapRef = ref(null)
const mapReady = ref(false)

const filters = ref({
  types: {
    shop: true,
    boutique: true,
    pickup: true
  }
})

const filteredStores = computed(() =>
  allStores.filter(s => filters.value.types[s.type])
)

watch(
  [filteredStores, mapReady],
  ([stores, ready]) => {
    if (!ready || !mapRef.value) return
    mapRef.value.setStores(stores)
  },
  { immediate: true }
)

const selectStore = (store) => {
  mapRef.value?.focusStore(store)
}
</script>

<template>
  <!-- 🔒 ЖЁСТКИЙ БЛОКИРАТОР X-SCROLL -->
  <section class="overflow-x-hidden">
    <StoresHero />

    <div class="max-w-7xl mx-auto px-4 mt-8 box-border">
      <StoresFilters @change="filters = $event" />

      <!-- ⚠️ ВАЖНО: minmax(0, 1fr) -->
      <div
        class="
          mt-6
          grid
          grid-cols-1
          lg:grid-cols-[380px_minmax(0,1fr)]
          gap-6
          box-border
        "
      >
        <!-- ЛЕВАЯ КОЛОНКА -->
        <div class="w-full max-w-full overflow-hidden">
          <StoresList
            :stores="filteredStores"
            @select="selectStore"
          />
        </div>

        <!-- ПРАВАЯ КОЛОНКА (КАРТА) -->
        <div class="w-full max-w-full overflow-hidden rounded-xl">
          <StoresMap
            ref="mapRef"
            @ready="mapReady = true"
          />
        </div>
      </div>
    </div>
  </section>
</template>