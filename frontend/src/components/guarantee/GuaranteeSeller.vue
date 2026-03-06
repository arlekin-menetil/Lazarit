<script setup>
import { Shield, Wrench, RefreshCcw } from "lucide-vue-next"
</script>

<template>
  <section class="section">
    <div class="card">
      <!-- HEADER -->
      <div class="head">
        <h2>Параллельный импорт и гарантия продавца</h2>
      </div>

      <!-- BLOCKS -->
      <div class="blocks">
        <!-- BLOCK 1 -->
        <div class="block">
          <div class="block-icon-wrap">
            <Shield class="block-icon" />
          </div>
          <div class="block-content">
            <h3>Действует ли гарантия на товар?</h3>
            <p>
              Да. На товары с пометкой «Гарантия продавца» распространяются
              гарантийные обязательства со стороны магазина.
              Мы несем ответственность за качество и работоспособность техники.
            </p>
          </div>
        </div>

        <!-- BLOCK 2 -->
        <div class="block">
          <div class="block-icon-wrap">
            <Wrench class="block-icon" />
          </div>
          <div class="block-content">
            <h3>Что делать, если техника не работает?</h3>
            <p>
              Вы можете обратиться в любой розничный магазин Lazarit
              или связаться со службой поддержки.
              Мы зафиксируем обращение и организуем диагностику,
              ремонт или замену товара.
            </p>
          </div>
        </div>

        <!-- BLOCK 3 -->
        <div class="block">
          <div class="block-icon-wrap">
            <RefreshCcw class="block-icon" />
          </div>
          <div class="block-content">
            <h3>Можно ли вернуть или обменять товар?</h3>
            <p>
              Да. Все права покупателя соблюдаются в соответствии
              с законодательством Республики Узбекистан
              и действующими правилами магазина.
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.section {
  margin-top: 48px;
  padding: 0 24px;
}

.card {
  max-width: 1280px;
  margin: 0 auto;
}

/* ================= HEADER ================= */
.head {
  margin-bottom: 32px;
}

.head h2 {
  font-size: 22px;
  font-weight: 700;
  color: #0f172a;
}

:root.dark .head h2 {
  color: #e5e7eb;
}

/* ================= BLOCKS ================= */
.blocks {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.block {
  display: flex;
  gap: 14px;
  padding: 22px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  transition: transform .2s ease, box-shadow .2s ease;
}

.block:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 18px rgba(15,23,42,.08);
}

/* DARK — тот же тон, что фон */
:root.dark .block {
  background: #0f172a;
  border-color: #1e293b;
}

/* ================= ICON ================= */
.block-icon-wrap {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.block-icon {
  width: 20px;
  height: 20px;
  color: #2563eb; /* 🔵 ВСЕ ИКОНКИ СИНИЕ */
}

/* DARK */

:root.dark .block-icon {
  color: #2563eb; /* 🔵 синий в dark */
}

/* ================= TEXT ================= */
.block-content h3 {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #0f172a;
}

:root.dark .block-content h3 {
  color: #e5e7eb;
}

.block-content p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

:root.dark .block-content p {
  color: #94a3b8;
}

/* ================= MOBILE ================= */
@media (max-width: 1024px) {
  .blocks {
    grid-template-columns: 1fr;
  }
}
</style>