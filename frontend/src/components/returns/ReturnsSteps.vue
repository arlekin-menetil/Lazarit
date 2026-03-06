<script setup>
import { MessageCircle, Truck, Store } from "lucide-vue-next"
</script>

<template>
  <section class="returns-steps">
    <h2 class="steps-title">Как обменять или вернуть товар</h2>

    <div class="steps-grid">
      <!-- STEP 1 -->
      <div class="step-card">
        <div class="step-head">
          <MessageCircle class="step-icon" />
          <h3>Свяжитесь с нами</h3>
        </div>
        <p>
          Наш специалист уточнит детали и подскажет дальнейшие действия.
        </p>
      </div>

      <!-- STEP 2 -->
      <div class="step-card">
        <div class="step-head">
          <Truck class="step-icon" />
          <h3>Если заказывали онлайн</h3>
        </div>
        <p>
          После согласования курьер заберёт товар в удобный для вас день.
        </p>
      </div>

      <!-- STEP 3 -->
      <div class="step-card">
        <div class="step-head">
          <Store class="step-icon" />
          <h3>Если покупали в магазине</h3>
        </div>
        <p>
          Принесите товар с чеком в любой магазин.
        </p>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.returns-steps {
  max-width: 1280px;
  margin: 72px auto 0;
  padding: 0 24px;
}

.steps-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 36px;
  color: #0f172a;
}

:root.dark .steps-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.steps-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 24px;
}

/* ================= CARD ================= */
.step-card {
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 20px;
  padding: 26px 24px;
  transition: transform .25s ease, box-shadow .25s ease;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);
}

.step-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

/* 🌙 DARK */
:root.dark .step-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .step-card:hover {
  box-shadow: 0 18px 40px rgba(0,0,0,0.55);
}

/* ================= HEAD ================= */
.step-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.step-head h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
  color: #0f172a;
}

:root.dark .step-head h3 {
  color: #e5e7eb;
}

/* ================= ICON ================= */
.step-icon {
  width: 26px;
  height: 26px;
  color: #2563eb;
  flex-shrink: 0;
}

:root.dark .step-icon {
  color: #3b82f6;
}

/* ================= TEXT ================= */
.step-card p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

:root.dark .step-card p {
  color: #cbd5e1;
}

/* ================= ADAPTIVE ================= */
@media (max-width: 640px) {
  .steps-title {
    font-size: 22px;
  }
}
</style>
