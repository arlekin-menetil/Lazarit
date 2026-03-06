<script setup>
import {
  Shield,
  Repeat,
  Clock,
  Layers,
  Wallet,
  CheckCircle
} from "lucide-vue-next"
</script>

<template>
  <section class="benefits">
    <h2 class="benefits-title">
      Преимущества программы
    </h2>

    <div class="benefits-grid">
      <div class="benefit-card">
        <Shield class="benefit-icon" />
        <span>Безопасность</span>
      </div>

      <div class="benefit-card">
        <Wallet class="benefit-icon" />
        <span>Выгода до 100%</span>
      </div>

      <div class="benefit-card">
        <Repeat class="benefit-icon" />
        <span>Большой выбор</span>
      </div>

      <div class="benefit-card">
        <Clock class="benefit-icon" />
        <span>Скорость</span>
      </div>

      <div class="benefit-card">
        <Layers class="benefit-icon" />
        <span>Несколько устройств</span>
      </div>

      <div class="benefit-card">
        <CheckCircle class="benefit-icon" />
        <span>Дополнительные бонусы</span>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   BENEFITS
====================== */
.benefits {
  max-width: 1280px;
  margin: 72px auto;
  padding: 0 24px;
}

/* TITLE */
.benefits-title {
  font-size: 24px;
  margin-bottom: 32px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

/* GRID */
.benefits-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* CARD — CONTENT STYLE */
.benefit-card {
  padding: 26px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  display: flex;
  align-items: center;
  gap: 14px;

  font-size: 15px;
  font-weight: 500;
  color: #0f172a;

  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.benefit-card:hover {
  transform: translateY(-2px);
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15,23,42,.08);
}

/* ICON — СИНЯЯ */
.benefit-icon {
  width: 22px;
  height: 22px;
  color: #3b82f6; /* blue-500 */
  flex-shrink: 0;
}

/* DARK MODE */
:root.dark .benefits-title {
  color: #e5e7eb;
}

:root.dark .benefit-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.4);
  color: #e5e7eb;
}

:root.dark .benefit-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .benefit-icon {
  color: #60a5fa; /* blue-400 */
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .benefits-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .benefits-grid {
    grid-template-columns: 1fr;
  }
}
</style>
