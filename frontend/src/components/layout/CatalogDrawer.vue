<script setup>
import { defineProps, defineEmits } from "vue"
import { useRouter } from "vue-router"
import {
  Smartphone,
  Laptop,
  Tv,
  Gamepad2,
  Headphones,
  WashingMachine,
  HeartPulse,
  Home,
  X
} from "lucide-vue-next"

defineProps({
  open: Boolean
})

const emit = defineEmits(["close"])
const router = useRouter()

const categories = [
  { name: "Смартфоны и гаджеты", slug: "smartfony", icon: Smartphone },
  { name: "Ноутбуки и компьютеры", slug: "laptops", icon: Laptop },
  { name: "Телевизоры и Hi-Fi", slug: "tv", icon: Tv },
  { name: "Игры и приставки", slug: "games", icon: Gamepad2 },
  { name: "Наушники", slug: "headphones", icon: Headphones },
  { name: "Бытовая техника", slug: "appliances", icon: WashingMachine },
  { name: "Красота и здоровье", slug: "health", icon: HeartPulse },
  { name: "Для дома", slug: "home", icon: Home }
]

const goToCatalog = (cat) => {
  emit("close")

  router.push({
    name: "catalog-root",
    params: {
      category: cat.slug
    }
  })
}
</script>

<template>
  <!-- OVERLAY -->
  <transition name="fade">
    <div
      v-if="open"
      class="fixed inset-0 bg-black/40 z-40 lg:hidden"
      @click="emit('close')"
    />
  </transition>

  <!-- DRAWER -->
  <transition name="slide-left">
    <aside
      v-if="open"
      class="
        fixed inset-0 z-50
        bg-white text-gray-900
        dark:bg-[#0f1621] dark:text-white
        border-r border-gray-200 dark:border-[#1f2a3a]
        shadow-2xl
        lg:inset-y-0 lg:left-0 lg:w-72
      "
    >
      <!-- HEADER -->
      <div class="flex items-center justify-between px-4 py-4 text-lg font-bold border-b">
        <span>Категории</span>

        <button
          class="lg:hidden p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-[#1a2535]"
          @click="emit('close')"
        >
          <X class="w-5 h-5" />
        </button>
      </div>

      <!-- LIST -->
      <ul class="p-4 space-y-2 overflow-y-auto h-[calc(100vh-72px)]">
        <li
          v-for="cat in categories"
          :key="cat.slug"
          @click="goToCatalog(cat)"
          class="flex items-center space-x-3 px-4 py-3 rounded-xl cursor-pointer
                 hover:bg-gray-100 dark:hover:bg-[#162232]"
        >
          <component
            :is="cat.icon"
            class="w-5 h-5 text-blue-600 dark:text-blue-400"
          />
          <span>{{ cat.name }}</span>
        </li>
      </ul>
    </aside>
  </transition>
</template>

<style scoped>
/* overlay */
.fade-enter-active,
.fade-leave-active {
  transition: opacity .25s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* drawer */
.slide-left-enter-active,
.slide-left-leave-active {
  transition: transform .3s ease, opacity .3s ease;
}
.slide-left-enter-from {
  transform: translateX(-100%);
  opacity: 0;
}
.slide-left-leave-to {
  transform: translateX(-100%);
  opacity: 0;
}
</style>