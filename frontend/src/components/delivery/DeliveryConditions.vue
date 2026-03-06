<script setup>
import { ref, onMounted, onBeforeUnmount, watch } from "vue"
import {
  Clock,
  ArrowUpDown,
  Search,
  RotateCcw
} from "lucide-vue-next"

/* ================= ICONS ================= */
const Icons = {
  time: Clock,
  lift: ArrowUpDown,
  check: Search,
  return: RotateCcw
}

/* ================= DATA ================= */
const rows = [
  {
    icon: "time",
    label: "Время доставки",
    value: "10:00 – 22:00",
    details:
      "Доставка осуществляется ежедневно с 10:00 до 22:00. Возможны индивидуальные интервалы по согласованию."
  },
  {
    icon: "lift",
    label: "Подъём",
    value: "Бесплатно при наличии лифта",
    details:
      "Подъём на этаж осуществляется бесплатно при наличии исправного лифта. При отсутствии лифта стоимость рассчитывается отдельно."
  },
  {
    icon: "check",
    label: "Проверка",
    value: "До оплаты",
    details:
      "Вы можете проверить товар до оплаты: внешний вид, комплектацию и работоспособность."
  },
  {
  icon: "return",
  label: "Возврат",
  value: "Согласно законодательству РУз",
  details:
    "Возврат и обмен товара осуществляется в соответствии с законодательством Республики Узбекистан и правилами компании."
}
]

/* ================= MODAL ================= */
const active = ref(null)

const onKey = (e) => {
  if (e.key === "Escape") active.value = null
}

onMounted(() => {
  window.addEventListener("keydown", onKey)
})

onBeforeUnmount(() => {
  window.removeEventListener("keydown", onKey)
  document.body.style.overflow = ""
})

/* 🔒 BLOCK BODY SCROLL */
watch(active, (v) => {
  document.body.style.overflow = v !== null ? "hidden" : ""
})
</script>

<template>
  <section class="delivery-conditions">
    <h2 class="conditions-title">Условия доставки</h2>

    <div class="conditions-grid">
      <button
        v-for="(row, i) in rows"
        :key="row.label"
        class="condition-card"
        @click="active = i"
      >
        <div class="condition-head">
          <component :is="Icons[row.icon]" class="condition-icon" />
          <span class="label">{{ row.label }}</span>
        </div>

        <div class="value">{{ row.value }}</div>
      </button>
    </div>

    <!-- MODAL -->
    <transition name="modal">
      <div
        v-if="active !== null && rows[active]"
        class="fixed inset-0 z-50 flex items-center justify-center"
      >
        <!-- OVERLAY -->
        <div
          class="absolute inset-0 bg-black/60 backdrop-blur-sm"
          @click="active = null"
        />

        <!-- CARD -->
        <div class="modal-card" @click.stop>
          <button
            class="modal-close"
            @click="active = null"
            autofocus
          >
            ✕
          </button>

          <component
            :is="Icons[rows[active].icon]"
            class="modal-icon"
          />

          <h3 class="modal-title">
            {{ rows[active].label }}
          </h3>

          <p class="modal-text">
            {{ rows[active].details }}
          </p>
        </div>
      </div>
    </transition>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.delivery-conditions {
  max-width: 1280px;
  margin: 72px auto 0;
  padding: 0 24px;
}

.conditions-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 32px;
  color: #0f172a;
}

:root.dark .conditions-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.conditions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 24px;
}

/* ================= CARD ================= */
.condition-card {
  text-align: left;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 20px;
  padding: 22px 24px;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.06);
  cursor: pointer;
  transition: transform .25s ease, box-shadow .25s ease;
}

.condition-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0, 0, 0, 0.12);
}

:root.dark .condition-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0, 0, 0, 0.45);
}

/* ================= HEAD ================= */
.condition-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.condition-icon {
  width: 22px;
  height: 22px;
  color: #2563eb;
  flex-shrink: 0;
}

:root.dark .condition-icon {
  color: #3b82f6;
}

.label {
  font-size: 14px;
  font-weight: 600;
  color: #0f172a;
}

:root.dark .label {
  color: #e5e7eb;
}

.value {
  font-size: 14px;
  color: #475569;
}

:root.dark .value {
  color: #cbd5e1;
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
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
}

:root.dark .modal-card {
  background: #0b1220;
  border-color: #1f2a3a;
}

/* ================= MODAL CONTENT ================= */
.modal-icon {
  width: 28px;
  height: 28px;
  color: #2563eb;
  margin-bottom: 12px;
}

:root.dark .modal-icon {
  color: #3b82f6;
}

.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 10px;
  color: #0f172a;
}

:root.dark .modal-title {
  color: #e5e7eb;
}

.modal-text {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

:root.dark .modal-text {
  color: #cbd5e1;
}

/* ================= CLOSE BUTTON (ETALON) ================= */
.modal-close {
  position: absolute;
  top: 14px;
  right: 14px;

  width: 36px;
  height: 36px;
  border-radius: 50%;

  display: flex;
  align-items: center;
  justify-content: center;

  font-size: 18px;
  line-height: 1;

  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  color: #0f172a;

  cursor: pointer;
  transition:
    transform .25s ease,
    box-shadow .25s ease,
    background .2s ease;
}

.modal-close:hover {
  background: #e5e7eb;
  transform: rotate(90deg);
}

/* 🌙 DARK MODE */
:root.dark .modal-close {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

:root.dark .modal-close:hover {
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.4);
}

/* ================= ANIMATION ================= */
.modal-enter-active {
  animation: modal-in .25s ease-out;
}

.modal-leave-active {
  animation: modal-out .2s ease-in forwards;
}

@keyframes modal-in {
  from {
    opacity: 0;
    transform: scale(0.96);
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
    transform: scale(0.96);
  }
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .conditions-title {
    font-size: 22px;
  }
}
</style>
