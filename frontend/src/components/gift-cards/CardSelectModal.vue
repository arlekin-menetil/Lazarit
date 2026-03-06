<script setup>
import { ref, onMounted, onBeforeUnmount } from "vue"
import {
  Phone,
  CreditCard,
  Crown
} from "lucide-vue-next"

const emit = defineEmits(["select", "close"])

const active = ref(true)

/* ================= ICONS MAP ================= */
const Icons = {
  digital: Phone,      
  classic: CreditCard,
  platinum: Crown
}

const cards = [
  {
    id: "digital",
    title: "Электронная карта",
    desc: "Мгновенная доставка на телефон",
  },
  {
    id: "classic",
    title: "Классическая карта",
    desc: "Физическая карта с доставкой",
  },
  {
    id: "platinum",
    title: "Платиновая карта",
    desc: "Премиальный статус и бонусы",
  },
]

const close = () => {
  active.value = false
  setTimeout(() => emit("close"), 200)
}

const onKey = (e) => e.key === "Escape" && close()

onMounted(() => window.addEventListener("keydown", onKey))
onBeforeUnmount(() => window.removeEventListener("keydown", onKey))
</script>

<template>
  <transition name="modal">
    <div
      v-if="active"
      class="fixed inset-0 z-50 flex items-center justify-center"
    >
      <!-- OVERLAY -->
      <div
        class="absolute inset-0 bg-black/60 backdrop-blur-sm"
        @click="close"
      />

      <!-- MODAL -->
      <div class="modal-card" @click.stop>
        <button class="modal-close" @click="close" autofocus>
          ✕
        </button>

        <h3 class="modal-title">Выберите тип карты</h3>

        <div class="cards">
          <button
            v-for="c in cards"
            :key="c.id"
            class="card"
            @click="emit('select', c); close()"
          >
            <div class="card-icon">
              <component :is="Icons[c.id]" />
            </div>

            <div class="card-content">
              <strong>{{ c.title }}</strong>
              <span>{{ c.desc }}</span>
            </div>
          </button>
        </div>
      </div>
    </div>
  </transition>
</template>

<style scoped>
/* ================= MODAL CARD (ETALON) ================= */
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

/* ================= TITLE ================= */
.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 18px;
  color: #0f172a;
}

:root.dark .modal-title {
  color: #e5e7eb;
}

/* ================= CLOSE BUTTON ================= */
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

  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  color: #0f172a;

  cursor: pointer;
  transition: transform .25s ease, background .2s ease;
}

.modal-close:hover {
  background: #e5e7eb;
  transform: rotate(90deg);
}

:root.dark .modal-close {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

/* ================= CARDS ================= */
.cards {
  display: grid;
  gap: 14px;
}

.card {
  display: flex;
  align-items: flex-start;
  gap: 14px;

  text-align: left;
  padding: 16px;
  border-radius: 16px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  cursor: pointer;

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .2s ease;
}

.card:hover {
  transform: translateY(-2px);
  border-color: #2563eb;
  box-shadow: 0 10px 26px rgba(37,99,235,.18);
}

/* 🌙 DARK */
:root.dark .card {
  background: #020617;
  border-color: #1e293b;
}

/* ================= ICON ================= */
.card-icon {
  width: 36px;
  height: 36px;
  border-radius: 12px;

  display: flex;
  align-items: center;
  justify-content: center;

  background: #eff6ff;
  color: #2563eb;
  flex-shrink: 0;

  transition: background .2s ease, color .2s ease;
}

.card:hover .card-icon {
  background: #2563eb;
  color: #ffffff;
}

:root.dark .card-icon {
  background: #020617;
  color: #60a5fa;
}

:root.dark .card:hover .card-icon {
  background: #2563eb;
  color: #ffffff;
}

/* ================= CONTENT ================= */
.card-content strong {
  display: block;
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 4px;
  color: #0f172a;
}

.card-content span {
  font-size: 14px;
  color: #475569;
}

:root.dark .card-content strong {
  color: #e5e7eb;
}

:root.dark .card-content span {
  color: #cbd5e1;
}

/* ================= ANIMATION ================= */
.modal-enter-active {
  animation: modal-in .25s ease-out;
}
.modal-leave-active {
  animation: modal-out .2s ease-in forwards;
}

@keyframes modal-in {
  from { opacity: 0; transform: scale(.96); }
  to { opacity: 1; transform: scale(1); }
}
@keyframes modal-out {
  from { opacity: 1; transform: scale(1); }
  to { opacity: 0; transform: scale(.96); }
}
</style>