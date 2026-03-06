<script setup>
import { ref } from "vue"
import { HelpCircle } from "lucide-vue-next"

const open = ref(null)

const faq = [
  {
    q: "В какое время работает служба поддержки?",
    a: "Служба поддержки работает ежедневно с 10:00 до 22:00. Вы можете обратиться к нам по телефону или электронной почте."
  },
  {
    q: "Как связаться с поддержкой?",
    a: "Вы можете позвонить нам по телефону, написать на электронную почту или воспользоваться формой обратной связи на сайте."
  },
  {
    q: "Где находится магазин?",
    a: "Наш магазин расположен по адресу: г. Ташкент, ул. Примерная, 12. Подробную схему проезда вы можете уточнить у оператора."
  },
  {
    q: "По каким вопросам можно обратиться в поддержку?",
    a: "Мы помогаем с заказами, доставкой, оплатой, возвратами, гарантийным обслуживанием и общими вопросами по работе магазина."
  }
]
</script>

<template>
  <section class="business-faq">
    <div class="container">

      <h2 class="business-section-title">
        Частые вопросы
      </h2>

      <div class="faq-grid">
        <div
          v-for="(item, i) in faq"
          :key="i"
          class="faq-card"
          :class="{ active: open === i }"
        >
          <button
            class="faq-head"
            @click="open = open === i ? null : i"
          >
            <div class="faq-head-left">
              <HelpCircle class="faq-icon" />
              <span class="faq-question">
                {{ item.q }}
              </span>
            </div>

            <span class="faq-arrow" :class="{ rotate: open === i }">
              ▼
            </span>
          </button>

          <div class="faq-body" v-show="open === i">
            <p>{{ item.a }}</p>
          </div>
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
.business-faq {
  padding: 64px 0 96px;
}

.container {
  max-width: 1100px;
  margin: 0 auto;
  padding: 0 24px;
}

/* TITLE */
.business-section-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 32px;
  color: #0f172a;
}

/* GRID */
.faq-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 26px;
  align-items: start;
}

@media (min-width: 1024px) {
  .faq-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* CARD */
.faq-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 24px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

.faq-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
  transform: translateY(-2px);
}

.faq-card.active {
  border-color: #94a3b8;
}

/* HEADER */
.faq-head {
  width: 100%;
  padding: 22px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: none;
  border: none;
  cursor: pointer;
  text-align: left;
}

.faq-head-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

/* ICON */
.faq-icon {
  width: 22px;
  height: 22px;
  color: #38bdf8;
  flex-shrink: 0;
}

/* QUESTION */
.faq-question {
  font-size: 15px;
  font-weight: 600;
  color: #0f172a;
}

/* ARROW */
.faq-arrow {
  font-size: 14px;
  color: #64748b;
  transition: transform .25s ease;
}

.faq-arrow.rotate {
  transform: rotate(180deg);
}

/* BODY */
.faq-body {
  padding: 0 24px 22px;
}

.faq-body p {
  font-size: 14px;
  color: #334155;
  line-height: 1.65;
}

/* DARK MODE */
:root.dark .business-section-title {
  color: #e5e7eb;
}

:root.dark .faq-card {
  background: #0b1220;
  border-color: #1f2937;
}

:root.dark .faq-question {
  color: #e5e7eb;
}

:root.dark .faq-body p {
  color: #cbd5e1;
}
</style>
