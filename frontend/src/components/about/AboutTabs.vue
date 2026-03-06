<script setup>
const props = defineProps({
  modelValue: {
    type: String,
    required: true,
  },
  tabs: {
    type: Array,
    required: true,
  },
})

const emit = defineEmits(["update:modelValue"])

const selectTab = (key) => {
  emit("update:modelValue", key)
}
</script>

<template>
  <div class="container">
    <div class="about-tabs">
      <button
        v-for="tab in tabs"
        :key="tab.key"
        :class="{ active: modelValue === tab.key }"
        @click="selectTab(tab.key)"
      >
        {{ tab.label }}
      </button>
    </div>
  </div>
</template>

<style scoped>
/* ======================
   TABS
====================== */
.about-tabs {
  display: flex;
  gap: 20px;
  margin-top: 36px;
  border-bottom: 1px solid rgba(255,255,255,.08);
}

.about-tabs button {
  background: none;
  border: none;
  padding: 14px 0;
  font-size: 14px;
  color: #94a3b8;
  cursor: pointer;
  transition: color 0.2s ease;
}

.about-tabs button:hover {
  color: #cbd5e1;
}

.about-tabs button.active {
  color: #60a5fa;
  border-bottom: 2px solid #60a5fa;
}

/* ======================
   MOBILE
====================== */
@media (max-width: 640px) {
  .about-tabs {
    overflow-x: auto;
    gap: 16px;
  }

  .about-tabs button {
    white-space: nowrap;
  }
}
</style>
