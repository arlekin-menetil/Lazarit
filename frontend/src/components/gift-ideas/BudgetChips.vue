<script setup>
defineProps({
  options: {
    type: Array,
    required: true,
    /*
      [
        { label: String, value: String }
      ]
    */
  },
  active: {
    type: String,
    default: "all",
  },
})

defineEmits(["change"])
</script>

<template>
  <section class="budget">
    <h2>Подбор по бюджету</h2>

    <div class="budget-chips">
      <button
        v-for="item in options"
        :key="item.value"
        class="chip"
        :class="{ active: item.value === active }"
        @click="$emit('change', item.value)"
      >
        {{ item.label }}
      </button>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   WRAPPER
====================== */
.budget {
  margin-top: 64px;
}

.budget h2 {
  margin-bottom: 22px;
}

/* ======================
   CHIPS
====================== */
.budget-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
}

/* ======================
   CHIP
====================== */
.chip {
  padding: 10px 18px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 500;

  background: #ffffff;
  border: 1px solid #dbe2ea;
  color: #0f172a;

  cursor: pointer;
  transition: background .25s ease, color .25s ease, box-shadow .25s ease;
}

.chip:hover {
  box-shadow: 0 6px 18px rgba(0,0,0,.12);
}

/* ACTIVE */
.chip.active {
  background: #2563eb;
  color: #ffffff;
  border-color: #2563eb;
  box-shadow: 0 10px 24px rgba(37,99,235,.35);
}

/* ======================
   DARK MODE
====================== */
:root.dark .chip {
  background: #0f172a;
  border-color: #1e293b;
  color: #e5e7eb;
}

:root.dark .chip:hover {
  box-shadow: 0 8px 22px rgba(0,0,0,.45);
}

:root.dark .chip.active {
  background: #3b82f6;
  border-color: #3b82f6;
  box-shadow: 0 12px 28px rgba(59,130,246,.45);
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 640px) {
  .chip {
    padding: 9px 16px;
    font-size: 13px;
  }
}
</style>