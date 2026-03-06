<script setup>
import { ref } from "vue"

const emit = defineEmits(["select", "loadMore"])

defineProps({
  stores: {
    type: Array,
    required: true
  },
  height: {
    type: String,
    default: "500px"
  }
})

const listRef = ref(null)

const onScroll = () => {
  const el = listRef.value
  if (!el) return

  const nearBottom =
    el.scrollTop + el.clientHeight >= el.scrollHeight - 40

  if (nearBottom) {
    emit("loadMore")
  }
}
</script>

<template>
  <div
    ref="listRef"
    class="
      w-full
      max-w-full
      box-border
      rounded-xl
      bg-white
      dark:bg-[#0f1621]
      border
      border-slate-200
      dark:border-[#1f2a3a]
      overflow-y-auto
      overflow-x-hidden
    "
    :style="{
      maxHeight: height,
      scrollbarGutter: 'stable'
    }"
    @scroll="onScroll"
  >
    <div
      v-for="(store, index) in stores"
      :key="store.id"
      @click="$emit('select', store)"
      class="
        w-full
        box-border
        p-4
        cursor-pointer
        transition
        hover:bg-slate-50
        dark:hover:bg-[#121b2a]
      "
      :class="index !== stores.length - 1
        ? 'border-b border-slate-200 dark:border-[#1f2a3a]'
        : ''"
    >
      <h3 class="font-semibold leading-snug break-words">
        {{ store.title }}
      </h3>

      <p class="text-sm opacity-70 mt-1 break-words">
        {{ store.address }}
      </p>

      <p class="text-sm mt-1">
        {{ store.hours }}
      </p>

      <a
        :href="`tel:${store.phone}`"
        class="
          inline-block
          mt-2
          text-sm
          font-medium
          text-blue-500
          hover:underline
          break-all
        "
        @click.stop
      >
        {{ store.phone }}
      </a>
    </div>
  </div>
</template>