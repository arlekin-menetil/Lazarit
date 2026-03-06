<script setup>
import { reactive, watch } from "vue"

const emit = defineEmits(["change"])

/* ✅ ЛОКАЛЬНОЕ СОСТОЯНИЕ */
const state = reactive({
  types: {
    shop: true,
    boutique: true,
    pickup: true,
  },
})

/* ✅ EMIT ПРИ ЛЮБОМ ИЗМЕНЕНИИ */
watch(
  () => state.types,
  (types) => {
    emit("change", {
      types: { ...types },
    })
  },
  {
    deep: true,
    immediate: true,
  }
)

/* ✅ TOGGLE */
function toggle(type) {
  state.types[type] = !state.types[type]
}
</script>

<template>
  <div
    class="
      rounded-xl
      p-4
      bg-white
      dark:bg-[#0f1621]
      border
      border-slate-200
      dark:border-[#1f2a3a]
      flex
      flex-wrap
      gap-3
    "
  >
    <!-- МАГАЗИНЫ -->
    <button
      type="button"
      @click="toggle('shop')"
      :class="[
        'filter-btn',
        state.types.shop && 'filter-btn--active'
      ]"
    >
      Магазины
    </button>

    <!-- БУТИКИ -->
    <button
      type="button"
      @click="toggle('boutique')"
      :class="[
        'filter-btn',
        state.types.boutique && 'filter-btn--active'
      ]"
    >
      Бутики
    </button>

    <!-- ПУНКТЫ ВЫДАЧИ -->
    <button
      type="button"
      @click="toggle('pickup')"
      :class="[
        'filter-btn',
        state.types.pickup && 'filter-btn--active'
      ]"
    >
      Пункты выдачи
    </button>
  </div>
</template>

<style scoped>
/* ======================
   BASE BUTTON
====================== */
.filter-btn {
  padding: 8px 14px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 500;

  border: 1px solid #dbe2ea;
  background: transparent;
  color: #334155;

  transition:
    background 0.2s ease,
    border-color 0.2s ease,
    box-shadow 0.2s ease,
    color 0.2s ease;
}

/* ======================
   ACTIVE
====================== */
.filter-btn--active {
  background: linear-gradient(180deg, #3b82f6, #1e40af);
  border-color: transparent;
  color: #ffffff;
  box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35);
}

/* ======================
   HOVER
====================== */
.filter-btn:hover {
  border-color: #93c5fd;
}

/* ======================
   DARK MODE
====================== */
:root.dark .filter-btn {
  border-color: #1f2a3a;
  color: #cbd5e1;
}

:root.dark .filter-btn:hover {
  border-color: #3b82f6;
}
</style>
