<script setup>
import { ref } from "vue"
import { Smartphone, Cpu, Database, Wallet } from "lucide-vue-next"

const open = ref(null)

const brand = ref("")
const model = ref("")
const memory = ref("")

const select = (field, value) => {
  field.value = value
  open.value = null
}
</script>

<template>
  <section class="calc">
    <h2 class="calc-title">
      Узнайте стоимость своего смартфона
    </h2>

    <div class="calc-panel">

      <!-- BRAND -->
      <div class="dropdown">
        <button
          class="field"
          :class="{ active: open === 'brand' }"
          @click="open = open === 'brand' ? null : 'brand'"
        >
          <Smartphone class="field-icon" />
          <span class="value">
            {{ brand || "Бренд" }}
          </span>
        </button>

        <div v-if="open === 'brand'" class="menu">
          <div class="option" @click="select(brand, 'Apple')">Apple</div>
          <div class="option" @click="select(brand, 'Samsung')">Samsung</div>
          <div class="option" @click="select(brand, 'Xiaomi')">Xiaomi</div>
        </div>
      </div>

      <!-- MODEL -->
      <div class="dropdown">
        <button
          class="field"
          :class="{ active: open === 'model' }"
          @click="open = open === 'model' ? null : 'model'"
        >
          <Cpu class="field-icon" />
          <span class="value">
            {{ model || "Модель" }}
          </span>
        </button>

        <div v-if="open === 'model'" class="menu">
          <div class="option" @click="select(model, 'iPhone 13')">iPhone 13</div>
          <div class="option" @click="select(model, 'iPhone 14')">iPhone 14</div>
        </div>
      </div>

      <!-- MEMORY -->
      <div class="dropdown">
        <button
          class="field"
          :class="{ active: open === 'memory' }"
          @click="open = open === 'memory' ? null : 'memory'"
        >
          <Database class="field-icon" />
          <span class="value">
            {{ memory || "Память" }}
          </span>
        </button>

        <div v-if="open === 'memory'" class="menu">
          <div class="option" @click="select(memory, '128 GB')">128 GB</div>
          <div class="option" @click="select(memory, '256 GB')">256 GB</div>
        </div>
      </div>

      <!-- PRICE -->
      <div class="price-card">
        <Wallet class="price-icon" />
        <span>Максимальная стоимость</span>
        <strong>0 сум</strong>
      </div>

    </div>

    <p class="hint">
      * Точная стоимость определяется после диагностики
    </p>
  </section>
</template>

<style scoped>
/* ======================
   CALCULATOR
====================== */
.calc {
  max-width: 900px;
  margin: 72px auto;
  padding: 0 24px;
  text-align: center;
}

.calc-title {
  font-size: 24px;
  margin-bottom: 28px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

/* PANEL */
.calc-panel {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  padding: 22px;
  border-radius: 24px;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);
  align-items: start;
}

/* DROPDOWN */
.dropdown {
  position: relative;
}

/* FIELD */
.field {
  width: 100%;
  height: 44px;
  padding: 0 14px;
  border-radius: 14px;
  border: 1px solid #e2e8f0;
  background: transparent;

  display: flex;
  align-items: center;
  gap: 10px;

  cursor: pointer;
  transition: border-color .2s ease, box-shadow .2s ease;
}

.field:hover {
  border-color: #cbd5e1;
}

.field.active {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59,130,246,.15);
}

.field-icon {
  width: 18px;
  height: 18px;
  color: #3b82f6;
}

.value {
  flex: 1;
  text-align: left;
  font-size: 14px;
  color: #0f172a;
}

/* MENU */
.menu {
  position: absolute;
  top: calc(100% + 8px);
  left: 0;
  right: 0;
  z-index: 50;

  background: #ffffff;
  border-radius: 14px;
  border: 1px solid #e2e8f0;
  box-shadow: 0 20px 40px rgba(15,23,42,.12);
  overflow: hidden;
}

.option {
  padding: 12px 14px;
  font-size: 14px;
  cursor: pointer;
  transition: background .15s ease;
  color: #0f172a;
}

.option:hover {
  background: #f1f5f9;
}

/* PRICE */
.price-card {
  border-radius: 18px;
  padding: 14px;
  background: linear-gradient(
    180deg,
    rgba(37,99,235,.14),
    rgba(2,132,199,.1)
  );
  border: 1px solid rgba(59,130,246,.35);

  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.price-icon {
  width: 20px;
  height: 20px;
  color: #3b82f6;
  margin-bottom: 4px;
}

.price-card span {
  font-size: 12px;
  color: #475569;
}

.price-card strong {
  font-size: 20px;
  font-weight: 700;
  color: #0f172a;
}

/* HINT */
.hint {
  margin-top: 12px;
  font-size: 12px;
  color: #64748b;
}

/* DARK MODE */
:root.dark .calc-title,
:root.dark .value {
  color: #e5e7eb;
}

:root.dark .calc-panel,
:root.dark .field,
:root.dark .menu {
  border-color: #1f2937;
}

:root.dark .menu {
  background: #020617;
}

:root.dark .option {
  color: #e5e7eb;
}

:root.dark .option:hover {
  background: #020617;
}

:root.dark .price-card strong {
  color: #ffffff;
}

:root.dark .price-card span {
  color: #cbd5e1;
}

/* ADAPTIVE */
@media (max-width: 768px) {
  .calc-panel {
    grid-template-columns: 1fr;
  }
}
</style>