// src/main.js
import { createApp } from "vue"
import App from "./App.vue"
import router from "./router"
import { createPinia } from "pinia"

// ==========================
// СТИЛИ
// ==========================

// TailwindCSS
import "./assets/main.css"

// 🔥 ГЛОБАЛЬНЫЕ СТИЛИ ТЕМЫ
import "./assets/theme.css"

// ==========================
// ИКОНКИ
// ==========================

// Lucide Icons
import * as LucideIcons from "lucide-vue-next"

// Flag Icons (CSS)
import "flag-icons/css/flag-icons.min.css"

// ==========================
// THEME SERVICE (ГЛОБАЛЬНО)
// ==========================

import { ThemeService } from "@/services/theme.service"

// 👉 Применяем тему ДО создания приложения
ThemeService.init()

// ==========================
// CURRENCY (ГЛОБАЛЬНО)
// ==========================

const formatCurrency = (value) => {
  const number = Number(value || 0)

  return new Intl.NumberFormat("uz-UZ", {
    style: "currency",
    currency: "UZS",
    minimumFractionDigits: 0,
  }).format(number)
}

// ==========================
// СОЗДАНИЕ ПРИЛОЖЕНИЯ
// ==========================

const app = createApp(App)

// 🔥 Глобальный helper валюты
app.config.globalProperties.$currency = formatCurrency

// ==========================
// PINIA
// ==========================

const pinia = createPinia()
app.use(pinia)

// ==========================
// ROUTER
// ==========================

app.use(router)

// ==========================
// ГЛОБАЛЬНАЯ РЕГИСТРАЦИЯ ИКОНОК
// ==========================

Object.entries(LucideIcons).forEach(([name, component]) => {
  app.component(name, component)
})

// ==========================
// АВТО-ЗАГРУЗКА STORE ПРИ СТАРТЕ
// ==========================

import { useFavoritesStore } from "@/stores/favorites"
import { useCartStore } from "@/stores/cart"

// ⚠️ Pinia уже подключена — можно безопасно вызывать stores
const favoritesStore = useFavoritesStore()
const cartStore = useCartStore()

favoritesStore.loadFavorites?.()
cartStore.load?.()

// ==========================
// МОНТИРОВАНИЕ
// ==========================

app.mount("#app")
