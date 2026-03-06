<script setup>
import { ref, watch } from "vue"
import { useRouter } from "vue-router"
import { MessageCircle, Headset, Phone, X } from "lucide-vue-next"

/* ===== PROPS / EMITS ===== */
const props = defineProps({
  open: { type: Boolean, default: false }
})

const emit = defineEmits(["update:open"])

/* ===== ROUTER ===== */
const router = useRouter()

/* ===== AUTH ===== */
const isAuth = !!localStorage.getItem("token")

/* ===== TOAST ===== */
const showToast = ref(false)
const toastText = ref("")
let toastTimer = null

/* ===== FEEDBACK MODAL (ЛОКАЛЬНОЕ СОСТОЯНИЕ) ===== */
const showFeedback = ref(false)

/* 🔁 СИНХРОНИЗАЦИЯ С РОДИТЕЛЕМ (App.vue) */
watch(
  () => props.open,
  value => {
    showFeedback.value = value
  },
  { immediate: true }
)

watch(showFeedback, value => {
  emit("update:open", value)
})

/* ===== ACTIONS ===== */
const openChat = () => {
  if (!isAuth) {
    toastText.value = "Войдите в аккаунт, чтобы открыть чат поддержки"
    showToast.value = true

    clearTimeout(toastTimer)
    toastTimer = setTimeout(() => {
      showToast.value = false
    }, 2500)
  } else {
    router.push("/support/chat")
  }
}
</script>

<template>
  <section class="returns-contacts">
    <h2 class="contacts-title">Остались вопросы?</h2>

    <div class="contacts-grid">
      <!-- FEEDBACK (локальный клик) -->
      <div class="contacts-card clickable" @click="showFeedback = true">
        <div class="card-head">
          <MessageCircle class="card-icon" />
          <h3>Обратная связь</h3>
        </div>
        <p>Оставьте заявку — мы свяжемся с вами</p>
      </div>

      <!-- CHAT -->
      <div class="contacts-card clickable" @click="openChat">
        <div class="card-head">
          <Headset class="card-icon" />
          <h3>Чат с оператором</h3>
        </div>
        <p>Ответим онлайн в рабочее время</p>
      </div>

      <!-- PHONE -->
      <a href="tel:88001005588" class="contacts-card clickable">
        <div class="card-head">
          <Phone class="card-icon" />
          <h3>Служба поддержки</h3>
        </div>
        <p class="phone">+998 71 100-55-88</p>
      </a>
    </div>

    <!-- ================= FEEDBACK MODAL ================= -->
    <transition name="fade">
      <div
        v-if="showFeedback"
        class="modal-overlay"
        @click.self="showFeedback = false"
      >
        <div class="modal">
          <button class="close" @click="showFeedback = false">
            <X />
          </button>

          <h3 class="modal-title">Обратная связь</h3>

          <form class="form">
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

            <button type="button">Отправить</button>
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
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.returns-contacts {
  max-width: 1280px;
  margin: 72px auto 96px;
  padding: 0 24px;
}

.contacts-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 32px;
  color: #0f172a;
}

:root.dark .contacts-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.contacts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 24px;
}

/* ================= CARD ================= */
.contacts-card {
  padding: 24px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  transition: transform .25s ease, box-shadow .25s ease;
  text-decoration: none;
  color: inherit; /* 🔥 важно: убираем цвет ссылки */
}

.clickable {
  cursor: pointer;
}

.contacts-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 26px rgba(0,0,0,.12);
}

:root.dark .contacts-card {
  background: #0f172a;
  border-color: #1e293b;
}

/* ================= HEAD ================= */
.card-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.card-icon {
  width: 26px;
  height: 26px;
  color: #2563eb;
}

:root.dark .card-icon {
  color: #3b82f6;
}

h3 {
  font-size: 16px;
  margin: 0;
}

/* ================= TEXT ================= */
p {
  font-size: 14px;
  color: #475569;
}

:root.dark p {
  color: #94a3b8;
}

/* ================= PHONE (🔥 ГЛАВНЫЙ ФИКС) ================= */
.contacts-card .phone {
  font-weight: 600;
  color: #0f172a; /* чёрный на светлом фоне */
}

:root.dark .contacts-card .phone {
  color: #ffffff; /* белый на тёмном фоне */
}

/* ================= MODAL ================= */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,.55);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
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

/* ================= CLOSE BUTTON ================= */
.close {
  position: absolute;
  top: 14px;
  right: 14px;

  width: 42px;
  height: 42px;
  border-radius: 50%;

  display: flex;
  align-items: center;
  justify-content: center;

  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  color: #0f172a;

  cursor: pointer;
  transition: background .2s ease, transform .2s ease, box-shadow .2s ease;
}

.close svg {
  width: 22px;
  height: 22px;
}

.close:hover {
  background: #e2e8f0;
  transform: rotate(90deg);
}

/* 🌙 DARK */
:root.dark .close {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

:root.dark .close:hover {
  box-shadow: 0 0 0 3px rgba(59,130,246,.4);
}

/* ================= FORM BASE ================= */
*,
*::before,
*::after {
  box-sizing: border-box;
}

.form {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

/* ================= INPUTS ================= */
.input,
textarea,
select.input {
  width: 100%;
  padding: 12px 14px;
  border-radius: 12px;
  border: 1px solid #dbe2ea;
  font-size: 14px;
  background: #ffffff;
}

textarea {
  resize: none;
  min-height: 100px;
}

/* DARK MODE INPUTS */
:root.dark .input,
:root.dark textarea,
:root.dark select.input {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

/* ================= FIELD ================= */
.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.label {
  font-size: 12px;
  color: #64748b;
}

/* ================= ROW ================= */
.row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

/* ================= FILE UPLOAD ================= */
.file-upload {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  border-radius: 12px;
  background: #f1f5f9;
  cursor: pointer;
  font-size: 14px;
  width: fit-content;
}

:root.dark .file-upload {
  background: #020617;
  border: 1px solid #1e293b;
}

/* ================= FILE HINT ================= */
.file-hint {
  font-size: 12px;
  color: #64748b;
  margin-top: -4px;
}

/* ================= SUBMIT BUTTON ================= */
button {
  margin-top: 6px;
  padding: 12px;
  border-radius: 12px;
  background: #2563eb;
  color: #ffffff;
  font-weight: 600;
  border: none;
  cursor: pointer;
}

/* ================= FOCUS FIX ================= */
.input:focus,
textarea:focus,
select.input:focus {
  outline: none;
  border-color: transparent;
  box-shadow: 0 0 0 2px #3b82f6;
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
  font-size: 14px;
  box-shadow: 0 14px 32px rgba(0,0,0,.45);
  z-index: 120;
}

/* ================= ANIMATIONS ================= */
.toast-enter-active,
.toast-leave-active {
  transition: all .3s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(20px);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity .25s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
