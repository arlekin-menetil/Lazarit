<template>
  <section class="stats">
    <div class="stat-card">
      <strong>до 5%</strong>
      <span>Кэшбэк бонусами</span>
    </div>

    <div class="stat-card">
      <strong>до 20%</strong>
      <span>Оплата бонусами</span>
    </div>

    <div class="stat-card">
      <strong>1 год</strong>
      <span>Срок действия бонусов</span>
    </div>

    <div class="stat-card">
      <strong>15 дней</strong>
      <span>Начисление бонусов</span>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   STATS
====================== */
.stats {
  max-width: 1280px;
  margin: 32px auto;
  padding: 0 24px;

  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 20px;
}

/* CARD — CONTENT STYLE */
.stat-card {
  padding: 26px 24px;
  border-radius: 20px;

  background: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  text-align: center;

  transition: border-color .2s ease,
              box-shadow .2s ease,
              transform .2s ease;
}

.stat-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 8px 20px rgba(15,23,42,.08);
  transform: translateY(-2px);
}

/* VALUE */
.stat-card strong {
  display: block;
  font-size: 30px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #2563eb;
}

/* LABEL */
.stat-card span {
  display: block;
  margin-top: 8px;
  font-size: 14px;
  color: #334155;
}

/* DARK MODE */
:root.dark .stat-card {
  background: #020617;
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

:root.dark .stat-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .stat-card strong {
  color: #60a5fa;
}

:root.dark .stat-card span {
  color: #cbd5e1;
}
</style>
