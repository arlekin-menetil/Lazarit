<script setup>
import { ref } from "vue"
import { X, Eye, EyeOff } from "lucide-vue-next"

const emit = defineEmits(["close", "switch", "next"])

const contact = ref("")
const password = ref("")
const password2 = ref("")
const error = ref("")

const showPassword = ref(false)
const showPassword2 = ref(false)

const submit = async () => {
  error.value = ""

  if (password.value !== password2.value) {
    error.value = "Пароли не совпадают"
    return
  }

  // 🔌 TODO: backend
  console.log("REGISTER:", {
    contact: contact.value,
    password: password.value
  })

  // ✅ переход к подтверждению
  emit("next")
}
</script>

<template>
  <!-- ✅ ОБЯЗАТЕЛЬНЫЙ ROOT -->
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

    <h2 class="text-2xl font-bold mb-2 text-tech-light text-center">
      Создание аккаунта
    </h2>

    <p class="text-sm text-tech-light/60 text-center mb-6">
      Укажите email или номер телефона
    </p>

    <form @submit.prevent="submit">
      <!-- CONTACT -->
      <div class="mb-4">
        <label class="text-tech-light text-sm">
          Email или номер телефона
        </label>
        <input
          v-model="contact"
          type="text"
          required
          autocomplete="username"
          class="w-full p-3 mt-1
                 bg-tech-bg border border-tech-primary2
                 text-white rounded-lg
                 focus:ring-2 focus:ring-tech-primary"
        />
      </div>

      <!-- PASSWORD -->
      <div class="mb-4">
        <label class="text-tech-light text-sm">
          Пароль
        </label>

        <div class="relative">
          <input
            v-model="password"
            :type="showPassword ? 'text' : 'password'"
            required
            autocomplete="new-password"
            class="w-full p-3 pr-12 mt-1
                   bg-tech-bg border border-tech-primary2
                   text-white rounded-lg
                   focus:ring-2 focus:ring-tech-primary"
          />

          <button
            type="button"
            @click="showPassword = !showPassword"
            class="absolute right-3 top-1/2 -translate-y-1/2
                   text-tech-light/60 hover:text-tech-light transition"
          >
            <Eye v-if="!showPassword" :size="20" />
            <EyeOff v-else :size="20" />
          </button>
        </div>
      </div>

      <!-- PASSWORD CONFIRM -->
      <div class="mb-6">
        <label class="text-tech-light text-sm">
          Повторите пароль
        </label>

        <div class="relative">
          <input
            v-model="password2"
            :type="showPassword2 ? 'text' : 'password'"
            required
            autocomplete="new-password"
            class="w-full p-3 pr-12 mt-1
                   bg-tech-bg border border-tech-primary2
                   text-white rounded-lg
                   focus:ring-2 focus:ring-tech-primary"
          />

          <button
            type="button"
            @click="showPassword2 = !showPassword2"
            class="absolute right-3 top-1/2 -translate-y-1/2
                   text-tech-light/60 hover:text-tech-light transition"
          >
            <Eye v-if="!showPassword2" :size="20" />
            <EyeOff v-else :size="20" />
          </button>
        </div>
      </div>

      <!-- ERROR -->
      <p v-if="error" class="text-red-400 text-sm mb-4 text-center">
        {{ error }}
      </p>

      <button
        type="submit"
        class="w-full
               bg-tech-primary hover:bg-tech-primary2
               text-white p-3 rounded-lg
               font-semibold transition"
      >
        Продолжить
      </button>
    </form>

    <p class="mt-6 text-center text-tech-light/70 text-sm">
      Уже есть аккаунт?
      <span
        class="text-tech-accent hover:underline cursor-pointer"
        @click="emit('switch')"
      >
        Войти
      </span>
    </p>

  </div>
</template>
