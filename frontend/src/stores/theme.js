import { defineStore } from "pinia"

export const useThemeStore = defineStore("theme", {
  state: () => ({
    theme: "light" // 👈 СВЕТЛАЯ ПО УМОЛЧАНИЮ
  }),

  actions: {
    init() {
      // 1️⃣ Берём сохранённую тему
      const saved = localStorage.getItem("theme")

      // 2️⃣ Если нет — ставим light
      this.theme = saved || "light"

      // 3️⃣ Применяем
      this.apply()
    },

    toggle() {
      this.theme = this.theme === "dark" ? "light" : "dark"
      this.apply()
    },

    apply() {
      const html = document.documentElement

      if (this.theme === "dark") {
        html.classList.add("dark")
      } else {
        html.classList.remove("dark")
      }

      localStorage.setItem("theme", this.theme)
    },

    // 🔮 если позже придёт с backend
    setFromBackend(theme) {
      if (theme === "dark" || theme === "light") {
        this.theme = theme
        this.apply()
      }
    }
  }
})
