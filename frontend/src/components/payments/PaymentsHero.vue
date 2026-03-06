<script setup>
</script>

<template>
  <section class="payments-hero">
    <div class="container">

      <h1 class="payments-title">
        Способы оплаты
      </h1>

      <p class="payments-text">
        Выберите удобный способ оплаты для покупок в Lazarit.
        Мы поддерживаем популярные платёжные сервисы Узбекистана,
        оплату при получении, рассрочку и оплату по счёту.
      </p>

    </div>
  </section>
</template>

<style scoped>
/* ======================
   HERO — FIXED HEIGHT
====================== */
.payments-hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 420px; /* 🔥 реальная высота */
  border-radius: 24px;
  overflow: hidden;

  display: flex;
  align-items: center;
}

/* BACKGROUND IMAGE */
.payments-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/payments.jpg") center / cover no-repeat;
  z-index: 0;
}

/* LEFT DARK GRADIENT */
.payments-hero::after {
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
.payments-title {
  max-width: 720px;
  font-size: 38px;
  font-weight: 700;
  line-height: 1.15;
  margin-bottom: 16px;
  color: #ffffff;
  letter-spacing: -0.02em;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.payments-text {
  max-width: 560px;
  font-size: 16px;
  line-height: 1.65;
  color: #e5e7eb;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* ======================
   MOBILE
====================== */
@media (max-width: 640px) {
  .payments-hero {
    min-height: 300px;
  }

  .container {
    padding: 0 20px;
  }

  .payments-title {
    font-size: 28px;
  }

  .payments-text {
    font-size: 15px;
  }
}
</style>
