<template>
  <section class="hero">
    <div class="container">
      <div class="text">
        <h1 class="hero-title">Trade-in в Lazarit</h1>

        <p class="hero-text">
          Сдайте свой смартфон и получите бонусы  
          на покупку новой техники — ими можно оплатить  
          до <strong>100% стоимости</strong>
        </p>

        <span class="hero-note">
          Услуга доступна только в розничных магазинах
        </span>
      </div>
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
  background: url("@/assets/sections/hero/tradein.jpg") center / cover no-repeat;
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

.text {
  max-width: 620px;          /* ✅ как About */
}

/* TITLE */
.hero-title {
  font-size: 36px;
  font-weight: 600;
  line-height: 1.15;
  margin-bottom: 16px;
  color: #ffffff;
  letter-spacing: -0.02em;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.hero-text {
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* NOTE */
.hero-note {
  display: block;
  margin-top: 12px;
  font-size: 12px;
  color: #cbd5e1;
  opacity: 0.85;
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
  }

  .hero-text {
    font-size: 15px;
  }

  .text {
    max-width: 100%;
  }
}
</style>
