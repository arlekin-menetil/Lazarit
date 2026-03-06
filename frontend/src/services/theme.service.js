// src/services/theme.service.js
export const ThemeService = {
  get() {
    return localStorage.getItem("theme") || "dark"
  },

  set(theme) {
    localStorage.setItem("theme", theme)
    document.documentElement.classList.toggle("dark", theme === "dark")
  },

  toggle() {
    const next = this.get() === "dark" ? "light" : "dark"
    this.set(next)
    return next
  },

  init(themeFromBackend = null) {
    const theme = themeFromBackend || this.get()
    this.set(theme)
    return theme
  }
}
