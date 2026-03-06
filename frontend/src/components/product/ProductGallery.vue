<script setup>
import { ref, computed, watch } from "vue"

/* ===== PROPS ===== */
const props = defineProps({
  images: {
    type: Array,
    default: () => [],
  },
})

/* ===== STATE ===== */
const activeIndex = ref(0)
const zoomStyle = ref({})

/* ===== SAFE IMAGES ===== */
const safeImages = computed(() =>
  props.images?.length
    ? props.images
    : ["/img/placeholder-product.png"]
)

/* ===== ACTIONS ===== */
const setActive = (index) => {
  activeIndex.value = index
}

/* ===== RESET ON PRODUCT CHANGE ===== */
watch(
  () => props.images,
  () => {
    activeIndex.value = 0
  }
)

/* ===== ZOOM EFFECT ===== */
const handleMouseMove = (e) => {
  const { left, top, width, height } =
    e.currentTarget.getBoundingClientRect()

  const x = ((e.clientX - left) / width) * 100
  const y = ((e.clientY - top) / height) * 100

  zoomStyle.value = {
    transformOrigin: `${x}% ${y}%`,
    transform: "scale(1.4)",
  }
}

const resetZoom = () => {
  zoomStyle.value = {
    transform: "scale(1)",
    transformOrigin: "center",
  }
}
</script>

<template>
  <div class="gallery">

    <!-- THUMBNAILS -->
    <div class="thumbs">
      <button
        v-for="(img, i) in safeImages"
        :key="i"
        class="thumb"
        :class="{ active: i === activeIndex }"
        @click="setActive(i)"
      >
        <img :src="img" alt="Preview" />
      </button>
    </div>

    <!-- MAIN IMAGE -->
    <div
      class="main-image"
      @mousemove="handleMouseMove"
      @mouseleave="resetZoom"
    >
      <img
        :src="safeImages[activeIndex]"
        alt="Product image"
        :style="zoomStyle"
      />
    </div>

  </div>
</template>

<style scoped>
.gallery {
  display: grid;
  grid-template-columns: 80px 1fr;
  gap: 24px;
  align-items: center;
}

/* ===== THUMBS ===== */
.thumbs {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.thumb {
  width: 72px;
  height: 72px;
  border-radius: 14px;
  border: 1px solid #e5e7eb;
  background: #ffffff;
  padding: 6px;
  cursor: pointer;
  transition: border .2s, transform .2s;
}

.thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.thumb:hover {
  transform: translateY(-2px);
}

.thumb.active {
  border-color: #2563eb;
}

:root.dark .thumb {
  background: #0f1621;
  border-color: #1f2a3a;
}

:root.dark .thumb.active {
  border-color: #3b82f6;
}

/* ===== MAIN IMAGE ===== */
.main-image {
  width: 100%;
  aspect-ratio: 1 / 1;
  border-radius: 24px;
  overflow: hidden;
  background: linear-gradient(
    180deg,
    #f8fafc,
    #eef2f7
  );
  position: relative;
  cursor: zoom-in;
}

.main-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;     /* 🔥 теперь на весь контейнер */
  transition: transform .25s ease;
}

:root.dark .main-image {
  background: linear-gradient(
    180deg,
    #0b1220,
    #0f172a
  );
}

/* ===== MOBILE ===== */
@media (max-width: 768px) {
  .gallery {
    grid-template-columns: 1fr;
  }

  .thumbs {
    flex-direction: row;
    justify-content: center;
    order: 2;
  }

  .main-image {
    order: 1;
  }
}
</style>
