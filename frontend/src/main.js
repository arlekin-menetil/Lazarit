// src/main.js
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'           // маршруты
import { createPinia } from 'pinia'     // Pinia

// TailwindCSS
import './assets/main.css'           // подключение Tailwind

// Lucide Icons (SVG)
import * as LucideIcons from 'lucide-vue-next'

// Vue Flag Icons (флажки)
import VueFlagIcons from 'vue-flag-icons'

const app = createApp(App)

// Pinia
app.use(createPinia())

// Vue Router
app.use(router)

// Lucide: регистрация глобально всех иконок
Object.entries(LucideIcons).forEach(([name, component]) => {
  app.component(name, component)
})

// Vue Flag Icons
app.use(VueFlagIcons)

app.mount('#app')
