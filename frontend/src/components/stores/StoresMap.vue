<script setup>
import { ref, onMounted, defineExpose, defineEmits } from "vue"

const emit = defineEmits(["ready"])
const mapEl = ref(null)

let map = null
let initialized = false
let pendingStores = null
const placemarks = new Map()

/* ================= INIT MAP ================= */
onMounted(() => {
  if (!window.ymaps) {
    console.error("❌ ymaps не загружен")
    return
  }

  ymaps.ready(() => {
    map = new ymaps.Map(mapEl.value, {
      center: [41.3111, 69.2797], // Ташкент
      zoom: 12,
      controls: ["zoomControl"]
    })

    initialized = true
    emit("ready")

    if (pendingStores) {
      setStores(pendingStores)
      pendingStores = null
    }
  })
})

/* ================= HELPERS ================= */
const clearPlacemarks = () => {
  placemarks.forEach(pm => map.geoObjects.remove(pm))
  placemarks.clear()
}

/* ================= SET STORES ================= */
const setStores = (stores = []) => {
  if (!initialized || !map) {
    pendingStores = stores
    return
  }

  clearPlacemarks()

  stores.forEach(store => {
    if (!store.coords) return

    const placemark = new ymaps.Placemark(
      store.coords,
      {
        balloonContent: `
          <strong>${store.title}</strong><br/>
          ${store.address}<br/>
          ${store.hours}<br/>
          <a href="tel:${store.phone}">${store.phone}</a>
        `
      },
      {
        preset: "islands#blueCircleIcon",
        hideIconOnBalloonOpen: false
      }
    )

    map.geoObjects.add(placemark)
    placemarks.set(store.id, placemark)
  })
}

/* ================= FOCUS STORE ================= */
const focusStore = (store) => {
  if (!store?.coords) return

  const placemark = placemarks.get(store.id)
  if (!placemark) return

  map.setCenter(store.coords, 15)
  placemark.balloon.open()
}

/* ================= EXPOSE ================= */
defineExpose({
  setStores,
  focusStore
})
</script>

<template>
  <div
    ref="mapEl"
    class="w-full h-[500px] rounded-xl overflow-hidden border border-slate-200 dark:border-[#1f2a3a]"
  />
</template>