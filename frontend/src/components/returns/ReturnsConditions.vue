<script setup>
import { ShieldCheck, ShieldAlert } from "lucide-vue-next"
</script>

<template>
  <section class="returns-conditions">
    <h2 class="conditions-title">Условия обмена и возврата</h2>

    <div class="conditions-grid">
      <!-- GOOD -->
      <div class="condition-card">
        <div class="condition-head">
          <ShieldCheck class="condition-icon" />
          <h3>Товар надлежащего качества</h3>
        </div>

        <ul class="condition-list">
          <li>Возврат или обмен в течение 7 дней</li>
          <li>Товар не был в эксплуатации</li>
          <li>Сохранены упаковка и комплектация</li>
        </ul>
      </div>

      <!-- BAD -->
      <div class="condition-card">
        <div class="condition-head">
          <ShieldAlert class="condition-icon" />
          <h3>Товар ненадлежащего качества</h3>
        </div>

        <ul class="condition-list">
          <li>Обращение в сервисный центр производителя</li>
          <li>Проверка качества — до 20 календарных дней</li>
          <li>Устранение недостатков — до 45 дней</li>
        </ul>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.returns-conditions {
  max-width: 1280px;
  margin: 72px auto 0;
  padding: 0 24px;
}

.conditions-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 36px;
  color: #0f172a;
}

:root.dark .conditions-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.conditions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 32px;
}

/* ================= CARD ================= */
.condition-card {
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 20px;
  padding: 26px 26px;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);
  transition: transform .25s ease, box-shadow .25s ease;
}

.condition-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

/* 🌙 DARK */
:root.dark .condition-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .condition-card:hover {
  box-shadow: 0 18px 40px rgba(0,0,0,0.55);
}

/* ================= HEAD ================= */
.condition-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 14px;
}

.condition-head h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
  color: #0f172a;
}

:root.dark .condition-head h3 {
  color: #e5e7eb;
}

/* ================= ICON ================= */
.condition-icon {
  width: 26px;
  height: 26px;
  color: #2563eb;
  flex-shrink: 0;
}

:root.dark .condition-icon {
  color: #3b82f6;
}

/* ================= LIST ================= */
.condition-list {
  margin: 0;
  padding-left: 18px;
}

.condition-list li {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
  margin-bottom: 6px;
}

:root.dark .condition-list li {
  color: #cbd5e1;
}

/* ================= ADAPTIVE ================= */
@media (max-width: 640px) {
  .conditions-title {
    font-size: 22px;
  }
}
</style>
