<script setup>
import {
  ShoppingCart,
  Truck,
  CreditCard,
  Building2,
  ClipboardList,
  Headset
} from "lucide-vue-next"

const steps = [
  {
    title: "Выберите товары",
    text: "Выберите понравившиеся товары на сайте и добавьте их в корзину.",
    icon: ShoppingCart
  },
  {
    title: "Способ доставки",
    text: "Выберите удобный способ доставки при оформлении заказа.",
    icon: Truck
  },
  {
    title: "Оплата по счёту",
    text: "В способе оплаты выберите пункт «Оплата по счёту».",
    icon: CreditCard
  },
  {
    title: "Данные организации",
    text: "Укажите название организации — остальные данные заполнятся автоматически.",
    icon: Building2
  },
  {
    title: "Контроль оплаты",
    text: "Отслеживайте счета и статус оплаты в личном кабинете.",
    icon: ClipboardList
  },
  {
    title: "Персональный менеджер",
    text: "Персональный консультант свяжется с вами и поможет на каждом этапе.",
    icon: Headset
  }
]
</script>

<template>
  <section class="business-steps">
    <div class="container">

      <h2 class="steps-title">
        Как оформить заказ для бизнеса
      </h2>

      <div class="steps-grid">
        <div
          v-for="(step, index) in steps"
          :key="index"
          class="step-card"
        >
          <div class="step-head">
            <div class="step-number">
              {{ index + 1 }}
            </div>

            <component :is="step.icon" class="step-icon" />
          </div>

          <h3 class="step-title">
            {{ step.title }}
          </h3>

          <p class="step-text">
            {{ step.text }}
          </p>
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
.business-steps {
  padding: 96px 0;
}

/* TITLE */
.steps-title {
  font-size: 32px;
  font-weight: 800;
  margin-bottom: 48px;
  letter-spacing: -0.02em;
  color: #0f172a;
}

/* GRID */
.steps-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px;
}

/* CARD */
.step-card {
  padding: 28px 26px 30px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

/* HOVER */
.step-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
  transform: translateY(-2px);
}

/* HEAD */
.step-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 18px;
}

/* NUMBER — СИНИЙ КРУЖОК + БЕЛАЯ ЦИФРА */
.step-number {
  width: 28px;
  height: 28px;
  border-radius: 999px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  background: #3b82f6; /* blue-500 */
  color: #ffffff;
}

/* ICON — СИНЯЯ */
.step-icon {
  width: 26px;
  height: 26px;
  color: #3b82f6; /* blue-500 */
}

/* TEXT */
.step-title {
  font-size: 17px;
  font-weight: 600;
  margin-bottom: 8px;
  color: #0f172a;
}

.step-text {
  font-size: 14px;
  color: #334155;
  line-height: 1.6;
}

/* DARK MODE */
:root.dark .steps-title {
  color: #e5e7eb;
}

:root.dark .step-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.4);
}

:root.dark .step-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.6);
}

:root.dark .step-title {
  color: #e5e7eb;
}

:root.dark .step-text {
  color: #cbd5e1;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .steps-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .steps-grid {
    grid-template-columns: 1fr;
  }

  .steps-title {
    font-size: 26px;
  }
}
</style>
