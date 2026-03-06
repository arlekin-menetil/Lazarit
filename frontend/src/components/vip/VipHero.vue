<template>
  <section class="hero">
    <div class="container">
      <h1 class="hero-title">VIP Сервис</h1>

      <p class="hero-text">
        Расширенная гарантия и приоритетное обслуживание
        техники Технопарк
      </p>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   HERO — FIXED HEIGHT (ABOUT BASE)
====================== */
.hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 480px;          /* ✅ как About */
  border-radius: 24px;
  overflow: hidden;

  display: flex;
  align-items: center;
}

/* BACKGROUND IMAGE */
.hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/vip.avif") center / cover no-repeat;
  z-index: 0;
}

/* LEFT DARK GRADIENT — КАК ABOUT */
.hero::after {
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
   CONTENT — ABOUT WIDTH
====================== */
.container {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  padding: 0 50px 0 40px;     /* ✅ как About */
}

/* TITLE */
.hero-title {
  max-width: 620px;          /* ✅ как About */
  font-size: 36px;
  font-weight: 600;
  line-height: 1.15;
  margin-bottom: 14px;
  color: #ffffff;
  letter-spacing: -0.02em;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.hero-text {
  max-width: 620px;          /* ✅ как About */
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* ======================
   MOBILE — ABOUT BASE
====================== */
@media (max-width: 640px) {
  .hero {
    min-height: 340px;        /* ✅ как About */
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
    max-width: 100%;
  }
}
</style>
