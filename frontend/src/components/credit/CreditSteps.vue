<template>
  <section class="steps">
    <h2 class="steps-title">Как получить</h2>

    <div class="steps-grid">
      <div class="step-card">
        <div class="step-number">1</div>
        <p class="step-text">Добавьте товар в корзину</p>
      </div>

      <div class="step-card">
        <div class="step-number">2</div>
        <p class="step-text">Выберите удобный способ оплаты</p>
      </div>

      <div class="step-card">
        <div class="step-number">3</div>
        <p class="step-text">Заполните анкету и получите решение</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   STEPS
====================== */
.steps {
  max-width: 1280px;
  margin: 96px auto 0;
  padding: 0 24px;
}

.steps-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 28px;
  color: #020617;
}

:root.dark .steps-title {
  color: #ffffff;
}

/* GRID */
.steps-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* CARD */
.step-card {
  padding: 28px;
  border-radius: 24px;

  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 2px 6px rgba(15,23,42,.06);

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.step-card:hover {
  transform: translateY(-4px);
  border-color: #3b82f6;
  box-shadow: 0 18px 40px rgba(15,23,42,.14);
}

/* NUMBER */
.step-number {
  width: 44px;
  height: 44px;
  border-radius: 14px;

  display: flex;
  align-items: center;
  justify-content: center;

  font-size: 16px;
  font-weight: 700;

  background: rgba(37,99,235,.12);
  color: #2563eb;

  margin-bottom: 14px;
}

/* TEXT */
.step-text {
  font-size: 15px;
  line-height: 1.6;
  color: #334155;
}

/* DARK MODE */
:root.dark .step-card {
  border-color: #1f2937;
  box-shadow: 0 2px 6px rgba(0,0,0,.45);
}

:root.dark .step-card:hover {
  border-color: #3b82f6;
  box-shadow: 0 22px 54px rgba(0,0,0,.65);
}

:root.dark .step-number {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}

:root.dark .step-text {
  color: #cbd5e1;
}

/* TABLET */
@media (max-width: 1024px) {
  .steps-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* MOBILE */
@media (max-width: 640px) {
  .steps-grid {
    grid-template-columns: 1fr;
  }

  .step-card {
    padding: 24px;
  }

  .steps-title {
    font-size: 22px;
  }
}
</style>