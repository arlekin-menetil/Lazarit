<script setup>
const emit = defineEmits(["confirm", "cancel"])
</script>

<template>
  <div class="overlay" @click.self="emit('cancel')">
    <div class="modal">
      <h3 class="title">Очистить избранное</h3>

      <p class="text">
        Вы уверены, что хотите удалить все товары из избранного?
        Это действие нельзя отменить.
      </p>

      <div class="actions">
        <button class="btn cancel" @click="emit('cancel')">
          Отмена
        </button>

        <button class="btn danger" @click="emit('confirm')">
          Удалить всё
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* ======================
   OVERLAY (FADE)
====================== */
.overlay {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.55);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 50;

  animation: overlay-fade 0.25s ease;
}

/* ======================
   MODAL (SCALE + FADE)
====================== */
.modal {
  width: 100%;
  max-width: 420px;
  padding: 24px;
  border-radius: 18px;
  background: #ffffff;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.35);

  animation: modal-in 0.25s ease;
}

/* ======================
   TEXT
====================== */
.title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 8px;
  color: #0f172a;
}

.text {
  font-size: 14px;
  color: #475569;
  margin-bottom: 22px;
  line-height: 1.5;
}

/* ======================
   ACTIONS
====================== */
.actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
}

.btn {
  height: 40px;
  padding: 0 18px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s ease, transform 0.12s ease, box-shadow 0.12s ease;
}

/* CANCEL */
.cancel {
  background: transparent;
  border: 1px solid #dbe2ea;
  color: #0f172a;
}

.cancel:hover {
  background: #f1f5f9;
}

.cancel:active {
  transform: scale(0.96);
}

/* DANGER */
.danger {
  background: #ef4444;
  border: none;
  color: #ffffff;
  box-shadow: 0 8px 18px rgba(239, 68, 68, 0.35);
}

.danger:hover {
  background: #dc2626;
}

.danger:active {
  transform: scale(0.96);
}

/* ======================
   DARK MODE
====================== */
:root.dark .modal {
  background: #0f172a;
}

:root.dark .title {
  color: #e5e7eb;
}

:root.dark .text {
  color: #cbd5e1;
}

:root.dark .cancel {
  border-color: #334155;
  color: #e5e7eb;
}

:root.dark .cancel:hover {
  background: #1e293b;
}

/* ======================
   ANIMATIONS
====================== */
@keyframes modal-in {
  from {
    opacity: 0;
    transform: scale(0.96) translateY(6px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

@keyframes overlay-fade {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}
</style>