<script setup>
import { ref } from "vue"

/* ================= MOCK DATA ================= */
const deals = ref([
  {
    id: 1,
    title: "CYBER WEEK",
    subtitle: "Неделя шопинга с выгодой до 44%",
    image: "/images/deals/cyber-week.jpg",
    date: "23–31 января",
  },
  {
    id: 2,
    title: "Trade-in в Технопарке",
    subtitle: "Сдайте смартфон и получите бонусы",
    image: "/images/deals/tradein.jpg",
    date: "Постоянно",
  },
  {
    id: 3,
    title: "Яркие впечатления — там, где вы",
    subtitle: "Проекторы в подарок при покупке Samsung TV",
    image: "/images/deals/samsung.jpg",
    date: "19 января – 22 февраля",
  },
  {
    id: 4,
    title: "Новый дом к новому году",
    subtitle: "Выгода до 15% на крупную бытовую технику",
    image: "/images/deals/home.jpg",
    date: "17 декабря – 31 января",
  },
  {
    id: 5,
    title: "Гарантия 5 лет",
    subtitle: "На массажные кресла QYRON",
    image: "/images/deals/qyron.jpg",
    date: "До 31 марта",
  },
  {
    id: 6,
    title: "Ваш дом будущего",
    subtitle: "Выгода до 20% на технику Haier",
    image: "/images/deals/haier.jpg",
    date: "1–31 января",
  },
])
</script>

<template>
  <main class="deals-page">
    <!-- ================= TITLE ================= -->
    <header class="page-head">
      <h1>Выгодные предложения</h1>
      <p>Актуальные акции, бонусы и специальные предложения</p>
    </header>

    <!-- ================= GRID ================= -->
    <section class="deals-grid">
      <article
        v-for="deal in deals"
        :key="deal.id"
        class="deal-card"
      >
        <div
          class="deal-image"
          :style="{ backgroundImage: `url(${deal.image})` }"
        ></div>

        <div class="deal-body">
          <h3>{{ deal.title }}</h3>
          <p class="subtitle">{{ deal.subtitle }}</p>
          <span class="date">{{ deal.date }}</span>
        </div>
      </article>
    </section>

    <!-- ================= SHOW MORE ================= -->
    <div class="show-more">
      <button>Показать ещё</button>
    </div>
  </main>
</template>

<style scoped>
/* ================= PAGE ================= */
.deals-page {
  max-width: 1280px;
  margin: 0 auto;
  padding: 40px 24px 80px;
}

/* ================= HEADER ================= */
.page-head {
  margin-bottom: 32px;
}

.page-head h1 {
  font-size: 32px;
  font-weight: 700;
  color: #e5e7eb;
}

.page-head p {
  margin-top: 8px;
  color: #94a3b8;
  font-size: 15px;
}

/* ================= GRID ================= */
.deals-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 24px;
}

/* ================= CARD ================= */
.deal-card {
  background: #0f172a;
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid #1e293b;
  transition: transform .25s ease, box-shadow .25s ease;
  cursor: pointer;
}

.deal-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 18px 40px rgba(0,0,0,.45);
}

/* ================= IMAGE ================= */
.deal-image {
  height: 180px;
  background-size: cover;
  background-position: center;
}

/* ================= BODY ================= */
.deal-body {
  padding: 18px;
}

.deal-body h3 {
  font-size: 16px;
  font-weight: 600;
  color: #e5e7eb;
  margin-bottom: 6px;
}

.subtitle {
  font-size: 14px;
  color: #94a3b8;
  margin-bottom: 12px;
}

.date {
  font-size: 12px;
  color: #64748b;
}

/* ================= SHOW MORE ================= */
.show-more {
  display: flex;
  justify-content: center;
  margin-top: 40px;
}

.show-more button {
  padding: 12px 32px;
  border-radius: 14px;
  background: #2563eb;
  color: #fff;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: background .2s ease, transform .2s ease;
}

.show-more button:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .page-head h1 {
    font-size: 26px;
  }
}
</style>
