<script setup>
import { AlertTriangle } from "lucide-vue-next"
</script>

<template>
  <section class="notice">
    <div class="notice-card">

      <AlertTriangle class="notice-icon" />

      <p class="notice-text">
        Компания оставляет за собой право вносить изменения
        в Политику конфиденциальности в целях повышения уровня
        безопасности и приведения её в соответствие
        с действующим законодательством.
      </p>

    </div>
  </section>
</template>

<style scoped>
/* ======================
   LEGAL NOTICE
====================== */
.notice {
  max-width: 1280px;
  margin: 32px auto 96px;
  padding: 0 24px;
}

/* CARD */
.notice-card {
  max-width: 1300px;
  display: flex;
  align-items: flex-start;
  gap: 14px;

  padding: 18px 22px;
  border-radius: 18px;

  background: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  transition: border-color .2s ease,
              box-shadow .2s ease,
              transform .2s ease;
}

.notice-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15,23,42,.08);
  transform: translateY(-1px);
}

/* ICON */
.notice-icon {
  width: 20px;
  height: 20px;
  color: #f59e0b;
  flex-shrink: 0;
  margin-top: 2px;
}

/* TEXT */
.notice-text {
  font-size: 14px;
  line-height: 1.65;
  color: #0f172a;
}

/* DARK MODE */
:root.dark .notice-card {
  background: #020617;
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

:root.dark .notice-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0,0,0,.6);
}

:root.dark .notice-text {
  color: #cbd5e1;
}

/* ADAPTIVE */
@media (max-width: 640px) {
  .notice-card {
    padding: 16px 18px;
  }

  .notice-text {
    font-size: 13px;
  }
}
</style>
