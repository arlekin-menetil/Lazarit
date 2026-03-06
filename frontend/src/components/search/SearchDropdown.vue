<script setup>
import { useSearchStore } from "@/stores/search"
import SearchItem from "./SearchItem.vue"
import { getImage } from "@/utils/imageResolver"

const search = useSearchStore()
</script>

<template>
  <div
    class="
      absolute left-0 right-0 mt-2
      bg-white dark:bg-[#182230]
      rounded-xl shadow-xl
      border border-gray-200 dark:border-[#2a3444]
      z-50 p-4
    "
  >
    <!-- БРЕНДЫ -->
    <div v-if="search.brands.length">
      <div class="text-xs text-gray-400 mb-2 uppercase tracking-wide">
        Бренды
      </div>

      <SearchItem
        v-for="b in search.brands"
        :key="b.name"
        type="brand"
        :item="b"
      />
    </div>

    <!-- ТОВАРЫ -->
    <div v-if="search.products.length" class="mt-4">
      <div class="text-xs text-gray-400 mb-2 uppercase tracking-wide">
        Товары
      </div>

      <div
        v-for="p in search.products"
        :key="p.id"
        class="
          flex items-center gap-3
          px-3 py-2 rounded-lg
          hover:bg-gray-100 dark:hover:bg-[#223048]
          transition cursor-pointer
        "
      >
        <!-- IMAGE -->
        <img
          :src="getImage(p)"
          alt=""
          class="
            w-10 h-10 rounded-md object-cover
            bg-gray-100 dark:bg-[#0b1320]
          "
        />

        <!-- INFO -->
        <div class="flex flex-col flex-1">
          <span class="text-sm font-medium text-gray-900 dark:text-white">
            {{ p.title }}
          </span>

          <span
            v-if="p.price"
            class="text-xs text-gray-500 dark:text-gray-400"
          >
            {{ p.price.toLocaleString() }} сум
          </span>
        </div>
      </div>
    </div>

    <!-- ПУСТО -->
    <div
      v-if="!search.loading && !search.brands.length && !search.products.length"
      class="text-sm text-gray-400 py-4 text-center"
    >
      Ничего не найдено
    </div>
  </div>
</template>
