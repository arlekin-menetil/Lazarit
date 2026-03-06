import { defineStore } from "pinia"
import { ref } from "vue"

export const useAuthModalStore = defineStore("authModal", () => {
  const open = ref(false)
  const mode = ref("login") // "login" | "register"

  const show = (newMode = "login") => {
    mode.value = newMode
    open.value = true
  }

  const close = () => {
    open.value = false
  }

  return {
    open,
    mode,
    show,
    close
  }
})