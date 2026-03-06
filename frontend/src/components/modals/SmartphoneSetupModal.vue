<script setup>
import { watch, onMounted, onBeforeUnmount } from "vue"
import { Smartphone } from "lucide-vue-next"

/* ================= PROPS / EMITS ================= */
const props = defineProps({
  open: { type: Boolean, default: false }
})

const emit = defineEmits(["update:open"])

/* ================= CLOSE ================= */
const close = () => emit("update:open", false)

/* ================= ESC ================= */
const onKey = (e) => {
  if (e.key === "Escape") close()
}

onMounted(() => {
  window.addEventListener("keydown", onKey)
})

onBeforeUnmount(() => {
  window.removeEventListener("keydown", onKey)
  document.body.style.overflow = ""
})

/* ================= BODY LOCK ================= */
watch(
  () => props.open,
  (v) => {
    document.body.style.overflow = v ? "hidden" : ""
  }
)
</script>

<template>
  <transition name="modal">
    <div
      v-if="open"
      class="fixed inset-0 z-50 flex items-center justify-center"
    >
      <!-- OVERLAY -->
      <div
        class="absolute inset-0 bg-black/60 backdrop-blur-sm"
        @click="close"
      />

      <!-- CARD -->
      <div class="modal-card" @click.stop>
        <!-- ICON (CENTER) -->
        <div class="modal-icon-wrap">
          <Smartphone class="modal-icon" />
        </div>

        <!-- TITLE -->
        <h3 class="modal-title">
          Настройка и защита смартфона
        </h3>

        <!-- TEXT -->
        <p class="modal-text">
          Для оформления услуги обратитесь к персональному консультанту
          в одном из розничных магазинов.
        </p>

        <!-- ACTION -->
        <button class="primary-btn" @click="close">
          Хорошо
        </button>
      </div>
    </div>
  </transition>
</template>

<style scoped>
/* ================= MODAL CARD ================= */
.modal-card {
  position: relative;
  width: 100%;
  max-width: 380px;
  padding: 32px 24px 26px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 20px 50px rgba(0,0,0,.25);
  text-align: center;
}

:root.dark .modal-card {
  background: #0b1220;
  border-color: #1f2a3a;
}

/* ================= ICON ================= */
.modal-icon-wrap {
  width: 56px;
  height: 56px;
  margin: 0 auto 14px;
  border-radius: 14px;

  display: flex;
  align-items: center;
  justify-content: center;

}


.modal-icon {
  width: 36px;
  height: 36px;
  color: #2563eb;
}

:root.dark .modal-icon {
  color: #3b82f6;
}

/* ================= CONTENT ================= */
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
  line-height: 1.5;
  color: #475569;
  margin-bottom: 22px;
}

:root.dark .modal-text {
  color: #94a3b8;
}

/* ================= BUTTON ================= */
.primary-btn {
  width: 100%;
  padding: 12px;
  border-radius: 12px;
  background: #2563eb;
  color: #ffffff;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: background .2s ease, transform .15s ease;
}

.primary-btn:hover {
  background: #1d4ed8;
}

.primary-btn:active {
  transform: scale(.98);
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
  to   { opacity: 1; transform: scale(1); }
}

@keyframes modal-out {
  from { opacity: 1; transform: scale(1); }
  to   { opacity: 0; transform: scale(.96); }
}
</style>