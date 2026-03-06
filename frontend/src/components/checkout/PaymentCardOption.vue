<script setup>
import { computed } from "vue"

/* ================= PROPS ================= */

const props = defineProps({
  modelValue: {
    type: String,
    required: true
  },
  value: {
    type: String,
    required: true
  },
  title: {
    type: String,
    required: true
  },
  subtitle: {
    type: String,
    default: ""
  },
  icon: {
    type: [Object, Function], // ← ВАЖНО! lucide это function
    required: true
  }
})

const emit = defineEmits(["update:modelValue"])

/* ================= STATE ================= */

const isActive = computed(() => props.modelValue === props.value)

/* ================= SELECT ================= */

const select = () => {
  emit("update:modelValue", props.value)
}
</script>

<template>
  <div
    class="option"
    :class="{ active: isActive }"
    @click="select"
  >
    <div class="left">
      <component :is="icon" class="icon" />

      <div class="text">
        <div class="title">{{ title }}</div>
        <div class="subtitle">{{ subtitle }}</div>
      </div>
    </div>

    <div class="radio">
      <div v-if="isActive" class="dot"></div>
    </div>
  </div>
</template>

<style scoped>
.option {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  cursor: pointer;
  transition: all .2s ease;
  background: #ffffff;
}

.option:hover {
  border-color: #2563eb;
}

.option.active {
  border-color: #2563eb;
  background: #eff6ff;
}

/* LEFT */
.left {
  display: flex;
  align-items: center;
  gap: 14px;
}

.icon {
  width: 22px;
  height: 22px;
}

/* TEXT */
.title {
  font-weight: 600;
  font-size: 14px;
}

.subtitle {
  font-size: 12px;
  color: #64748b;
}

/* RADIO */
.radio {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  border: 2px solid #cbd5e1;
  display: flex;
  align-items: center;
  justify-content: center;
}

.option.active .radio {
  border-color: #2563eb;
}

.dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #2563eb;
}

/* DARK */
:root.dark .option {
  background: #0f172a;
  border-color: #1e293b;
}

:root.dark .option.active {
  background: #1e293b;
  border-color: #2563eb;
}

:root.dark .subtitle {
  color: #94a3b8;
}

:root.dark .radio {
  border-color: #334155;
}
</style>