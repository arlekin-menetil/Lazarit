<script setup>
import { Info } from "lucide-vue-next"
</script>

<template>
  <div class="info-box">
    <div class="info-icon">
      <Info />
    </div>

    <div class="info-text">
      <p>
        Настоящий документ является публичной офертой в соответствии
        со статьёй 369 Гражданского кодекса Республики Узбекистан.
      </p>

      <p>
        Информация о товарах, ценах, условиях оплаты и доставки,
        размещённая на сайте, является официальным предложением
        продавца заключить договор купли-продажи.
      </p>

      <p>
        Оформляя заказ на сайте, пользователь подтверждает своё
        полное и безоговорочное согласие с условиями публичной
        оферты, включая правила оплаты, доставки, возврата товаров,
        а также иные условия использования сайта.
      </p>
    </div>
  </div>
</template>

<style scoped>
/* ======================
   INFO BOX
====================== */
.info-box {
  display: flex;
  align-items: flex-start;
  gap: 16px;

  padding: 20px 22px;
  border-radius: 18px;

  background: linear-gradient(
    180deg,
    rgba(37,99,235,.14),
    rgba(2,132,199,.10)
  );

  border: 1px solid rgba(59,130,246,.35);
  box-shadow: 0 8px 24px rgba(37,99,235,.25);

  margin-bottom: 32px;
}

/* ICON */
.info-icon {
  width: 36px;
  height: 36px;
  border-radius: 12px;

  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: #ffffff;

  display: flex;
  align-items: center;
  justify-content: center;

  flex-shrink: 0;
  box-shadow: 0 6px 18px rgba(37,99,235,.45);
}

.info-icon svg {
  width: 18px;
  height: 18px;
}

/* TEXT */
.info-text p {
  font-size: 14px;
  line-height: 1.65;
  color: #0f172a;
  margin-bottom: 10px;
}

.info-text p:last-child {
  margin-bottom: 0;
}

/* DARK MODE */
:root.dark .info-box {
  box-shadow: 0 10px 28px rgba(0,0,0,.45);
}

:root.dark .info-text p {
  color: #e5e7eb;
}
</style>