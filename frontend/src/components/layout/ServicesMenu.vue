<script setup>
import {
  Gift,
  Truck,
  CreditCard,
  ShieldCheck,
  Smartphone,
  RefreshCw,
  HandCoins,
  Store,
  Sparkles,
  BadgePercent,
  MessageSquare
} from "lucide-vue-next"

defineProps({
  open: { type: Boolean, default: false }
})

/* 🔥 ДОБАВИЛИ НОВОЕ СОБЫТИЕ */
const emit = defineEmits([
  "open-feedback",
  "open-smartphone-setup",
  "close"
])

const services = [
  {
    title: "Программа лояльности",
    desc: "Бонусы и привилегии",
    icon: HandCoins,
    to: "/bonuses"
  },
  {
    title: "Подарочные карты",
    desc: "Дарите свободу выбора",
    icon: Gift,
    to: "/giftcard"
  },
  {
    title: "Trade-in",
    desc: "Сдайте старую технику",
    icon: RefreshCw,
    to: "/tradein"
  },
  {
    title: "Доставка",
    desc: "Доставим вашу покупку",
    icon: Truck,
    to: "/delivery"
  },
  {
    title: "Самовывоз",
    desc: "Пункты рядом с вами",
    icon: Store,
    to: "/stores"
  },
  {
    title: "Рассрочка",
    desc: "Покупайте сейчас, платите потом",
    icon: CreditCard,
    to: "/credit"
  },

  /* 🔥 ВОТ ОН — СМАРТФОН */
  {
    title: "Настройка смартфона",
    desc: "Подготовим устройство",
    icon: Smartphone,
    action: "smartphone-setup"
  },

  {
    title: "VIP сервис",
    desc: "Расширенная гарантия",
    icon: ShieldCheck,
    to: "/vipservice"
  },
  {
    title: "Обмен и возврат",
    desc: "Обменивайте технику",
    icon: RefreshCw,
    to: "/returns"
  },
  {
    title: "Выгодные предложения",
    desc: "Спецпредложения",
    icon: BadgePercent,
    to: "/promotions"
  },
  {
    title: "Идеи подарков",
    desc: "Подборки для близких",
    icon: Sparkles,
    to: "/giftideas"
  },
  {
    title: "Обратная связь",
    desc: "Ваше мнение важно",
    icon: MessageSquare,
    action: "feedback"
  }
]
</script>

<template>
  <transition name="services-slide">
    <div
      v-if="open"
      class="services-wrapper absolute left-0 w-full z-[60]"
      style="top: 185px"
    >
      <div class="container services-container rounded-2xl shadow-xl p-6">

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <template v-for="s in services" :key="s.title">

            <!-- 🔵 ОБРАТНАЯ СВЯЗЬ -->
            <button
              v-if="s.action === 'feedback'"
              type="button"
              class="service-link w-full text-left"
              @click="
                emit('open-feedback');
                emit('close')
              "
            >
              <div class="service-card flex items-start space-x-4 p-4 rounded-xl transition">
                <component :is="s.icon" class="w-10 h-10 service-icon" />
                <div>
                  <div class="font-semibold mb-1">{{ s.title }}</div>
                  <div class="service-desc text-sm">{{ s.desc }}</div>
                </div>
              </div>
            </button>

            <!-- 📱 НАСТРОЙКА СМАРТФОНА -->
            <button
              v-else-if="s.action === 'smartphone-setup'"
              type="button"
              class="service-link w-full text-left"
              @click="
                emit('open-smartphone-setup');
                emit('close')
              "
            >
              <div class="service-card flex items-start space-x-4 p-4 rounded-xl transition">
                <component :is="s.icon" class="w-10 h-10 service-icon" />
                <div>
                  <div class="font-semibold mb-1">{{ s.title }}</div>
                  <div class="service-desc text-sm">{{ s.desc }}</div>
                </div>
              </div>
            </button>

            <!-- 🔗 ОСТАЛЬНЫЕ -->
            <router-link
              v-else
              :to="s.to"
              class="service-link"
            >
              <div class="service-card flex items-start space-x-4 p-4 rounded-xl transition">
                <component :is="s.icon" class="w-10 h-10 service-icon" />
                <div>
                  <div class="font-semibold mb-1">{{ s.title }}</div>
                  <div class="service-desc text-sm">{{ s.desc }}</div>
                </div>
              </div>
            </router-link>

          </template>
        </div>

      </div>
    </div>
  </transition>
</template>


<style scoped>
/* ================= АНИМАЦИЯ ================= */
.services-slide-enter-active,
.services-slide-leave-active {
  transition: all 0.25s ease;
}
.services-slide-enter-from,
.services-slide-leave-to {
  opacity: 0;
  transform: translateY(-15px);
}

/* ================= LINKS / BUTTON RESET ================= */
.service-link {
  text-decoration: none;
  color: inherit;
}

/* ❌ УБИРАЕМ FOCUS / ACTIVE СВЕЧЕНИЕ */
button.service-link {
  background: none;
  border: none;
  outline: none;
  padding: 0;
  text-align: left;

  /* tailwind ring reset */
  --tw-ring-offset-shadow: none;
  --tw-ring-shadow: none;
}

button.service-link:focus,
button.service-link:focus-visible,
button.service-link:active {
  outline: none;
  box-shadow: none;
}

/* ================= СВЕТЛАЯ ТЕМА ================= */
.services-container {
  background: #ffffff;
  border: 1px solid #e5e7eb;
}

.service-card {
  background: #f8fafc;
  transition: background .25s ease, transform .25s ease;
}

.service-card:hover {
  background: #eef2ff;
  transform: translateY(-2px);
}

.service-icon {
  color: #2563eb;
}

.service-desc {
  color: #64748b;
}

/* ================= ТЁМНАЯ ТЕМА ================= */
:root.dark .services-container {
  background: #111a27;
  border: 1px solid #1f2a3a;
}

:root.dark .service-card {
  background: #141f2d;
}

:root.dark .service-card:hover {
  background: #1c2b3d;
}

:root.dark .service-icon {
  color: #60a5fa;
}

:root.dark .service-desc {
  color: #94a3b8;
}

/* ================= CONTAINER ================= */
.container {
  width: 100%;
  padding-left: 1rem;
  padding-right: 1rem;
}

@media (min-width: 768px) {
  .container {
    max-width: 1280px;
    margin: 0 auto;
  }
}

@media (min-width: 1536px) {
  .container {
    max-width: 1440px;
  }
}

</style>
