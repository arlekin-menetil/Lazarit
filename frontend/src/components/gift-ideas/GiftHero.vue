<script setup>
defineProps({
  hero: {
    type: Object,
    required: true,
  },
})
</script>

<template>
  <section class="gift-hero">
    <div class="container">
      <h1 class="hero-title">
        {{ hero.title }}
      </h1>

      <p class="hero-text">
        {{ hero.description }}
      </p>

      <div
        v-if="hero.stats?.length"
        class="stats"
      >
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
   HERO — GIFT IDEAS
====================== */
.gift-hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 480px;
  border-radius: 24px;
  overflow: hidden;

  display: flex;
  align-items: center;
}

/* 🖼️ BACKGROUND IMAGE */
.gift-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/gifts.jpg") center / cover no-repeat;
  z-index: 0;
}

/* 🌫️ LEFT DARK GRADIENT */
.gift-hero::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    90deg,
    rgba(15, 23, 42, 0.96) 0%,
    rgba(15, 23, 42, 0.88) 32%,
    rgba(15, 23, 42, 0.6) 55%,
    rgba(15, 23, 42, 0.25) 70%,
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
  padding: 0 50px 0 40px;
}

/* TITLE */
.hero-title {
  max-width: 620px;
  font-size: 36px;
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.15;
  color: #ffffff;
  text-shadow: 0 3px 10px rgba(0, 0, 0, 0.45);
}

/* TEXT */
.hero-text {
  max-width: 620px;
  margin-top: 14px;
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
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
  .gift-hero {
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