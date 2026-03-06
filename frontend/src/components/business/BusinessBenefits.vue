<script setup>
import {
  Receipt,
  Percent,
  Truck,
  ShieldCheck,
  Headset,
  Building2
} from "lucide-vue-next"

const benefits = [
  {
    icon: Receipt,
    title: "Оплата по счёту",
    text: "Работаем с юридическими лицами и ИП. Полный комплект закрывающих документов."
  },
  {
    icon: Percent,
    title: "Возврат НДС до 22%",
    text: "Покупка техники с возможностью возврата НДС — реальная экономия бюджета."
  },
  {
    icon: Truck,
    title: "Быстрая доставка",
    text: "Оперативная доставка по Ташкенту и всей территории Республики Узбекистан, включая крупные заказы."
  },
  {
    icon: ShieldCheck,
    title: "Официальная гарантия",
    text: "Только оригинальная техника с официальной гарантией производителя."
  },
  {
    icon: Headset,
    title: "Персональный менеджер",
    text: "Отдельный специалист сопровождает вас на всех этапах покупки."
  },
  {
    icon: Building2,
    title: "Комплексные поставки",
    text: "Оснащение офисов, складов и объектов под ключ."
  }
]
</script>

<template>
  <section class="business-benefits">
    <div class="container">

      <h2 class="business-section-title">
        Преимущества для бизнеса
      </h2>

      <p class="business-section-subtitle">
        Мы знаем, как важно бизнесу экономить время, деньги и ресурсы
      </p>

      <div class="benefits-grid">
        <div
          v-for="item in benefits"
          :key="item.title"
          class="benefit-card"
        >
          <div class="benefit-header">
            <component :is="item.icon" class="benefit-icon" />
            <h3 class="benefit-title">
              {{ item.title }}
            </h3>
          </div>

          <p class="benefit-text">
            {{ item.text }}
          </p>
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
.business-benefits {
  padding: 96px 0;
}

/* TITLE */
.business-section-title {
  font-size: 32px;
  font-weight: 800;
  text-align: center;
  margin-bottom: 12px;
  color: #0f172a;
}

.business-section-subtitle {
  text-align: center;
  max-width: 620px;
  margin: 0 auto 48px;
  font-size: 15px;
  color: #334155;
}

/* GRID */
.benefits-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 26px;
}

/* CARD — CONTENT STYLE */
.benefit-card {
  padding: 28px 26px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  background: transparent;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
  transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}

/* HOVER */
.benefit-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
  transform: translateY(-2px);
}

/* HEADER */
.benefit-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

/* ICON — СИНИЕ В ОБОИХ РЕЖИМАХ */
.benefit-icon {
  width: 24px;
  height: 24px;
  color: #3b82f6; /* blue-500 */
  flex-shrink: 0;
}

/* TEXT */
.benefit-title {
  font-size: 17px;
  font-weight: 600;
  margin: 0;
  color: #0f172a;
}

.benefit-text {
  font-size: 14px;
  color: #334155;
  line-height: 1.55;
}

/* DARK MODE */
:root.dark .business-section-title {
  color: #e5e7eb;
}

:root.dark .business-section-subtitle {
  color: #cbd5e1;
}

:root.dark .benefit-card {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.4);
}

:root.dark .benefit-card:hover {
  border-color: #334155;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.6);
}

:root.dark .benefit-title {
  color: #e5e7eb;
}

:root.dark .benefit-text {
  color: #cbd5e1;
}

/* ADAPTIVE */
@media (max-width: 1024px) {
  .benefits-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .benefits-grid {
    grid-template-columns: 1fr;
  }

  .business-section-title {
    font-size: 26px;
  }
}
</style>
