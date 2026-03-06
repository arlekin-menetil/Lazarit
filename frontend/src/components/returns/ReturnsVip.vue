<template>
  <section class="vip">
    <div class="vip-content">
      <h2 class="vip-title">
        VIP-сервис
      </h2>

      <p class="vip-text">
        Исправим поломку или заменим товар в течение
        <strong>72 часов</strong>,
        без лишних проверок и ожиданий.
      </p>

      <router-link
        to="/vipservice"
        class="vip-btn"
      >
        Подробнее о сервисе →
      </router-link>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   VIP SERVICE (ACCENT)
====================== */
.vip {
  max-width: 1280px;
  margin: 96px auto;
  padding: 64px 48px;
  border-radius: 32px;

  background:
    radial-gradient(
      900px 420px at 80% -20%,
      rgba(59,130,246,0.28),
      transparent
    ),
    linear-gradient(
      180deg,
      #020617,
      #020617
    );

  border: 1px solid rgba(59,130,246,.28);
  box-shadow:
    0 30px 80px rgba(0,0,0,.45),
    inset 0 1px 0 rgba(255,255,255,.04);

  color: #e5e7eb;
  position: relative;
  overflow: hidden;
}

/* ================= CONTENT ================= */
.vip-content {
  max-width: 560px;
}

/* ================= TITLE ================= */
.vip-title {
  font-size: 32px;
  font-weight: 600;
  margin-bottom: 16px;
  letter-spacing: -0.02em;
}

/* ================= TEXT ================= */
.vip-text {
  font-size: 16px;
  line-height: 1.7;
  color: #cbd5e1;
  margin-bottom: 32px;
}

.vip-text strong {
  color: #ffffff;
}

/* ================= BUTTON ================= */
.vip-btn {
  padding: 14px 26px;
  border-radius: 14px;
  font-weight: 600;
  font-size: 15px;

  background: linear-gradient(
    180deg,
    rgba(59,130,246,.9),
    rgba(37,99,235,.9)
  );
  color: #ffffff;

  border: 1px solid rgba(59,130,246,.45);
  cursor: pointer;

  transition: transform .2s ease, box-shadow .2s ease, filter .2s ease;
}

.vip-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 36px rgba(37,99,235,.45);
  filter: brightness(1.05);
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .vip {
    padding: 48px 24px;
    margin: 72px 16px;
    border-radius: 24px;
  }

  .vip-title {
    font-size: 26px;
  }
}
</style>
