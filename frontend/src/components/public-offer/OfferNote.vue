<script setup>
import { CheckCircle } from "lucide-vue-next"
</script>

<template>
  <div class="offer-note">
    <div class="offer-icon">
      <CheckCircle />
    </div>

    <p>
      Оформляя заказ на сайте, Покупатель подтверждает своё согласие
      с условиями настоящего Публичного договора оферты и принимает
      все установленные правила покупки, оплаты и доставки.
    </p>
  </div>
</template>

<style scoped>
/* ======================
   OFFER NOTE
====================== */
.offer-note {
  display: flex;
  align-items: flex-start;
  gap: 14px;

  margin-top: 32px;
  padding: 18px 20px;
  border-radius: 18px;

  background: linear-gradient(
    180deg,
    rgba(15,23,42,.06),
    rgba(15,23,42,.02)
  );

  border: 1px solid rgba(148,163,184,.35);
  box-shadow: 0 6px 20px rgba(15,23,42,.08);
}

/* ICON */
.offer-icon {
  width: 32px;
  height: 32px;
  border-radius: 10px;

  background: rgba(37,99,235,.15);
  color: #2563eb;

  display: flex;
  align-items: center;
  justify-content: center;

  flex-shrink: 0;
}

.offer-icon svg {
  width: 18px;
  height: 18px;
}

/* TEXT */
.offer-note p {
  font-size: 14px;
  line-height: 1.65;
  color: #334155;
}

/* DARK MODE */
:root.dark .offer-note {
  background: rgba(2,6,23,.6);
  border-color: #1f2937;
  box-shadow: 0 8px 26px rgba(0,0,0,.45);
}

:root.dark .offer-note p {
  color: #cbd5e1;
}

:root.dark .offer-icon {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}
</style>
