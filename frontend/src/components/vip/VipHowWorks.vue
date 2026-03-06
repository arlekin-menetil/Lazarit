<template>
  <section class="block">
    <h2 class="block-title">Как работает сертификат?</h2>

    <div class="block-grid">
      <!-- LESS 5 KG -->
      <div class="card">
        <h3 class="card-title">Техника менее 5 кг</h3>
        <ul class="card-list">
          <li>Регистрация обращения в магазине</li>
          <li>Устранение неисправности за 72 часа</li>
          <li>Замена или возврат средств при невозможности ремонта</li>
        </ul>
      </div>

      <!-- MORE 5 KG -->
      <div class="card">
        <h3 class="card-title">Техника более 5 кг</h3>
        <ul class="card-list">
          <li>Выезд курьера или специалиста сервисного центра</li>
          <li>Ремонт в течение 72 часов</li>
          <li>Замена товара при подтверждённом дефекте</li>
        </ul>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   BLOCK
====================== */
.block {
  max-width: 1280px;
  margin: 64px auto 0;
  padding: 0 24px;
}

.block-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 28px;
  color: #020617;
}

:root.dark .block-title {
  color: #ffffff;
}

/* ======================
   GRID
====================== */
.block-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
}

/* ======================
   CARD — CONTENT STYLE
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
   TEXT
====================== */
.card-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 14px;
  color: #020617;
}

:root.dark .card-title {
  color: #ffffff;
}

/* ======================
   LIST
====================== */
.card-list {
  margin: 0;
  padding: 0;
  list-style: none;
  display: grid;
  gap: 10px;
}

.card-list li {
  position: relative;
  padding-left: 22px;
  font-size: 14px;
  line-height: 1.55;
  color: #334155;
}

.card-list li::before {
  content: "•";
  position: absolute;
  left: 0;
  top: 0;
  color: #3b82f6;
  font-size: 18px;
  line-height: 1;
}

:root.dark .card-list li {
  color: #cbd5e1;
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 768px) {
  .block-grid {
    grid-template-columns: 1fr;
  }
}
</style>
