<template>
  <section class="how">
    <h2 class="how-title">Как накопить?</h2>

    <div class="how-grid">
      <div class="how-card">
        <div class="how-number">1</div>
        <p class="how-text">
          Совершите покупку в магазине, на сайте или в приложении
        </p>
      </div>

      <div class="how-card">
        <div class="how-number">2</div>
        <p class="how-text">
          Получите кэшбэк до <strong>5%</strong> бонусами
        </p>
      </div>

      <div class="how-card">
        <div class="how-number">3</div>
        <p class="how-text">
          Оплачивайте до <strong>20%</strong> стоимости следующей покупки
        </p>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   HOW IT WORKS
====================== */
.how {
  max-width: 1280px;
  margin: 64px auto 0;
  padding: 0 24px;
}

/* TITLE */
.how-title {
  font-size: 24px;
  margin-bottom: 28px;
  color: #0f172a;
}

/* GRID */
.how-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 24px;
}

/* CARD — CONTENT STYLE */
.how-card {
  padding: 26px 24px;
  border-radius: 20px;

  background: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  transition: border-color .2s ease,
              box-shadow .2s ease,
              transform .2s ease;
}

.how-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 8px 20px rgba(15,23,42,.08);
  transform: translateY(-2px);
}

/* NUMBER */
.how-number {
  display: inline-flex;
  width: 34px;
  height: 34px;
  border-radius: 12px;

  align-items: center;
  justify-content: center;

  font-weight: 700;
  font-size: 14px;

  background: rgba(37,99,235,.12);
  color: #2563eb;

  margin-bottom: 12px;
}

/* TEXT */
.how-text {
  font-size: 14px;
  line-height: 1.6;
  color: #334155;
}

.how-text strong {
  color: #2563eb;
}

/* DARK MODE */
:root.dark .how-title {
  color: #e5e7eb;
}

:root.dark .how-card {
  background: #020617;
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

:root.dark .how-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .how-text {
  color: #cbd5e1;
}

:root.dark .how-number {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}
</style>
