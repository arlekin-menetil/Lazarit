<script setup>
import { ShieldCheck } from "lucide-vue-next"
</script>

<template>
  <section class="section">
    <div class="card">
      <div class="head">
        <ShieldCheck class="icon" />
        <h2>Гарантии</h2>
      </div>

      <p>
        Мы осуществляем деятельность в соответствии с законодательством
        Республики Узбекистан о защите прав потребителей.
        Если техника вышла из строя в период гарантийного обслуживания,
        вы можете бесплатно устранить неисправности, заменить товар
        или оформить возврат средств.
      </p>

      <p>
        Для этого необходимо обратиться в службу поддержки по телефону
        <strong>+998 77 709 19 33</strong>
        или в авторизованный сервисный центр производителя.
      </p>
    </div>
  </section>
</template>

<style scoped>
.section {
  margin-top: 56px;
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

.head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.icon {
  width: 26px;
  height: 26px;
  color: #2563eb;
}

p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
  margin-bottom: 10px;
}

:root.dark p {
  color: #94a3b8;
}
</style>