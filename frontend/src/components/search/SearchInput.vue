<script setup>
import { ref, watch, onMounted, onBeforeUnmount } from "vue"
import { useSearchStore } from "@/stores/search"
import SearchDropdown from "./SearchDropdown.vue"
import { Loader2 } from "lucide-vue-next"

const search = useSearchStore()
const input = ref("")
const wrapper = ref(null)

let timeout = null

// Debounce
watch(input, (val) => {
  clearTimeout(timeout)
  timeout = setTimeout(() => {
    search.search(val)
  }, 250)
})

// Clear (используется только для ESC и клика вне)
const clearSearch = () => {
  input.value = ""
  search.clear()
}

// ESC
const handleKey = (e) => {
  if (e.key === "Escape") clearSearch()
}

// Click outside
const handleClickOutside = (e) => {
  if (!wrapper.value) return
  if (!wrapper.value.contains(e.target)) clearSearch()
}

onMounted(() => {
  document.addEventListener("keydown", handleKey)
  document.addEventListener("mousedown", handleClickOutside)
})

onBeforeUnmount(() => {
  clearTimeout(timeout)
  document.removeEventListener("keydown", handleKey)
  document.removeEventListener("mousedown", handleClickOutside)
})
</script>

<template>
  <div ref="wrapper" class="relative w-full">

    <div class="relative">

      <!-- INPUT -->
      <input
        v-model="input"
        type="text"
        placeholder="Что ищете?"
        class="
          w-full px-4 py-3 pr-10 rounded-xl
          bg-white text-gray-900
          border border-gray-300
          shadow-sm
          focus:outline-none focus:border-blue-500
          transition
          dark:bg-[#0b1320]
          dark:text-white
          dark:border-[#1f2a3a]
        "
      />

      <!-- Loader -->
      <Loader2
        v-if="search.loading"
        class="
          absolute right-3 top-1/2 -translate-y-1/2
          w-4 h-4 animate-spin
          text-gray-500 dark:text-gray-300
        "
      />

    </div>

    <!-- Dropdown -->
    <SearchDropdown
      v-if="
        input.length >= 2 &&
        (search.loading ||
          search.products.length ||
          search.brands.length)
      "
    />

  </div>
</template>
