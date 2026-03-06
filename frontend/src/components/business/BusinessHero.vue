<script setup>
import { ref } from "vue"
import FeedbackModal from "@/components/feedback/FeedbackModal.vue"

/* ================= MODAL STATE ================= */
const showFeedback = ref(false)
</script>

<template>
  <section class="business-hero">
    <div class="container">

      <span class="business-badge">Для бизнеса</span>

      <h1 class="business-title">
        Lazarit для бизнеса
      </h1>

      <p class="business-subtitle">
        Покупайте технику с оплатой по счёту<br />
        и возвращайте до <strong>22% НДС</strong>
      </p>

      <div class="business-actions">
      <router-link
        to="/support"
        class ="btn-primary inline-flex items-center justify-center"
        >
          Получить консультацию
        </router-link>

        <!-- 🔥 ОСТАВИТЬ ЗАЯВКУ -->
        <button
          class="btn-secondary"
          @click="showFeedback = true"
        >
          Оставить заявку
        </button>
      </div>

    </div>

    <!-- 🔥 MODAL -->
    <FeedbackModal v-model:open="showFeedback" />
  </section>
</template>

<style scoped>
/* ======================
   HERO — FIXED HEIGHT
====================== */
.business-hero {
  position: relative;
  margin: 24px auto 0;
  min-height: 460px;
  border-radius: 24px;
  overflow: hidden;
  display: flex;
  align-items: center;
}

/* BACKGROUND IMAGE */
.business-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: url("@/assets/sections/hero/business.jpg") center / cover no-repeat;
  z-index: 0;
}

/* LEFT DARK GRADIENT */
.business-hero::after {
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

/* CONTENT */
.container {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  padding: 0 50px 0 40px;
}

/* BADGE */
.business-badge {
  display: inline-block;
  padding: 6px 14px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 600;
  color: #93c5fd;
  background: rgba(147, 197, 253, 0.14);
  margin-bottom: 14px;
}

/* TITLE */
.business-title {
  max-width: 720px;
  font-size: 38px;
  font-weight: 700;
  line-height: 1.15;
  margin-bottom: 18px;
  color: #ffffff;
  letter-spacing: -0.02em;
  text-shadow: 0 3px 10px rgba(0,0,0,.45);
}

/* TEXT */
.business-subtitle {
  max-width: 560px;
  font-size: 16px;
  line-height: 1.6;
  color: #e5e7eb;
  margin-bottom: 32px;
  text-shadow: 0 2px 8px rgba(0,0,0,.4);
}

/* ACTIONS */
.business-actions {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

/* BUTTONS */
.btn-primary {
  padding: 14px 22px;
  border-radius: 14px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: #fff;
  font-weight: 700;
  border: none;
  cursor: pointer;
  transition: all .25s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 26px rgba(37,99,235,.35);
}

.btn-secondary {
  padding: 14px 22px;
  border-radius: 14px;
  background: transparent;
  border: 1px solid rgba(255,255,255,.18);
  color: #e5e7eb;
  font-weight: 600;
  cursor: pointer;
  transition: all .25s ease;
}

.btn-secondary:hover {
  border-color: #60a5fa;
  color: #60a5fa;
}

/* MOBILE */
@media (max-width: 640px) {
  .business-hero {
    min-height: 340px;
  }

  .container {
    padding: 0 20px;
  }

  .business-title {
    font-size: 28px;
  }

  .business-subtitle {
    font-size: 15px;
  }
}
</style>