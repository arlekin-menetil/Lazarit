<script setup>
import { onMounted } from "vue"
import { Heart } from "lucide-vue-next"

const emit = defineEmits(["close"])

onMounted(() => {
  setTimeout(() => {
    emit("close")
  }, 2500)
})
</script>

<template>
  <div class="toast">
    <Heart class="icon" />
    <span>Избранное очищено</span>
  </div>
</template>

<style scoped>
.toast {
  position: fixed;
  top: 24px;
  right: 24px;
  z-index: 60;

  display: flex;
  align-items: center;
  gap: 10px;

  background: #0f172a;
  color: #ffffff;
  padding: 14px 18px;
  border-radius: 14px;

  font-size: 14px;
  font-weight: 500;

  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.35);
  animation: toast-in 0.3s ease;
}

/* ICON */
.icon {
  width: 18px;
  height: 18px;
  color: #f87171;
}

/* DARK MODE */
:root.dark .toast {
  background: #020617;
  border: 1px solid #1e293b;
}

/* ANIMATION (СПРАВА) */
@keyframes toast-in {
  from {
    opacity: 0;
    transform: translateX(16px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
</style>