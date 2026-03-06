<script setup>
import { Star } from "lucide-vue-next"
</script>

<template>
  <section class="levels">
    <h2 class="levels-title">Уровни программы</h2>

    <div class="level-card">
      <!-- HEADER -->
      <div class="level-head">
        <div class="level-icon">
          <Star />
        </div>
        <h3 class="level-name">Smart</h3>
      </div>

      <p class="level-desc">
        Чтобы получить статус <strong>Smart</strong>, достаточно
        зарегистрироваться в программе лояльности.
      </p>

      <ul class="level-list">
        <li>Кэшбэк бонусами</li>
        <li>Персональные предложения</li>
        <li>Доступ к акциям</li>
      </ul>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   LEVELS
====================== */
.levels {
  max-width: 1280px;
  margin: 64px auto;
  padding: 0 24px;
}

/* TITLE — ЧЁТКАЯ ИНВЕРСИЯ */
.levels-title {
  font-size: 26px;
  font-weight: 700;
  margin-bottom: 28px;
  color: #020617; /* ЧЁРНЫЙ в светлой теме */
}

:root.dark .levels-title {
  color: #ffffff; /* БЕЛЫЙ в тёмной теме */
}

/* ======================
   CARD THEME
====================== */
.level-card {
  --accent: #3b82f6;
  --accent-soft: rgba(59,130,246,.25);

  padding: 32px;
  border-radius: 24px;

  background:
    radial-gradient(
      600px 300px at 80% 20%,
      var(--accent-soft),
      transparent
    ),
    #020617;

  border: 1px solid rgba(255,255,255,.08);
  box-shadow: 0 20px 50px rgba(0,0,0,.45);

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease,
    background .25s ease;
}

.level-card:hover {
  transform: translateY(-4px);
  border-color: var(--accent);
  box-shadow: 0 30px 70px rgba(0,0,0,.6);
  --accent-soft: rgba(59,130,246,.45);
}

/* ======================
   HEADER
====================== */
.level-head {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 16px;
}

.level-icon {
  width: 44px;
  height: 44px;
  border-radius: 14px;

  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: #ffffff;

  display: flex;
  align-items: center;
  justify-content: center;

  box-shadow: 0 10px 26px rgba(37,99,235,.45);
}

.level-icon svg {
  width: 20px;
  height: 20px;
}

.level-name {
  font-size: 22px;
  font-weight: 700;
  color: #ffffff;
  transition: color .25s ease;
}

.level-card:hover .level-name {
  color: var(--accent);
}

/* ======================
   TEXT
====================== */
.level-desc {
  font-size: 15px;
  line-height: 1.65;
  color: #cbd5e1;
  margin-bottom: 18px;
}

.level-desc strong {
  color: #ffffff;
}

/* ======================
   LIST
====================== */
.level-list {
  margin: 0;
  padding: 0;
  list-style: none;
  display: grid;
  gap: 10px;
}

.level-list li {
  position: relative;
  padding-left: 22px;
  font-size: 14px;
  color: #cbd5e1;
}

.level-list li::before {
  content: "✓";
  position: absolute;
  left: 0;
  top: 0;
  color: var(--accent);
  font-weight: 700;
}

/* ======================
   MOBILE
====================== */
@media (max-width: 640px) {
  .level-card {
    padding: 24px;
  }

  .levels-title {
    font-size: 22px;
  }
}
</style>
