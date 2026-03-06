<script setup>
import { AlertCircle } from "lucide-vue-next"
</script>

<template>
  <section class="section">
    <div class="card">
      <div class="head">
        <AlertCircle class="icon" />
        <h2>Гарантия не распространяется на:</h2>
      </div>

      <ul>
        <li>Расходные материалы (картриджи, батареи и т.д.)</li>
        <li>Товары с нарушенными пломбами</li>
        <li>Повреждения из-за неправильной эксплуатации</li>
        <li>Повреждения вследствие стихийных бедствий</li>
      </ul>
    </div>
  </section>
</template>

<style scoped>
.section {
  margin-top: 40px;
  padding: 0 24px;
}

.card {
  max-width: 1280px;
  margin: 0 auto;
  padding: 28px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
}

:root.dark .card {
  background: #0f172a;
  border-color: #1e293b;
}

ul {
  padding-left: 18px;
}

li {
  margin-bottom: 8px;
  font-size: 14px;
  color: #475569;
}

:root.dark li {
  color: #94a3b8;
}

.head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 14px;
}

.icon {
  width: 26px;
  height: 26px;
  color: #2563eb;
}
</style>
