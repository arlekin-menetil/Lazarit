<script setup>
import { Smartphone, Store, Coins } from "lucide-vue-next"
</script>

<template>
  <section class="steps">
    <div class="steps-grid">

      <div class="step-card">
        <span class="step-num">1</span>
        <Smartphone class="step-icon" />
        <h3 class="step-title">Проведите диагностику</h3>
        <p class="step-text">Самостоятельно или с помощью консультанта</p>
      </div>

      <div class="step-card">
        <span class="step-num">2</span>
        <Store class="step-icon" />
        <h3 class="step-title">Принесите смартфон</h3>
        <p class="step-text">Обратитесь к консультанту в магазине</p>
      </div>

      <div class="step-card">
        <span class="step-num">3</span>
        <Coins class="step-icon" />
        <h3 class="step-title">Получите бонусы</h3>
        <p class="step-text">Ими можно оплатить до 100% покупки</p>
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
  margin: 56px auto;
  padding: 0 24px;
}

/* GRID */
.steps-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* CARD — CONTENT STYLE */
.step-card {
  position: relative;
  padding: 28px 26px 30px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.step-card:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15,23,42,.08);
}

/* NUMBER — СИНИЙ КРУЖОК */
.step-num {
  position: absolute;
  top: 18px;
  right: 18px;

  width: 28px;
  height: 28px;
  border-radius: 999px;

  display: flex;
  align-items: center;
  justify-content: center;

  font-size: 13px;
  font-weight: 700;

  background: #3b82f6; /* blue-500 */
  color: #ffffff;
}

/* ICON */
.step-icon {
  width: 32px;
  height: 32px;
  color: #3b82f6;
  margin-bottom: 14px;
}

/* TEXT */
.step-title {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #0f172a;
}

.step-text {
  font-size: 13px;
  line-height: 1.55;
  color: #334155;
}

/* DARK MODE */
:root.dark .step-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.4);
}

:root.dark .step-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .step-title {
  color: #e5e7eb;
}

:root.dark .step-text {
  color: #cbd5e1;
}

:root.dark .step-icon {
  color: #60a5fa;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .steps-grid {
    grid-template-columns: 1fr;
  }
}
</style>
