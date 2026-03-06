<script setup>
import { ref } from "vue"
import { ChevronDown } from "lucide-vue-next"

const props = defineProps({
  modelValue: {
    type: Array,
    default: () => [],
  },
})

const emit = defineEmits(["update:modelValue"])

/* =====================
   TYPES
===================== */
const promoTypes = [
  { label: "Скидки", value: "discount" },
  { label: "Кешбэк", value: "cashback" },
  { label: "Выгодные предложения", value: "hot" },
  { label: "Наборы и комплекты", value: "deal" },
]


const open = ref(true)

const toggleType = (value) => {
  const set = new Set(props.modelValue)

  set.has(value)
    ? set.delete(value)
    : set.add(value)

  emit("update:modelValue", [...set])
}
</script>

<template>
  <aside class="promo-filter">
    <!-- HEADER -->
    <button
      class="promo-header"
      @click="open = !open"
    >
      <span>Тип акции</span>
      <ChevronDown
        class="promo-chevron"
        :class="{ open }"
      />
    </button>

    <!-- BODY -->
    <Transition name="accordion">
      <div v-if="open" class="promo-list">
        <div
          v-for="type in promoTypes"
          :key="type.value"
          class="promo-item"
          :class="{ active: modelValue.includes(type.value) }"
          @click="toggleType(type.value)"
        >
          {{ type.label }}
        </div>
      </div>
    </Transition>
  </aside>
</template>

<style scoped>
/* =====================================================
   ОСНОВНОЙ БЛОК
===================================================== */
.promo-filter {
  background: rgba(255, 255, 255, 0.9);
  border: 1px solid #e5e7eb;
  border-radius: 16px;
  padding: 16px;
  height: fit-content;

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.promo-filter:hover {
  transform: translateY(-1px);
  box-shadow: 0 8px 28px rgba(0, 0, 0, 0.08);
  border-color: #d1d5db;
}

:root.dark .promo-filter {
  background: rgba(15, 22, 33, 0.95);
  border-color: #1f2a3a;
}

:root.dark .promo-filter:hover {
  box-shadow: 0 0 28px rgba(59, 130, 246, 0.35);
  border-color: #334155;
}

/* =====================================================
   HEADER
===================================================== */
.promo-header {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;

  background: none;
  border: none;
  padding: 0;
  margin-bottom: 10px;

  font-size: 14px;
  font-weight: 600;
  color: #111827;
  cursor: pointer;
}

:root.dark .promo-header {
  color: #e5e7eb;
}

.promo-chevron {
  width: 18px;
  height: 18px;
  color: #64748b;
  transition: transform .25s ease;
}

.promo-chevron.open {
  transform: rotate(180deg);
}

/* =====================================================
   LIST
===================================================== */
.promo-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

/* =====================================================
   ITEMS
===================================================== */
.promo-item {
  padding: 6px 10px;
  border-radius: 10px;
  cursor: pointer;
  font-size: 14px;
  color: #374151;

  transition:
    background .2s ease,
    color .2s ease,
    box-shadow .2s ease;
}

.promo-item:hover {
  background: #e5e7eb;
}

.promo-item.active {
  background: #2563eb;
  color: #ffffff;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35);
}

/* DARK */
:root.dark .promo-item {
  color: #cbd5e1;
}

:root.dark .promo-item:hover {
  background: #1f2937;
}

:root.dark .promo-item.active {
  background: #2563eb;
  color: #ffffff;
}

/* =====================================================
   ACCORDION
===================================================== */
.accordion-enter-active,
.accordion-leave-active {
  transition: all .25s ease;
}

.accordion-enter-from {
  opacity: 0;
  transform: translateY(-6px);
}

.accordion-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}
</style>
