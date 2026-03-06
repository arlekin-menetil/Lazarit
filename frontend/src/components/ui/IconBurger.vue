<script setup>
defineProps({
  open: { type: Boolean, default: false }
})
</script>

<template>
  <div class="w-6 h-6 flex flex-col justify-center space-y-1 cursor-pointer">

    <!-- Полоса 1 -->
    <span
      class="block h-[3px] w-full bg-white rounded transition-all duration-300"
      :class="open ? 'rotate-45 translate-y-[6px]' : ''"
    ></span>

    <!-- Полоса 2 -->
    <span
      class="block h-[3px] w-full bg-white rounded transition-all duration-300"
      :class="open ? '-rotate-45 -translate-y-[6px]' : ''"
    ></span>

  </div>
</template>

<style scoped>
</style>
