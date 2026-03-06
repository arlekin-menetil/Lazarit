<template>
  <section class="checkout" id="checkout">
    <h3>Оформление заказа</h3>

    <div class="row">
      <input type="tel" placeholder="Мобильный телефон" />
      <input type="text" placeholder="Ваше имя" />
    </div>

    <input
      type="email"
      placeholder="E-mail (необязательно)"
      class="email"
    />

    <div class="actions">
      <button class="primary">
        Оформить заказ
      </button>

      <button class="secondary">
        В рассрочку / кредит
      </button>
    </div>
  </section>
</template>

<style scoped>
/* ======================
   CARD
====================== */
.checkout {
  padding: 24px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.08);
}

.checkout h3 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 18px;
  color: #0f172a;
}

/* ======================
   FORM
====================== */
.row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 14px;
  margin-bottom: 14px;
}

input {
  width: 100%;
  min-width: 0;
  box-sizing: border-box;

  padding: 14px 16px;
  border-radius: 12px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  color: #0f172a;
  font-size: 14px;
}

input::placeholder {
  color: #64748b;
}

input:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
}

.email {
  width: 100%;
}

/* ======================
   ACTIONS — ИСПРАВЛЕНО
====================== */
.actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-top: 20px;
}

.primary,
.secondary {
  min-width: 0;               /* 🔥 важно */
  padding: 10px 12px;
  min-height: 48px;
  border-radius: 12px;

  display: flex;
  align-items: center;
  justify-content: center;

  text-align: center;         /* 🔥 */
  line-height: 1.3;           /* 🔥 */
  word-break: break-word;     /* 🔥 разрешаем перенос */
  white-space: normal;        /* 🔥 КЛЮЧЕВОЕ */

  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
}

/* PRIMARY */
.primary {
  background: #2563eb;
  color: #ffffff;
  border: none;
  transition: background .2s ease, transform .15s ease;
}

.primary:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}

/* SECONDARY */
.secondary {
  background: transparent;
  border: 1px solid #dbe2ea;
  color: #0f172a;
}

/* ======================
   DARK MODE
====================== */
:root.dark .checkout {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
}

:root.dark .checkout h3 {
  color: #e5e7eb;
}

:root.dark input {
  background: #020617;
  border-color: #1e293b;
  color: #ffffff;
}

:root.dark input::placeholder {
  color: #64748b;
}

:root.dark input:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.25);
}

:root.dark .secondary {
  border-color: #334155;
  color: #cbd5e1;
}
</style>