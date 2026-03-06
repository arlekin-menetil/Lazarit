<script setup>
import { ref } from "vue"
import { Info, List, ShieldCheck, CreditCard, Lock } from "lucide-vue-next"

const open = ref(null)

const items = [
  {
    title: "Какую информацию мы собираем?",
    icon: Info,
    text: "Мы можем собирать персональные данные, предоставленные пользователем при регистрации, оформлении заказа и обращении в поддержку."
  },
  {
    title: "Как мы используем полученную информацию?",
    icon: List,
    text: "Данные используются для обработки заказов, улучшения сервиса и связи с пользователем."
  },
  {
    title: "Политика защиты персональных данных",
    icon: ShieldCheck,
    text: "Мы применяем технические и организационные меры для защиты персональных данных."
  },
  {
    title: "Безопасность платежей",
    icon: CreditCard,
    text: "Все платежи проходят через защищённые каналы и сертифицированные платёжные системы."
  },
  {
    title: "Защита информации на сайте",
    icon: Lock,
    text: "Используются SSL-сертификаты и современные методы защиты информации."
  }
]
</script>

<template>
  <section class="business-faq">
    <div class="container">

      <h2 class="business-section-title">
        Политика конфиденциальности
      </h2>

      <div class="faq-grid">
        <div
          v-for="(item, i) in items"
          :key="i"
          class="faq-card"
          :class="{ active: open === i }"
        >
          <button
            class="faq-head"
            @click="open = open === i ? null : i"
          >
            <div class="faq-head-left">
              <component :is="item.icon" class="faq-icon" />
              <span class="faq-question">
                {{ item.title }}
              </span>
            </div>

            <span class="faq-arrow" :class="{ rotate: open === i }">
              ▼
            </span>
          </button>

          <div class="faq-body" v-show="open === i">
            <p>{{ item.text }}</p>
          </div>
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
.business-faq {
  padding: 72px 0 96px;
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

/* GRID — 🔥 ОБЯЗАТЕЛЬНО */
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
  line-height: 1.6;
}

/* DARK MODE */
:root.dark .business-section-title {
  color: #e5e7eb;
}

:root.dark .faq-card {
  border-color: #1f2937;
}

:root.dark .faq-question {
  color: #e5e7eb;
}

:root.dark .faq-body p {
  color: #cbd5e1;
}
</style>