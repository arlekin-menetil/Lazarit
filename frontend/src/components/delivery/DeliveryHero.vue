<template>
  <section class="delivery-hero">
    <div class="container">
      <h1 class="hero-title">
        Доставка и самовывоз
      </h1>

      <p class="hero-text">
         Быстро, удобно и безопасно — по Ташкенту и Республике Узбекистан
      </p>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   HERO — FIXED HEIGHT
====================== */
.delivery-hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 420px; /* 🔥 реальная высота */
  border-radius: 24px;
  overflow: hidden;

  display: flex;
  align-items: center;
}

/* BACKGROUND IMAGE */
.delivery-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/delivery.jpg") center / cover no-repeat;
  z-index: 0;
}

/* LEFT DARK GRADIENT */
.delivery-hero::after {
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
  padding: 0 50px 0 40px; /* ⬅️ левый якорь */
}

/* TITLE */
.hero-title {
  max-width: 720px;
  font-size: 36px;
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.15;
  color: #ffffff;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.hero-text {
  max-width: 560px;
  margin-top: 14px;
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* ======================
   MOBILE
====================== */
@media (max-width: 640px) {
  .delivery-hero {
    min-height: 300px;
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
}
</style>
