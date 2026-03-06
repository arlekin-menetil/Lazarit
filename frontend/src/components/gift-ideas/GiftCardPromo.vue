<script setup>
defineProps({
  promo: {
    type: Object,
    required: true,
    /*
      {
        title: String,
        description: String,
        buttonText: String
      }
    */
  },
})
</script>

<template>
  <section class="gift-card-promo">
    <div class="promo-inner">
      <div class="promo-text">
        <h2>{{ promo.title }}</h2>
        <p>{{ promo.description }}</p>

        <button class="promo-btn">
          {{ promo.buttonText }}
        </button>
      </div>

      <div class="promo-cards">
        <div class="card card-1" />
        <div class="card card-2" />
        <div class="card card-3" />
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   PROMO WRAPPER
====================== */
.gift-card-promo {
  margin-top: 64px;
}

/* ======================
   PROMO CARD
====================== */
.promo-inner {
  position: relative;
  display: flex;
  justify-content: space-between;
  gap: 40px;

  padding: 36px 40px;
  border-radius: 24px;
  background: linear-gradient(
    135deg,
    #0f172a 0%,
    #020617 100%
  );
  overflow: hidden;
}

/* ======================
   TEXT
====================== */
.promo-text {
  max-width: 420px;
}

.promo-text h2 {
  font-size: 24px;
  font-weight: 600;
  color: #ffffff;
  margin-bottom: 12px;
}

.promo-text p {
  font-size: 15px;
  line-height: 1.6;
  color: #cbd5e1;
}

/* ======================
   BUTTON
====================== */
.promo-btn {
  margin-top: 22px;
  padding: 12px 20px;
  border-radius: 12px;
  border: none;
  background: #2563eb;
  color: #ffffff;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: background .25s ease, transform .25s ease;
}

.promo-btn:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

/* ======================
   CARDS VISUAL
====================== */
.promo-cards {
  position: relative;
  width: 260px;
  height: 180px;
}

.card {
  position: absolute;
  width: 180px;
  height: 120px;
  border-radius: 14px;
  background: linear-gradient(
    135deg,
    #334155,
    #1e293b
  );
  box-shadow: 0 18px 40px rgba(0,0,0,.45);
}

/* individual offsets */
.card-1 {
  top: 40px;
  left: 0;
  transform: rotate(-8deg);
}

.card-2 {
  top: 20px;
  left: 40px;
  transform: rotate(0deg);
}

.card-3 {
  top: 0;
  left: 80px;
  transform: rotate(8deg);
}

/* ======================
   DARK MODE
====================== */
:root.dark .promo-inner {
  background: linear-gradient(
    135deg,
    #020617 0%,
    #020617 100%
  );
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 768px) {
  .promo-inner {
    flex-direction: column;
    gap: 28px;
  }

  .promo-cards {
    align-self: center;
  }
}

@media (max-width: 640px) {
  .promo-inner {
    padding: 28px 22px;
  }

  .promo-text h2 {
    font-size: 20px;
  }
}
</style>