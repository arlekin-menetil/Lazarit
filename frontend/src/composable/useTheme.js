// src/composables/useTheme.js
import { ref } from "vue"
import { ThemeService } from "@/services/theme.service"

const theme = ref(ThemeService.get())

export function useTheme() {
  const toggleTheme = async () => {
    theme.value = ThemeService.toggle()

    // 🔥 В БУДУЩЕМ:
    // await api.post("/user/theme", { theme: theme.value })
  }

  return {
    theme,
    toggleTheme
  }
}
