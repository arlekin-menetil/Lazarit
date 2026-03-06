<script setup>
</script>

<template>
  <section class="favorites-empty">
    <div class="box">
      <div class="icon">♡</div>

      <h2>В избранном пока пусто</h2>

      <p>
        Добавляйте товары в избранное,
        чтобы быстро вернуться к ним позже
      </p>

      <!-- ✅ Правильный переход в каталог -->
      <router-link
        :to="{ name: 'catalog-items', params: { category: 'all' } }"
        class="btn"
      >
        Перейти в каталог
      </router-link>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   WRAPPER
====================== */
.favorites-empty {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 100px 20px;
}

/* ======================
   BOX
====================== */
.box {
  max-width: 420px;
  width: 100%;
  text-align: center;
  padding: 36px 28px;
  border-radius: 24px;

  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 20px 44px rgba(0, 0, 0, 0.08);
}

/* ======================
   ICON
====================== */
.icon {
  font-size: 48px;
  margin-bottom: 16px;
  color: #94a3b8;
}

/* ======================
   TEXT
====================== */
h2 {
  font-size: 20px;
  font-weight: 600;
  margin-bottom: 10px;
  color: #0f172a;
}

p {
  font-size: 14px;
  line-height: 1.6;
  color: #64748b;
  margin-bottom: 28px;
}

/* ======================
   BUTTON
====================== */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;

  height: 48px;
  padding: 0 28px;
  border-radius: 14px;

  background: #2563eb;
  color: #ffffff;
  font-size: 15px;
  font-weight: 600;
  text-decoration: none;

  transition:
    background .2s ease,
    transform .15s ease,
    box-shadow .2s ease;
}

.btn:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
  box-shadow: 0 10px 26px rgba(37, 99, 235, 0.35);
}

/* ======================
   DARK MODE
====================== */
:root.dark .box {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 24px 50px rgba(0, 0, 0, 0.5);
}

:root.dark .icon {
  color: #64748b;
}

:root.dark h2 {
  color: #e5e7eb;
}

:root.dark p {
  color: #cbd5e1;
}
</style>