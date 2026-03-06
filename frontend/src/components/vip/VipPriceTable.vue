<template>
  <section class="prices">
    <h2 class="prices-title">Стоимость сертификата</h2>

    <div class="prices-grid">
      <!-- 2 YEARS -->
      <div class="price-card">
        <h3 class="price-title">2 года</h3>

        <div class="price-row">
          <span>70 000 – 670 000 сум</span>
          <strong>25%</strong>
        </div>

        <div class="price-row">
          <span>от 700 000 сум</span>
          <strong>15%</strong>
        </div>
      </div>

      <!-- 3 YEARS -->
      <div class="price-card featured">
        <h3 class="price-title">3 года</h3>

        <div class="price-row">
          <span>70 000 – 670 000 сум</span>
          <strong>35%</strong>
        </div>

        <div class="price-row">
          <span>от 700 000 сум</span>
          <strong>20%</strong>
        </div>
      </div>

      <!-- 5 YEARS -->
      <div class="price-card">
        <h3 class="price-title">5 лет</h3>

        <div class="price-row muted">
          <span>70 000 – 670 000 сум</span>
          <strong>—</strong>
        </div>

        <div class="price-row">
          <span>от 700 000 сум</span>
          <strong>25%</strong>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   PRICES
====================== */
.prices {
  max-width: 1280px;
  margin: 64px auto 0;
  padding: 0 24px;
}

.prices-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 28px;
  color: #020617;
}

:root.dark .prices-title {
  color: #ffffff;
}

/* ======================
   GRID
====================== */
.prices-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px,1fr));
  gap: 24px;
}

/* ======================
   CARD
====================== */
.price-card {
  padding: 26px;
  border-radius: 20px;
  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.price-card:hover {
  transform: translateY(-3px);
  border-color: #cbd5e1;
  box-shadow: 0 10px 26px rgba(15,23,42,.12);
}

/* FEATURED */
.price-card.featured {
  border-color: #3b82f6;
  box-shadow: 0 14px 34px rgba(59,130,246,.18);
}

/* DARK */
:root.dark .price-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

:root.dark .price-card:hover {
  border-color: #334155;
  box-shadow: 0 14px 34px rgba(0,0,0,.6);
}

:root.dark .price-card.featured {
  border-color: #3b82f6;
  box-shadow: 0 18px 40px rgba(59,130,246,.35);
}

/* ======================
   TEXT
====================== */
.price-title {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 18px;
  color: #020617;
}

:root.dark .price-title {
  color: #ffffff;
}

/* ROW */
.price-row {
  display: flex;
  justify-content: space-between;
  align-items: center;

  padding: 10px 0;
  border-top: 1px dashed #e2e8f0;

  font-size: 14px;
  color: #334155;
}

.price-row:first-of-type {
  border-top: none;
}

.price-row strong {
  font-size: 16px;
  color: #020617;
}

/* MUTED */
.price-row.muted strong {
  opacity: .5;
}

/* DARK */
:root.dark .price-row {
  border-color: #1f2937;
  color: #cbd5e1;
}

:root.dark .price-row strong {
  color: #ffffff;
}
</style>