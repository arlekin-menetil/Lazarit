<script setup>
import { ref } from "vue"
import { X } from "lucide-vue-next"

const emit = defineEmits(["close", "switch"])

const login = ref("")
const password = ref("")

const submit = async () => {
  // 🔌 backend позже
  localStorage.setItem("token", "demo-token")
  emit("close")
}
</script>

<template>
  <!-- ✅ ЕДИНСТВЕННЫЙ ROOT -->
  <div class="relative">

    <!-- CLOSE -->
    <button
      @click="emit('close')"
      class="absolute top-0 right-0 w-11 h-11 rounded-full
             flex items-center justify-center
             bg-tech-bg/90 hover:bg-tech-primary2/40 transition"
    >
      <X class="text-tech-light" :size="22" />
    </button>

    <h2 class="text-2xl font-bold mb-6 text-tech-light text-center">
      Вход в аккаунт
    </h2>

    <form @submit.prevent="submit">
      <div class="mb-4">
        <label class="text-tech-light text-sm">
          Email или телефон
        </label>
        <input
          v-model="login"
          type="text"
          required
          autocomplete="username"
          class="w-full p-3 mt-1
                 bg-tech-bg border border-tech-primary2
                 text-white rounded-lg
                 focus:ring-2 focus:ring-tech-primary"
        />
      </div>

      <div class="mb-6">
        <label class="text-tech-light text-sm">
          Пароль
        </label>
        <input
          v-model="password"
          type="password"
          required
          autocomplete="current-password"
          class="w-full p-3 mt-1
                 bg-tech-bg border border-tech-primary2
                 text-white rounded-lg
                 focus:ring-2 focus:ring-tech-primary"
        />
      </div>

      <button
        type="submit"
        class="w-full
               bg-tech-primary hover:bg-tech-primary2
               text-white p-3 rounded-lg
               font-semibold transition"
      >
        Войти
      </button>
    </form>

    <p class="mt-6 text-center text-tech-light/70 text-sm">
      Нет аккаунта?
      <span
        class="text-tech-accent hover:underline cursor-pointer"
        @click="emit('switch')"
      >
        Зарегистрируйтесь
      </span>
    </p>

  </div>
</template>
