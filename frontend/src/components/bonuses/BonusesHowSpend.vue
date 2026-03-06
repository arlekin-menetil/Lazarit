<script setup>
import { Store, Globe, Smartphone } from "lucide-vue-next"
</script>

<template>
  <section class="spend">
    <h2 class="spend-title">Как потратить?</h2>

    <div class="grid">
      <!-- STORE -->
      <div class="card">
        <div class="card-head">
          <Store class="icon" />
          <p>В магазине</p>
        </div>
        <span>Оплачивайте покупки бонусами на кассе</span>
      </div>

      <!-- SITE -->
      <div class="card">
        <div class="card-head">
          <Globe class="icon" />
          <p>На сайте</p>
        </div>
        <span>Используйте бонусы при оформлении заказа</span>
      </div>

      <!-- APP -->
      <div class="card">
        <div class="card-head">
          <Smartphone class="icon" />
          <p>В приложении</p>
        </div>
        <span>Оплата бонусами в мобильном приложении</span>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   SPEND
====================== */
.spend {
  max-width: 1280px;
  margin: 64px auto 96px;
  padding: 0 24px;
}

.spend-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 28px;
  color: #020617;
}

:root.dark .spend-title {
  color: #ffffff;
}

/* ======================
   GRID
====================== */
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px,1fr));
  gap: 24px;
}

/* ======================
   CARD — ОБЩИЙ СТИЛЬ
====================== */
.card {
  padding: 26px;
  border-radius: 20px;

  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  transition:
    transform .2s ease,
    box-shadow .2s ease,
    border-color .2s ease;
}

.card:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 8px 20px rgba(15,23,42,.08);
}

/* DARK */
:root.dark .card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

:root.dark .card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

/* ======================
   HEADER
====================== */
.card-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

/* ICON — БЕЗ ФОНА */
.icon {
  width: 22px;
  height: 22px;
  color: #3b82f6;
  flex-shrink: 0;
}

/* ======================
   TEXT
====================== */
.card p {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #020617;
}

:root.dark .card p {
  color: #ffffff;
}

.card span {
  display: block;
  font-size: 14px;
  line-height: 1.55;
  color: #64748b;
}

:root.dark .card span {
  color: #94a3b8;
}
</style>
