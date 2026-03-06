<script setup>
import { ref } from "vue"
import { homeCategories } from "@/data/homeCategories"
import { useRouter } from "vue-router"

const router = useRouter()
const container = ref(null)

const scroll = (dir) => {
  if (!container.value) return
  container.value.scrollBy({
    left: dir * 220,
    behavior: "smooth"
  })
}

const goToCategory = (slug) => {
  router.push(`/catalog/${slug}`)
}
</script>

<template>
  <section class="max-w-7xl mx-auto mt-12 relative select-none category-section">
    <h2 class="text-xl font-semibold mb-6">
      Категории
    </h2>

    <!-- CATEGORIES -->
    <div
      ref="container"
      class="cat-carousel"
    >
      <div
        v-for="cat in homeCategories"
        :key="cat.slug"
        class="cat-item"
        @click="goToCategory(cat.slug)"
      >
        <div class="cat-circle">

          <!-- Картинка -->
          <img
            v-if="cat.icon"
            :src="cat.icon"
            :alt="cat.name"
            class="cat-icon"
          />

          <!-- Если нет картинки -->
          <div
            v-else
            class="cat-fallback"
          >
            {{ cat.name.charAt(0) }}
          </div>

        </div>

        <p class="cat-name">
          {{ cat.name }}
        </p>
      </div>
    </div>
  </section>
</template>

<style scoped>

/* ===== SECTION ===== */
.category-section {
  padding-top: 24px;
  padding-bottom: 48px;
}

/* ===== CAROUSEL ===== */
.cat-carousel {
  display: flex;
  justify-content: center;
  gap: 25px;
  overflow-x: auto;
  padding: 24px 16px 40px;
  scroll-snap-type: x mandatory;
}

/* ===== ITEM ===== */
.cat-item {
  width: 130px;
  flex: 0 0 auto;
  text-align: center;
  cursor: pointer;
  scroll-snap-align: center;
}

/* ===== CIRCLE LIGHT ===== */
.cat-circle {
  width: 96px;
  height: 96px;
  margin: 0 auto;

  display: flex;
  align-items: center;
  justify-content: center;

  border-radius: 50%;
  background: #ffffff;
  border: 1px solid rgba(37,99,235,0.25);

  box-shadow:
    0 10px 28px rgba(15,23,42,0.12),
    inset 0 0 0 1px rgba(255,255,255,0.8);

  transition:
    transform 0.35s ease,
    box-shadow 0.35s ease,
    border-color 0.35s ease;
}

/* ===== ICON ===== */
.cat-icon {
  width: 44px;
  height: 44px;
  object-fit: contain;
  transition: transform 0.35s ease;
}

/* ===== FALLBACK LETTER ===== */
.cat-fallback {
  font-size: 28px;
  font-weight: 600;
  color: #2563eb;
}

/* ===== NAME ===== */
.cat-name {
  margin-top: 12px;
  font-size: 14px;
  font-weight: 500;
  color: #0f172a;
  transition: color 0.25s ease;
}

/* ===== HOVER LIGHT ===== */
.cat-item:hover .cat-circle {
  transform: translateY(-8px) scale(1.1);
  border-color: rgba(37,99,235,0.85);
  box-shadow:
    0 18px 40px rgba(37,99,235,0.35),
    0 0 0 8px rgba(37,99,235,0.18);
}

.cat-item:hover .cat-icon {
  transform: scale(1.15);
}

.cat-item:hover .cat-name {
  color: #020617;
}

/* ===== DARK MODE ===== */
:root.dark .cat-circle {
  background: rgba(10, 20, 35, 0.85);
  border: 1px solid rgba(59,130,246,0.45);
  box-shadow: 0 0 14px rgba(0,162,255,0.35);
}

:root.dark .cat-name {
  color: #cbd5e1;
}

:root.dark .cat-fallback {
  color: #60a5fa;
}

/* ===== HOVER DARK ===== */
:root.dark .cat-item:hover .cat-circle {
  border-color: rgba(59,130,246,0.95);
  box-shadow:
    0 0 30px rgba(0,229,255,0.7),
    0 0 0 8px rgba(59,130,246,0.18);
}

:root.dark .cat-item:hover .cat-name {
  color: #ffffff;
}

/* ===== MOBILE ===== */
@media (max-width: 768px) {
  .cat-carousel {
    justify-content: flex-start;
    padding-bottom: 32px;
  }
}

</style>
