<script setup>
import { ref, onMounted } from "vue"
import { X } from "lucide-vue-next"

const emit = defineEmits(["close", "success"])

const code = ref(["", "", "", "", "", ""])
const inputs = ref([])
const error = ref("")

onMounted(() => {
  inputs.value[0]?.focus()
})

const onInput = (e, i) => {
  const value = e.target.value.replace(/\D/g, "")
  code.value[i] = value

  if (value && i < 5) {
    inputs.value[i + 1]?.focus()
  }
}

const onKeydown = (e, i) => {
  if (e.key === "Backspace" && !code.value[i] && i > 0) {
    inputs.value[i - 1]?.focus()
  }
}

const onPaste = (e) => {
  const pasted = e.clipboardData.getData("text").replace(/\D/g, "").slice(0, 6)
  pasted.split("").forEach((char, i) => {
    code.value[i] = char
  })
  inputs.value[Math.min(pasted.length, 5)]?.focus()
}

const submit = () => {
  const value = code.value.join("")
  error.value = ""

  if (value.length !== 6) {
    error.value = "Введите код полностью"
    return
  }

  console.log("VERIFY CODE:", value)

  // ✅ успех → возвращаемся к логину
  emit("success")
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

    <h2 class="text-2xl font-bold mb-2 text-tech-light text-center">
      Подтверждение
    </h2>

    <p class="text-sm text-tech-light/60 text-center mb-6">
      Введите код из SMS или email
    </p>

    <div
      class="flex justify-center gap-2 mb-4"
      @paste.prevent="onPaste"
    >
      <input
        v-for="(_, i) in code"
        :key="i"
        ref="inputs"
        maxlength="1"
        inputmode="numeric"
        v-model="code[i]"
        @input="onInput($event, i)"
        @keydown="onKeydown($event, i)"
        class="w-10 h-12 text-center text-lg font-semibold
               bg-tech-bg border border-tech-primary2
               text-white rounded-lg
               focus:ring-2 focus:ring-tech-primary"
      />
    </div>

    <p v-if="error" class="text-red-400 text-sm mb-4 text-center">
      {{ error }}
    </p>

    <button
      @click="submit"
      class="w-full bg-tech-primary hover:bg-tech-primary2
             text-white p-3 rounded-lg font-semibold transition"
    >
      Подтвердить
    </button>

  </div>
</template>
