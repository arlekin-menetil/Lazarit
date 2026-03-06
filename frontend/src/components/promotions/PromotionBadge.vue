<script setup>
defineProps({
  text: {
    type: String,
    required: true,
  },
  variant: {
    type: String,
    default: "standard", // featured | standard
  }
})
</script>

<template>
  <span
    class="promo-badge"
    :class="variant"
  >
    {{ text }}
  </span>
</template>

<style scoped>
/* =====================================================
   BASE
===================================================== */
.promo-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;

  border-radius: 9999px;
  font-weight: 700;
  letter-spacing: .02em;
  line-height: 1;

  white-space: nowrap;
  user-select: none;

  transition:
    background .2s ease,
    color .2s ease,
    box-shadow .25s ease,
    transform .25s ease;
}

/* =====================================================
   FEATURED — АКЦЕНТНЫЙ
===================================================== */
.promo-badge.featured {
  padding: 6px 14px;
  font-size: 13px;

  background: rgba(37, 99, 235, 0.22);
  color: #60a5fa;

  box-shadow:
    0 0 0 1px rgba(59,130,246,.45),
    0 6px 18px rgba(59,130,246,.25);
}

/* hover — лёгкое усиление */
.promo-badge.featured:hover {
  transform: translateY(-1px);
  box-shadow:
    0 0 0 1px rgba(59,130,246,.6),
    0 10px 26px rgba(59,130,246,.35);
}

/* =====================================================
   STANDARD — СПОКОЙНЫЙ
===================================================== */
.promo-badge.standard {
  padding: 4px 10px;
  font-size: 11px;

  background: rgba(37, 99, 235, 0.12);
  color: #93c5fd;
}

/* hover — почти незаметный */
.promo-badge.standard:hover {
  background: rgba(37, 99, 235, 0.18);
}

/* =====================================================
   LIGHT THEME
===================================================== */
:root:not(.dark) .promo-badge.featured {
  background: rgba(37, 99, 235, 0.15);
  color: #2563eb;

  box-shadow:
    0 0 0 1px rgba(37,99,235,.35),
    0 6px 16px rgba(37,99,235,.25);
}

:root:not(.dark) .promo-badge.standard {
  background: rgba(37, 99, 235, 0.1);
  color: #2563eb;
}
</style>
