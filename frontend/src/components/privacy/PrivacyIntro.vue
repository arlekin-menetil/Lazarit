<script setup>
import { ShieldCheck } from "lucide-vue-next"
</script>

<template>
  <section class="intro">
    <div class="card">

      <div class="header">
        <ShieldCheck class="icon" />
        <h3>Политика конфиденциальности</h3>
      </div>

      <p class="main-text">
        Политика конфиденциальности интернет-магазина
        <strong>Lazarit</strong> разработана в соответствии
        с законодательством Республики Узбекистан
        о защите персональных данных. Мы гарантируем
        конфиденциальность любой информации,
        предоставляемой пользователями,
        и применяем необходимые организационные
        и технические меры для её защиты.
      </p>

      <p class="note">
        Обработка персональных данных осуществляется
        в соответствии с Законом Республики Узбекистан
        «О персональных данных».
      </p>

    </div>
  </section>
</template>

<style scoped>
/* ======================
   INTRO / PRIVACY
====================== */
.intro {
  max-width: 1280px;
  margin: 32px auto;
  padding: 0 24px;
}

/* CARD */
.card {
  max-width: 1300px;
  padding: 32px 34px;
  border-radius: 24px;

  background: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  transition:
    border-color .2s ease,
    box-shadow .2s ease,
    transform .2s ease;
}

.card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 18px rgba(15,23,42,.08);
  transform: translateY(-2px);
}

/* HEADER */
.header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.header h3 {
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;
  letter-spacing: -0.01em;
}

/* ICON */
.icon {
  width: 22px;
  height: 22px;
  color: #3b82f6;
}

/* MAIN TEXT */
.main-text {
  font-size: 16px;
  line-height: 1.7;
  color: #0f172a;
}

.main-text strong {
  font-weight: 600;
}

/* NOTE */
.note {
  margin-top: 16px;
  font-size: 14px;
  line-height: 1.6;
  color: #64748b;
}

/* DARK MODE */
:root.dark .card {
  background: #020617;
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

:root.dark .card:hover {
  border-color: #334155;
  box-shadow: 0 10px 26px rgba(0,0,0,.6);
}

:root.dark .header h3,
:root.dark .main-text {
  color: #e5e7eb;
}

:root.dark .note {
  color: #94a3b8;
}

/* ADAPTIVE */
@media (max-width: 640px) {
  .card {
    padding: 24px;
  }

  .main-text {
    font-size: 15px;
  }
}
</style>