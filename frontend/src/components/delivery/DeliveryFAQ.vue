<script setup>
import { ref } from "vue"
import { HelpCircle } from "lucide-vue-next"

const open = ref(null)

const faq = [
  {
    q: "Когда доставят заказ?",
    a: "Сроки зависят от наличия товара и выбранного способа доставки. Обычно доставка занимает 1–3 рабочих дня."
  },
  {
    q: "Можно ли выбрать время доставки?",
    a: "Да, при оформлении заказа можно выбрать удобный временной интервал."
  },
  {
    q: "Что делать, если товар повреждён?",
    a: "Вы можете отказаться от товара до оплаты или обратиться в службу поддержки."
  },
  {
    q: "Есть ли проверка товара?",
    a: "Да, проверка товара возможна до момента оплаты."
  }
]
</script>

<template>
  <section class="business-faq">
    <div class="container">

      <h2 class="business-section-title">
        Часто задаваемые вопросы
      </h2>

      <p class="business-section-subtitle">
        Ответы на основные вопросы покупателей
      </p>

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
  padding: 96px 0;
}

.container {
  padding: 0 24px;
}

/* TITLES */
.business-section-title {
  font-size: 32px;
  font-weight: 800;
  text-align: center;
  margin-bottom: 12px;
  color: #0f172a;
}

.business-section-subtitle {
  text-align: center;
  max-width: 640px;
  margin: 0 auto 56px;
  font-size: 15px;
  color: #334155;
}

/* GRID — 🔥 ФИКС ТУТ */
.faq-grid {
  max-width: 1100px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 26px;
  align-items: start;
}

/* CARD */
.faq-card {
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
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
  align-items: center;
  justify-content: space-between;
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
  color: #3b82f6;
  flex-shrink: 0;
}

/* TEXT */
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
  line-height: 1.6;
}

/* DARK MODE */
:root.dark .business-section-title {
  color: #e5e7eb;
}

:root.dark .business-section-subtitle {
  color: #cbd5e1;
}

:root.dark .faq-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.4);
}

:root.dark .faq-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.6);
}

:root.dark .faq-question {
  color: #e5e7eb;
}

:root.dark .faq-body p {
  color: #cbd5e1;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .faq-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .business-section-title {
    font-size: 26px;
  }
}
</style>