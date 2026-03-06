<template>
  <section class="delivery-zones">
    <h2 class="zones-title">Зоны доставки</h2>

    <div class="zones-grid">
      <!-- ТАШКЕНТ -->
      <div class="zone-card zone-tashkent">
        <div class="zone-content">
          <h3>г. Ташкент</h3>
          <p class="zone-price">Бесплатно</p>
          <span class="zone-note">при заказе от 1 000 000 сум</span>
        </div>
      </div>

      <!-- ТАШКЕНТСКАЯ ОБЛАСТЬ -->
      <div class="zone-card zone-region-near">
        <div class="zone-content">
          <h3>Ташкентская область</h3>
          <p class="zone-price">от 100 000 сум</p>
          <span class="zone-note">до 50 км от Ташкента</span>
        </div>
      </div>

      <!-- РЕГИОНЫ -->
      <div class="zone-card zone-region">
        <div class="zone-content">
          <h3>Регионы Узбекистана</h3>
          <p class="zone-price">Индивидуально</p>
          <span class="zone-note">расчёт менеджером</span>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.delivery-zones {
  max-width: 1280px;
  margin: 72px auto 0;
  padding: 0 24px;
}

.zones-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 32px;
  color: #0f172a;
}

:root.dark .zones-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.zones-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* ================= CARD ================= */
.zone-card {
  position: relative;
  height: 160px;
  border-radius: 22px;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,.15);
  box-shadow: 0 10px 26px rgba(0,0,0,.12);
  transition: transform .25s ease, box-shadow .25s ease;
}

.zone-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 16px 36px rgba(0,0,0,.18);
}

/* OVERLAY */
.zone-card::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    to top,
    rgba(0,0,0,.65),
    rgba(0,0,0,.25),
    transparent
  );
}

/* ================= CONTENT ================= */
.zone-content {
  position: relative;
  z-index: 2;
  height: 100%;
  padding: 22px;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
}

.zone-content h3 {
  font-size: 16px;
  font-weight: 600;
  color: #ffffff;
  margin-bottom: 4px;
}

.zone-price {
  font-size: 22px;
  font-weight: 700;
  color: #ffffff;
}

.zone-note {
  font-size: 13px;
  color: #cbd5e1;
}

/* ================= BACKGROUNDS ================= */
.zone-tashkent {
  background: url("@/assets/sections/zones/tashkent.png") center / cover no-repeat;
}

.zone-region-near {
  background: url("@/assets/sections/zones/tashkent-region.jpg") center / cover no-repeat;
}

.zone-region {
  background: url("@/assets/sections/zones/uzbekistan.jpg") center / cover no-repeat;
}

/* ================= DARK ================= */
:root.dark .zone-card {
  border-color: #1e293b;
  box-shadow: 0 18px 40px rgba(0,0,0,.45);
}

/* ================= ADAPTIVE ================= */
@media (max-width: 1024px) {
  .zones-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .zones-grid {
    grid-template-columns: 1fr;
  }
}
</style>