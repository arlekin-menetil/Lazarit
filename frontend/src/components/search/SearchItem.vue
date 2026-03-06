<script setup>
import { useRouter } from "vue-router"
import { useSearchStore } from "@/stores/search"

const props = defineProps({
  type: {
    type: String,
    required: true, // "product" | "brand"
  },
  item: {
    type: Object,
    required: true,
  },
})

const router = useRouter()
const search = useSearchStore()

const goTo = async () => {
  if (props.type === "product" && props.item.slug) {
    await router.push(`/product/${props.item.slug}`)
  }

  if (props.type === "brand" && props.item.name) {
    await router.push({
      path: "/catalog",
      query: { brand: props.item.name },
    })
  }

  // закрываем dropdown
  search.clear()
}
</script>

<template>
  <div
    @click="goTo"
    class="
      flex items-center justify-between
      px-3 py-2 rounded-lg
      cursor-pointer
      hover:bg-gray-100 dark:hover:bg-[#223048]
      transition
    "
  >
    <!-- BRAND -->
    <template v-if="type === 'brand'">
      <span class="font-medium text-gray-800 dark:text-gray-200">
        {{ item.name }}
      </span>

      <span class="text-xs text-gray-400">
        Бренд
      </span>
    </template>

    <!-- PRODUCT -->
    <template v-else>
      <div class="flex flex-col">
        <span class="text-sm font-medium text-gray-900 dark:text-white">
          {{ item.title }}
        </span>

        <span
          v-if="item.price"
          class="text-xs text-gray-500 dark:text-gray-400"
        >
          {{ item.price.toLocaleString() }} сум
        </span>
      </div>
    </template>
  </div>
</template>
