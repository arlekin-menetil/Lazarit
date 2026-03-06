<script setup>
import { ref, onMounted, onBeforeUnmount } from "vue"
import {
  Bike,
  Store,
  Truck,
  Package
} from "lucide-vue-next"

const active = ref(null)

/* 🔥 КАРТА ИКОНОК */
const Icons = {
  courier: Bike,
  pickup: Store,
  heavy: Truck,
  transport: Package
}

const methods = [
  {
  icon: "courier",
  title: "Курьером",
  text: "Доставка по Ташкенту и области.",
  details:
    "Курьерская доставка осуществляется ежедневно с 10:00 до 22:00 по городу Ташкенту и области. Бесплатно при заказе от определённой суммы."
  },
  {
    icon: "pickup",
    title: "Самовывоз",
    text: "Из розничного магазина.",
    details:
      "Вы можете бесплатно забрать заказ из нашего магазина. Перед визитом дождитесь подтверждения готовности заказа."
  },
  {
    icon: "heavy",
    title: "Крупногабарит",
    text: "Подъём и проверка.",
    details:
      "Доставка крупной техники с подъёмом на этаж. Проверка товара возможна до оплаты."
  },
  {
    icon: "transport",
    title: "Транспортная компания",
    text: "Доставка по Узбекистану.",
    details:
    "Отправка по всей территории Республики Узбекистан через транспортные компании. Стоимость рассчитывается по тарифам перевозчика."
  }
]

// ESC
const onKey = (e) => {
  if (e.key === "Escape") active.value = null
}

onMounted(() => window.addEventListener("keydown", onKey))
onBeforeUnmount(() => window.removeEventListener("keydown", onKey))
</script>

<template>
  <section class="delivery-steps">
    <h2 class="steps-title">Способы доставки</h2>

    <div class="steps-grid">
      <button
        v-for="(item, i) in methods"
        :key="item.title"
        @click="active = i"
        class="step-card"
      >
        <div class="step-head">
          <component
            :is="Icons[item.icon]"
            class="step-icon"
          />
          <h3>{{ item.title }}</h3>
        </div>

        <p>{{ item.text }}</p>
      </button>
    </div>

    <!-- MODAL -->
    <transition name="modal">
      <div
        v-if="active !== null"
        class="fixed inset-0 z-50 flex items-center justify-center"
      >
        <div
          class="absolute inset-0 bg-black/60 backdrop-blur-sm"
          @click="active = null"
        />

        <div class="modal-card">
          <button class="modal-close" @click="active = null">✕</button>

          <component
            :is="Icons[methods[active].icon]"
            class="modal-icon"
          />

          <h3 class="modal-title">
            {{ methods[active].title }}
          </h3>

          <p class="modal-text">
            {{ methods[active].details }}
          </p>
        </div>
      </div>
    </transition>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.delivery-steps {
  max-width: 1280px;
  margin: 72px auto 0;
  padding: 0 24px;
}

.steps-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 36px;
  color: #0f172a;
}

:root.dark .steps-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.steps-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 24px;
}

/* ================= CARD ================= */
.step-card {
  text-align: left;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 20px;
  padding: 26px 24px;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);
  transition: transform .25s ease, box-shadow .25s ease;
}

.step-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

/* 🌙 DARK */
:root.dark .step-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

:root.dark .step-card:hover {
  box-shadow: 0 18px 40px rgba(0,0,0,0.55);
}

/* ================= HEAD ================= */
.step-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.step-head h3 {
  font-size: 16px;
  font-weight: 600;
  margin: 0;
  color: #0f172a;
}

:root.dark .step-head h3 {
  color: #e5e7eb;
}

/* ICON */
.step-icon {
  width: 26px;
  height: 26px;
  color: #2563eb;
  flex-shrink: 0;
}

:root.dark .step-icon {
  color: #3b82f6;
}

/* TEXT */
.step-card p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

:root.dark .step-card p {
  color: #cbd5e1;
}

/* ================= MODAL OVERLAY ================= */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,.6);
  backdrop-filter: blur(6px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
}

/* ================= MODAL CARD ================= */
.modal-card {
  position: relative;
  width: 100%;
  max-width: 420px;
  padding: 26px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 20px 50px rgba(0,0,0,.25);
}

:root.dark .modal-card {
  background: #0b1220;
  border-color: #1f2a3a;
}

/* ICON */
.modal-icon {
  width: 28px;
  height: 28px;
  color: #2563eb;
  margin-bottom: 12px;
}

:root.dark .modal-icon {
  color: #3b82f6;
}

/* TITLE / TEXT */
.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 10px;
}

.modal-text {
  font-size: 14px;
  line-height: 1.6;
}

/* ================= CLOSE BUTTON (FIXED CENTER) ================= */
.modal-close {
  position: absolute;
  top: 12px;
  right: 12px;

  width: 36px;
  height: 36px;
  border-radius: 50%;

  display: flex;
  align-items: center;
  justify-content: center;

  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  color: #0f172a;

  cursor: pointer;
  transition:
    transform .25s ease,
    box-shadow .25s ease,
    background .2s ease;
}

.modal-close svg,
.modal-close span {
  width: 18px;
  height: 18px;
  display: block;
}

.modal-close:hover {
  transform: rotate(90deg);
}

/* 🌙 DARK */
:root.dark .modal-close {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

:root.dark .modal-close:hover {
  box-shadow: 0 0 0 3px rgba(59,130,246,.4);
}

/* ================= MODAL ANIMATION ================= */
.modal-enter-active {
  animation: modal-in .25s ease-out;
}

.modal-leave-active {
  animation: modal-out .2s ease-in forwards;
}

@keyframes modal-in {
  from {
    opacity: 0;
    transform: scale(.96);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@keyframes modal-out {
  from {
    opacity: 1;
    transform: scale(1);
  }
  to {
    opacity: 0;
    transform: scale(.96);
  }
}

/* ================= ADAPTIVE ================= */
@media (max-width: 640px) {
  .steps-title {
    font-size: 22px;
  }
}

</style>
