<script setup>
import { Landmark } from "lucide-vue-next"

const banks = [
  "Kapitalbank",
  "Ipoteka Bank",
  "Asaka Bank",
  "Hamkorbank",
  "Orient Finans Bank",
  "Aloqabank",
  "TBC Bank Uzbekistan",
  "NBU Bank",
]
</script>

<template>
  <section class="banks">
    <h2 class="banks-title">Банки-партнёры</h2>

    <div class="banks-grid">
      <div
        v-for="b in banks"
        :key="b"
        class="bank-card"
      >
        <div class="bank-icon">
          <Landmark />
        </div>

        <span class="bank-name">
          {{ b }}
        </span>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   BANKS
====================== */
.banks {
  max-width: 1280px;
  margin: 96px auto 0;
  padding: 0 24px;
}

.banks-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 28px;
  color: #020617;
}

:root.dark .banks-title {
  color: #ffffff;
}

/* GRID — 4 В РЯД */
.banks-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}

/* CARD */
.bank-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;

  padding: 28px 22px;
  border-radius: 24px;
  text-align: center;

  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 2px 6px rgba(15,23,42,.06);

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.bank-card:hover {
  transform: translateY(-4px);
  border-color: #3b82f6;
  box-shadow: 0 18px 40px rgba(15,23,42,.14);
}

/* ICON */
.bank-icon {
  width: 48px;
  height: 48px;
  border-radius: 14px;

  background: rgba(37,99,235,.12);
  color: #2563eb;

  display: flex;
  align-items: center;
  justify-content: center;
}

.bank-icon svg {
  width: 24px;
  height: 24px;
}

/* NAME */
.bank-name {
  font-size: 15px;
  font-weight: 600;
  color: #020617;
  line-height: 1.3;
}

/* DARK MODE */
:root.dark .bank-card {
  border-color: #1f2937;
  box-shadow: 0 2px 6px rgba(0,0,0,.45);
}

:root.dark .bank-card:hover {
  border-color: #3b82f6;
  box-shadow: 0 22px 54px rgba(0,0,0,.65);
}

:root.dark .bank-icon {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}

:root.dark .bank-name {
  color: #e5e7eb;
}

/* RESPONSIVE */
@media (max-width: 1024px) {
  .banks-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .banks-grid {
    grid-template-columns: 1fr;
  }

  .banks-title {
    font-size: 22px;
  }

  .bank-card {
    padding: 24px;
  }

  .bank-name {
    font-size: 14px;
  }
}
</style>