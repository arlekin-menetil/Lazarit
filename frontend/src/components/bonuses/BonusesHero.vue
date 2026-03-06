<template>
  <section class="hero">
    <div class="container">
      <h1 class="hero-title">Программа лояльности</h1>

      <p class="hero-text">
        Получайте бонусы за покупки и используйте привилегии уже сейчас
      </p>

      <button class="btn-primary">
        Узнать свой статус
      </button>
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
  background: url("@/assets/sections/hero/loyalty.png") center / cover no-repeat;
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
  margin-bottom: 16px;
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
  margin-bottom: 28px;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* BUTTON */
.btn-primary {
  padding: 14px 28px;
  border-radius: 14px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: #fff;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: all .25s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 26px rgba(37,99,235,.35);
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
