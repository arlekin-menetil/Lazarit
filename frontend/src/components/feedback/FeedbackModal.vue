<script setup>
import { ref, watch } from "vue"
import { useRouter } from "vue-router"
import { X } from "lucide-vue-next"

/* ===== PROPS / EMITS ===== */
const props = defineProps({
  open: { type: Boolean, default: false }
})

const emit = defineEmits(["update:open"])

/* ===== ROUTER ===== */
const router = useRouter()

/* ===== AUTH ===== */
const isAuth = !!localStorage.getItem("token")

/* ===== LOCAL STATE ===== */
const visible = ref(false)

/* ===== TOAST ===== */
const showToast = ref(false)
const toastText = ref("")
let toastTimer = null

/* ===== SYNC WITH PARENT ===== */
watch(
  () => props.open,
  value => {
    visible.value = value
  },
  { immediate: true }
)

watch(visible, value => {
  emit("update:open", value)
})

/* ===== ACTIONS ===== */
const close = () => {
  visible.value = false
}

const submit = () => {
  toastText.value = "Заявка отправлена"
  showToast.value = true

  clearTimeout(toastTimer)
  toastTimer = setTimeout(() => {
    showToast.value = false
    close()
  }, 2500)
}
</script>

<template>
  <!-- ================= MODAL ================= -->
  <transition name="fade">
    <div
      v-if="visible"
      class="modal-overlay"
      @click.self="close"
    >
      <div class="modal">
        <button class="close" @click="close">
          <X />
        </button>

        <h3 class="modal-title">Обратная связь</h3>

        <form class="form" @submit.prevent="submit">
          <!-- ТЕМА -->
          <div class="field">
            <label class="label">Тема сообщения</label>
            <select class="input">
              <option>Выбор продукта</option>
              <option>Оформление заказа</option>
              <option>Онлайн оплата или кредит</option>
              <option>Доставка</option>
              <option>Обмен или возврат</option>
              <option>Бонусная программа</option>
              <option>Сообщить об ошибке на сайте</option>
            </select>
          </div>

          <!-- ИМЯ -->
          <input class="input" placeholder="Ваше имя *" />

          <!-- ТЕЛЕФОН + EMAIL -->
          <div class="row">
            <input class="input" placeholder="Телефон *" />
            <input class="input" placeholder="E-mail *" />
          </div>

          <!-- ЗАКАЗ -->
          <input class="input" placeholder="Номер заказа" />

          <!-- СООБЩЕНИЕ -->
          <textarea
            class="textarea"
            placeholder="Сообщение *"
          ></textarea>

          <!-- ФАЙЛЫ -->
          <label class="file-upload">
            📎 Загрузите до 3 файлов
            <input type="file" multiple hidden />
          </label>

          <p class="file-hint">
            Размер изображения не менее 800×600, вес до 3 МБ.
            Общий вес файлов — не более 10 МБ
          </p>

          <button type="submit">Отправить</button>
        </form>
      </div>
    </div>
  </transition>

  <!-- ================= TOAST ================= -->
  <transition name="toast">
    <div v-if="showToast" class="toast">
      {{ toastText }}
    </div>
  </transition>
</template>

<style scoped>
/* ================= MODAL ================= */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,.55);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 200;
}

.modal {
  width: 100%;
  max-width: 420px;
  background: #ffffff;
  border-radius: 18px;
  padding: 28px;
  position: relative;
}

:root.dark .modal {
  background: #0f172a;
}

.modal-title {
  font-size: 18px;
  margin-bottom: 16px;
}

/* ================= CLOSE ================= */
.close {
  position: absolute;
  top: 14px;
  right: 14px;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  cursor: pointer;
}

:root.dark .close {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

/* ================= FORM ================= */
.form {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.input,
textarea,
select.input {
  width: 100%;
  padding: 12px 14px;
  border-radius: 12px;
  border: 1px solid #dbe2ea;
  font-size: 14px;
}

:root.dark .input,
:root.dark textarea,
:root.dark select.input {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

.textarea {
  resize: none;
  min-height: 100px;
}

.row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.label {
  font-size: 12px;
  color: #64748b;
}

.file-upload {
  display: inline-flex;
  gap: 8px;
  padding: 10px 14px;
  border-radius: 12px;
  background: #f1f5f9;
  cursor: pointer;
}

:root.dark .file-upload {
  background: #020617;
  border: 1px solid #1e293b;
}

.file-hint {
  font-size: 12px;
  color: #64748b;
}

button[type="submit"] {
  margin-top: 6px;
  padding: 12px;
  border-radius: 12px;
  background: #2563eb;
  color: #fff;
  font-weight: 600;
  border: none;
  cursor: pointer;
}

/* ================= TOAST ================= */
.toast {
  position: fixed;
  top: 96px;
  right: 24px;
  padding: 14px 20px;
  border-radius: 14px;
  background: #0f172a;
  color: #e5e7eb;
  z-index: 300;
}

/* ================= ANIM ================= */
.fade-enter-active,
.fade-leave-active {
  transition: opacity .25s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.toast-enter-active,
.toast-leave-active {
  transition: all .3s ease;
}
.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(20px);
}

/* ================= SELECT (ЖИВОЙ) ================= */
select.input {
  cursor: pointer;
  appearance: none;

  background-image:
    linear-gradient(45deg, transparent 50%, #94a3b8 50%),
    linear-gradient(135deg, #94a3b8 50%, transparent 50%);
  background-position:
    calc(100% - 18px) calc(50% - 3px),
    calc(100% - 13px) calc(50% - 3px);
  background-size: 5px 5px, 5px 5px;
  background-repeat: no-repeat;

  transition:
    border-color .25s ease,
    box-shadow .25s ease,
    background-color .25s ease;
}

/* 🌞 hover */
select.input:hover {
  border-color: #60a5fa;
}

/* 🔵 focus */
select.input:focus {
  outline: none;
  border-color: transparent;
  box-shadow: 0 0 0 2px rgba(59,130,246,.55);
}

/* ================= OPTION ================= */
select.input option {
  padding: 12px;
  background: #0f172a;
  color: #e5e7eb;
}

/* hover option (работает в Chrome / Edge) */
select.input option:hover,
select.input option:checked {
  background: #1d4ed8;
  color: #ffffff;
}

/* ================= DARK MODE ================= */
:root.dark select.input {
  background-color: #020617;
  border-color: #1e293b;
}

:root.dark select.input:hover {
  border-color: #60a5fa;
}

</style>
