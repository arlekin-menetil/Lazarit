<script setup>
import { useRouter } from "vue-router"
import { ShoppingCart, LogIn } from "lucide-vue-next"
import { useAuthModalStore } from "@/stores/authModal"

const router = useRouter()
const authModal = useAuthModalStore()

/* ================= NAVIGATION ================= */

const goToCatalog = () => {
  router.push({
    name: "catalog-items",
    params: { category: "all" }
  })
}

const openLoginModal = () => {
  authModal.show("login")
}
</script>

<template>
  <section class="cart-empty">

    <!-- ICON -->
    <div class="icon-wrap">
      <ShoppingCart class="icon" />
    </div>

    <h1>Корзина пуста</h1>

    <p>
      Добавьте товары из каталога или авторизуйтесь,
      чтобы посмотреть сохранённые позиции.
    </p>

    <div class="actions">
      <button class="primary" @click="goToCatalog">
        Перейти в каталог
      </button>

      <!-- 🔥 Теперь открывает модалку -->
      <button class="secondary" @click="openLoginModal">
        <LogIn class="btn-icon" />
        Войти
      </button>
    </div>

  </section>
</template>

<style scoped>
/* ======================
   CARD (LIGHT)
====================== */
.cart-empty {
  text-align: center;
  padding: 96px 24px;
  background: #ffffff;
  border-radius: 24px;
  border: 1px solid #dbe2ea;
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.08);
}

/* ======================
   ICON
====================== */
.icon-wrap {
  margin: 0 auto 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.icon {
  width: 38px;
  height: 38px;
  color: #94a3b8;
}

/* ======================
   TEXT
====================== */
h1 {
  font-size: 26px;
  margin-bottom: 12px;
  font-weight: 600;
  color: #0f172a;
}

p {
  font-size: 15px;
  line-height: 1.6;
  color: #475569;
  max-width: 520px;
  margin: 0 auto 36px;
}

/* ======================
   ACTIONS
====================== */
.actions {
  display: flex;
  justify-content: center;
  gap: 14px;
  flex-wrap: wrap;
}

.primary {
  background: #2563eb;
  color: #ffffff;
  padding: 12px 22px;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease, transform 0.15s ease;
}

.primary:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

.secondary {
  display: flex;
  align-items: center;
  gap: 8px;
  border: 1px solid #dbe2ea;
  padding: 12px 22px;
  border-radius: 12px;
  background: transparent;
  color: #0f172a;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.secondary:hover {
  background: #f1f5f9;
}

.btn-icon {
  width: 18px;
  height: 18px;
}

/* ======================
   DARK MODE
====================== */
:root.dark .cart-empty {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 20px 44px rgba(0, 0, 0, 0.5);
}

:root.dark .icon {
  color: #64748b;
}

:root.dark h1 {
  color: #e5e7eb;
}

:root.dark p {
  color: #cbd5e1;
}

:root.dark .secondary {
  border-color: #334155;
  color: #cbd5e1;
}

:root.dark .secondary:hover {
  background: #020617;
}
</style>