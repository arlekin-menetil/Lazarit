<script setup>
import { ref, onMounted, onBeforeUnmount, watch } from "vue"
import { storeToRefs } from "pinia"
import { useAuthModalStore } from "@/stores/authModal"

import LoginForm from "./LoginForm.vue"
import RegisterForm from "./RegisterForm.vue"
import VerifyCodeForm from "./VerifyCodeForm.vue"

const emit = defineEmits(["close"])

/* ================= STORE ================= */
const authModal = useAuthModalStore()
const { open, mode: storeMode } = storeToRefs(authModal)

/*
  ЛОКАЛЬНОЕ состояние
  ⛔️ НЕ global ref
*/
const mode = ref("login")
// login | register | verify

/* ================= SYNC WITH STORE ================= */
watch(open, (val) => {
  if (val) {
    mode.value = storeMode.value || "login"
  }
})

/* ===== SWITCHERS ===== */
const toLogin = () => (mode.value = "login")
const toRegister = () => (mode.value = "register")
const toVerify = () => (mode.value = "verify")

/* ===== ESC ===== */
const onKey = (e) => {
  if (e.key === "Escape") close()
}

const close = () => {
  mode.value = "login" // всегда сбрасываем
  authModal.close()
  emit("close")
}

onMounted(() => window.addEventListener("keydown", onKey))
onBeforeUnmount(() => window.removeEventListener("keydown", onKey))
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

      <!-- MODAL -->
      <div
        class="relative w-full max-w-md
               bg-tech-card/70 backdrop-blur-md
               p-8 rounded-2xl shadow-2xl"
      >
        <!-- LOGIN -->
        <LoginForm
          v-if="mode === 'login'"
          @close="close"
          @switch="toRegister"
        />

        <!-- REGISTER -->
        <RegisterForm
          v-else-if="mode === 'register'"
          @close="close"
          @switch="toLogin"
          @next="toVerify"
        />

        <!-- VERIFY -->
        <VerifyCodeForm
          v-else-if="mode === 'verify'"
          @close="close"
          @success="toLogin"
        />
      </div>
    </div>
  </transition>
</template>

<style scoped>
.modal-enter-active,
.modal-leave-active {
  transition: all 0.35s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
  transform: scale(0.92) translateY(20px);
}
</style>