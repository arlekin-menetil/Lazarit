// components/auth/useAuthState.js
import { ref } from "vue"

export const authMode = ref("login")
// login | register | verify

export const switchToLogin = () => {
  authMode.value = "login"
}

export const switchToRegister = () => {
  authMode.value = "register"
}

export const switchToVerify = () => {
  authMode.value = "verify"
}
