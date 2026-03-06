<script setup>
defineProps({
  hero: {
    type: Object,
    required: true,
  },
})
</script>

<template>
  <section class="about-hero">
    <div class="container">
      <h1 class="hero-title">
        {{ hero.title }}
      </h1>

      <p class="hero-text">
        {{ hero.description }}
      </p>

      <div class="stats">
        <div
          v-for="stat in hero.stats"
          :key="stat.label"
          class="stat"
        >
          <strong>{{ stat.value }}</strong>
          <span>{{ stat.label }}</span>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   HERO — FIXED HEIGHT (ABOUT)
====================== */
.about-hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 480px; /* 🔥 реальная высота */
  border-radius: 24px;
  overflow: hidden;

  display: flex;
  align-items: center; /* вертикальный якорь */
}

/* 🖼️ BACKGROUND IMAGE */
.about-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/about.jpeg") center / cover no-repeat;
  z-index: 0;
}

/* 🌫️ LEFT DARK GRADIENT */
.about-hero::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    90deg,
    rgba(15, 42, 68, 0.96) 0%,
    rgba(15, 42, 68, 0.88) 32%,
    rgba(15, 42, 68, 0.6) 55%,
    rgba(15, 42, 68, 0.25) 70%,
    transparent 100%
  );
  z-index: 1;
}

/* ======================
   CONTENT
====================== */
.container {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  padding: 0 50px 0 40px; /* ⬅️ чуть левее */
}

/* TITLE */
.hero-title {
  max-width: 620px; /* шире, чем было */
  font-size: 36px;
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.15;
  color: #ffffff;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.hero-text {
  max-width: 620px;
  margin-top: 14px;
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* ======================
   STATS
====================== */
.stats {
  display: flex;
  gap: 40px;
  margin-top: 32px;
}

.stat strong {
  display: block;
  font-size: 26px;
  color: #ffffff;
}

.stat span {
  font-size: 13px;
  color: #94a3b8;
}

/* ======================
   MOBILE
====================== */
@media (max-width: 640px) {
  .about-hero {
    min-height: 340px;
  }

  .container {
    padding: 0 20px;
  }

  .hero-title {
    font-size: 28px;
    max-width: 100%;
  }

  .hero-text {
    font-size: 15px;
  }

  .stats {
    flex-direction: column;
    gap: 22px;
  }
}
</style>
