<script setup>
import { computed } from "vue"
import { Calendar } from "lucide-vue-next"
import { RouterLink } from "vue-router"

import PromotionBadge from "./PromotionBadge.vue"
import { formatDate, isEndingToday } from "@/utils/date"

const props = defineProps({
  promo: {
    type: Object,
    required: true,
  },
})

const isEnded = computed(() => {
  if (!props.promo?.endsAt) return false
  return new Date(props.promo.endsAt).getTime() <= Date.now()
})

/* =====================
   MAIN BADGE TEXT
===================== */
const mainBadgeText = computed(() => {
  const p = props.promo
  if (!p || isEnded.value) return null

  switch (p.type) {
    case "hot":
      return "Выгодно"

    case "discount":
      return p.discount
        ? `−${p.discount}%`
        : "Скидка"

    case "cashback":
      return p.cashback
        ? `Кешбэк ${p.cashback}%`
        : "Кешбэк"

    default:
      return null
  }
})
</script>


<template>
  <RouterLink
    v-if="promo?.slug"
    :to="`/promotions/${promo.slug}`"
    class="promo-card"
    :class="{ ended: isEnded }"
  >
    <!-- BACKGROUND -->
    <img
      :src="promo.image"
      :alt="promo.title"
      class="promo-bg"
    />

    <!-- CONTENT -->
    <div class="promo-content">
      <h3 class="promo-title">
        {{ promo.title }}
      </h3>

      <p class="promo-text">
        {{ promo.text }}
      </p>

      <div class="promo-meta">
        <!-- DATE -->
        <div class="promo-date">
          <Calendar class="w-4 h-4" />
          <span>До {{ formatDate(promo.endsAt) }}</span>
        </div>

        <!-- BADGES -->
        <div class="promo-badges">
          <!-- ОСНОВНОЙ -->
          <PromotionBadge
            v-if="mainBadgeText"
            :text="mainBadgeText"
            variant="standard"
          />

          <!-- СЕГОДНЯ -->
          <PromotionBadge
            v-if="isEndingToday(promo.endsAt) && !isEnded"
            text="Сегодня"
            variant="featured"
          />

          <!-- ЗАВЕРШЕНА -->
          <PromotionBadge
            v-if="isEnded"
            text="Завершена"
            variant="standard"
          />
        </div>
      </div>
    </div>
  </RouterLink>
</template>


<style scoped>
/* =====================================================
   CARD BASE
===================================================== */
.promo-card {
  position: relative;
  overflow: hidden;
  display: block;
  min-height: 220px;
  border-radius: 20px;
  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

/* hover */
.promo-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.25);
}

/* =====================================================
   ENDED STATE
===================================================== */
.promo-card.ended {
  opacity: 0.55;
  pointer-events: none;
}

/* =====================================================
   BACKGROUND IMAGE
===================================================== */
.promo-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  z-index: 0;
  transition: transform .4s ease;
}

.promo-card:hover .promo-bg {
  transform: scale(1.06);
}

/* =====================================================
   🔥 OVERLAY (ГЛАВНОЕ)
===================================================== */
.promo-card::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 1;

  background: linear-gradient(
    180deg,
    rgba(0, 0, 0, 0.55) 0%,
    rgba(0, 0, 0, 0.65) 100%
  );
}

/* =====================================================
   CONTENT
===================================================== */
.promo-content {
  position: relative;
  z-index: 2;
  padding: 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  color: #ffffff;
}

/* =====================================================
   TEXT
===================================================== */
.promo-title {
  font-size: 18px;
  font-weight: 700;
}

.promo-text {
  font-size: 13px;
  line-height: 1.5;
  max-width: 420px;
  opacity: 0.9;
}

/* =====================================================
   META
===================================================== */
.promo-meta {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-top: 6px;
  flex-wrap: wrap;
}

.promo-date {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  opacity: 0.85;
}

.promo-badges {
  display: flex;
  gap: 6px;
}

/* =====================================================
   LIGHT THEME (немного светлее overlay)
===================================================== */
:root:not(.dark) .promo-card::before {
  background: linear-gradient(
    180deg,
    rgba(0, 0, 0, 0.45) 0%,
    rgba(0, 0, 0, 0.55) 100%
  );
}

</style>