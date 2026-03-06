<script setup>
import { ref, onMounted, computed } from "vue"
import {
  Menu,
  X,
  Heart,
  ShoppingCart,
  LogIn,
  ChevronDown,
  Sun,
  Moon
} from "lucide-vue-next"

/* 🔍 SEARCH */
import SearchInput from "@/components/search/SearchInput.vue"

/* ================= AUTH ================= */
import { useAuthModalStore } from "@/stores/authModal"
const authModal = useAuthModalStore()

/* ================= CART ================= */
import { useCartStore } from "@/stores/cart"
const cart = useCartStore()
const cartCount = computed(() => cart.count)

/* ================= FAVORITES ================= */
import { useFavoritesStore } from "@/stores/favorites"
const favorites = useFavoritesStore()
const favoritesCount = computed(() => favorites.count)

/* ===== PROPS ===== */
defineProps({
  open: { type: Boolean, default: false }
})

const emit = defineEmits(["toggleCatalog"])
const toggleCatalog = () => emit("toggleCatalog")

/* ===== LANG ===== */
const langOpen = ref(false)
const currentLang = ref("RU")

const languages = [
  { code: "RU", flag: "fi-ru", label: "Русский" },
  { code: "UZ", flag: "fi-uz", label: "O'zbekcha" },
  { code: "EN", flag: "fi-gb", label: "English" },
]

const selectLang = (lang) => {
  currentLang.value = lang.code
  langOpen.value = false
}

/* ===== THEME ===== */
const theme = ref("dark")

const applyTheme = () => {
  document.documentElement.classList.toggle("dark", theme.value === "dark")
  localStorage.setItem("theme", theme.value)
}

const toggleTheme = () => {
  theme.value = theme.value === "dark" ? "light" : "dark"
  applyTheme()
}

onMounted(() => {
  theme.value = localStorage.getItem("theme") || "dark"
  applyTheme()
  cart.load()
})
</script>


<template>
  <header class="w-full bg-white text-gray-900 dark:bg-[#0f1621] dark:text-white">

    <!-- ================= TOP BAR ================= -->
    <div
      class="border-b text-sm
             bg-gray-100 text-gray-600
             dark:bg-[#0b1320] dark:text-gray-300 dark:border-[#1f2a3a]"
    >
      <div class="container flex justify-between items-center py-2">

        <!-- LINKS -->
        <div class="hidden sm:flex space-x-6">
          <router-link to="/stores" class="hover:text-black dark:hover:text-white transition">
            Магазины
          </router-link>
          <router-link to="/delivery" class="hover:text-black dark:hover:text-white transition">
            Доставка
          </router-link>
          <router-link to="/support" class="hover:text-black dark:hover:text-white transition">
            Поддержка
          </router-link>
        </div>

        <!-- RIGHT -->
        <div class="flex items-center space-x-4">

          <!-- THEME -->
          <button
            @click="toggleTheme"
            class="p-1.5 rounded-md hover:bg-gray-200 dark:hover:bg-[#1a2535] transition"
          >
            <Sun v-if="theme === 'dark'" class="w-4 h-4" />
            <Moon v-else class="w-4 h-4" />
          </button>

          <!-- LANG -->
          <div class="relative">
            <button
              @click="langOpen = !langOpen"
              class="flex items-center space-x-1 hover:text-black dark:hover:text-white transition"
            >
              <span :class="`fi ${languages.find(l => l.code === currentLang)?.flag}`"></span>
              <span>{{ currentLang }}</span>
              <ChevronDown
                class="w-4 h-4 transition"
                :class="langOpen && 'rotate-180'"
              />
            </button>

            <div
              v-if="langOpen"
              class="absolute right-0 mt-2 w-36 rounded-lg shadow-xl z-50
                     bg-white border border-gray-200
                     dark:bg-[#182230] dark:border-[#2a3444]"
            >
              <div
                v-for="lang in languages"
                :key="lang.code"
                @click="selectLang(lang)"
                class="px-4 py-2 flex items-center space-x-2 cursor-pointer
                       hover:bg-gray-100 dark:hover:bg-[#223048]"
              >
                <span :class="`fi ${lang.flag}`"></span>
                <span>{{ lang.label }}</span>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>

    <!-- ================= MAIN HEADER ================= -->
    <div
      class="border-b shadow-sm
             bg-white border-gray-200
             dark:bg-[#121c2b] dark:border-[#1f2a3a]"
    >
      <div class="container main-container flex items-center gap-4 py-4">

        <!-- LOGO -->
        <router-link to="/" class="text-2xl font-bold shrink-0">
          Lazarit
        </router-link>

        <!-- CATALOG -->
        <button
          @click="toggleCatalog"
          class="flex items-center px-4 py-2 rounded-lg space-x-2 font-semibold
                 bg-blue-600 text-white hover:bg-blue-700
                 transition active:scale-95"
        >
          <div class="relative w-6 h-6">
            <Menu
              class="absolute inset-0 transition-all duration-300"
              :class="open ? 'opacity-0 rotate-90 scale-75' : 'opacity-100'"
            />
            <X
              class="absolute inset-0 transition-all duration-300"
              :class="open ? 'opacity-100' : 'opacity-0 -rotate-90 scale-75'"
            />
          </div>
          <span class="hidden sm:inline">Каталог</span>
        </button>

        <!-- 🔍 SEARCH (ЧЕРЕЗ КОМПОНЕНТ) -->
        <div class="hidden md:flex flex-1">
          <SearchInput />
        </div>

        <!-- RIGHT ICONS -->
        <div class="flex items-center space-x-4">

          <!-- LOGIN -->
          <button
            @click="authModal.show('login')"
            class="hidden sm:flex items-center space-x-1 hover:text-blue-600 transition"
          >
            <LogIn class="w-5 h-5" />
            <span>Войти</span>
          </button>

          <!-- ❤️ FAVORITES -->
          <router-link to="/favorites" class="relative group">
            <Heart class="w-5 h-5 transition-colors group-hover:text-red-500" />
            <span
              v-if="favoritesCount > 0"
              class="absolute -top-2 -right-2
                     min-w-[18px] h-[18px]
                     bg-blue-500 text-white text-xs
                     rounded-full flex items-center justify-center px-1"
            >
              {{ favoritesCount }}
            </span>
          </router-link>

          <!-- 🛒 CART -->
          <router-link to="/cart" class="relative group">
            <ShoppingCart class="w-5 h-5 transition-colors group-hover:text-blue-500" />
            <span
              v-if="cartCount > 0"
              class="absolute -top-2 -right-2
                     min-w-[18px] h-[18px]
                     bg-red-500 text-white text-xs
                     rounded-full flex items-center justify-center px-1"
            >
              {{ cartCount }}
            </span>
          </router-link>

        </div>

      </div>
    </div>

  </header>
</template>


<style scoped>
.container {
  width: 100%;
  padding-left: 1rem;
  padding-right: 1rem;
}

@media (min-width: 768px) {
  .container {
    max-width: 1280px;
    margin: 0 auto;
  }
}

@media (min-width: 1536px) {
  .container {
    max-width: 1440px;
  }
}

.main-container {
  padding-left: 80px;
  padding-right: 50px;
}

@media (max-width: 1024px) {
  .main-container {
    padding-left: 32px;
    padding-right: 32px;
  }
}

@media (max-width: 640px) {
  .main-container {
    padding-left: 16px;
    padding-right: 16px;
  }
}
</style>