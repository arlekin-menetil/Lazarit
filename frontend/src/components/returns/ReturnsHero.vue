<template>
  <section class="returns-hero">
    <div class="container">
      <h1 class="hero-title">Обмен и возврат</h1>

      <p class="hero-text">
        Ответьте на несколько вопросов — мы подскажем, как можно вернуть или обменять товар
      </p>

      <button class="hero-btn">
        Оставить заявку
      </button>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   HERO — FIXED HEIGHT
====================== */
.returns-hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 420px;
  border-radius: 24px;
  overflow: hidden;

  display: flex;
  align-items: center;
}

/* 🖼️ BACKGROUND IMAGE */
.returns-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/returns.jpeg") center / cover no-repeat;
  z-index: 0;
}

/* 🌫️ LEFT DARK GRADIENT */
.returns-hero::after {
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
   CONTENT — КАК ABOUT
====================== */
.container {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  padding: 0 50px; /* ✅ как в About */
}

/* TITLE */
.hero-title {
  max-width: 520px; /* ✅ как в About */
  font-size: 36px;
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.15;
  color: #ffffff;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.hero-text {
  max-width: 520px; /* ✅ как в About */
  margin-top: 14px;
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* BUTTON */
.hero-btn {
  margin-top: 28px;
  padding: 14px 30px;
  border-radius: 14px;
  background: linear-gradient(180deg, #3b82f6, #1e40af);
  color: #ffffff;
  font-weight: 600;
  font-size: 15px;
  box-shadow: 0 10px 30px rgba(37, 99, 235, 0.45);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.hero-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 14px 36px rgba(37, 99, 235, 0.55);
}

/* ======================
   MOBILE
====================== */
@media (max-width: 640px) {
  .returns-hero {
    min-height: 300px;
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
