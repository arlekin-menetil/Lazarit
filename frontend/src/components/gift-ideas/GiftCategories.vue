<script setup>
defineProps({
  categories: {
    type: Array,
    required: true,
    /*
      [
        {
          title: String,
          image: String
        }
      ]
    */
  },
})
</script>

<template>
  <section class="gift-categories">
    <h2>Кому вы выбираете подарок?</h2>

    <div class="categories-grid">
      <div
        v-for="item in categories"
        :key="item.title"
        class="category-card"
      >
        <div
          class="category-bg"
          :style="{ backgroundImage: `url(${item.image})` }"
        />

        <div class="category-overlay" />

        <h3>{{ item.title }}</h3>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   WRAPPER
====================== */
.gift-categories {
  margin-top: 64px;
}

.gift-categories h2 {
  margin-bottom: 28px;
}

/* ======================
   GRID
====================== */
.categories-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 22px;
}

/* ======================
   CARD
====================== */
.category-card {
  position: relative;
  height: 180px;
  border-radius: 18px;
  overflow: hidden;
  cursor: pointer;

  transition: transform .25s ease, box-shadow .25s ease;
  box-shadow: 0 10px 26px rgba(0,0,0,0.12);
}

.category-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 34px rgba(0,0,0,0.2);
}

/* ======================
   BACKGROUND
====================== */
.category-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center;
  z-index: 0;
  transition: transform .35s ease;
}

.category-card:hover .category-bg {
  transform: scale(1.06);
}

/* ======================
   OVERLAY
====================== */
.category-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    180deg,
    rgba(0,0,0,0.15) 0%,
    rgba(0,0,0,0.55) 100%
  );
  z-index: 1;
}

/* ======================
   TITLE
====================== */
.category-card h3 {
  position: absolute;
  left: 16px;
  bottom: 16px;
  z-index: 2;

  font-size: 16px;
  font-weight: 600;
  color: #ffffff;
  margin: 0;
  max-width: 80%;
  line-height: 1.3;
}

/* ======================
   DARK MODE
====================== */
:root.dark .category-card {
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .category-card:hover {
  box-shadow: 0 18px 40px rgba(0,0,0,0.6);
}

/* ======================
   ADAPTIVE (НЕ ТРОГАЕМ)
====================== */
@media (max-width: 1024px) {
  .categories-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .categories-grid {
    grid-template-columns: 1fr;
  }

  .category-card {
    height: 160px;
  }
}
</style>