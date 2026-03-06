<script setup>
import { ref, onMounted, watch } from "vue"
import flatpickr from "flatpickr"
import "flatpickr/dist/flatpickr.css"

/* ======================
   EMITS
====================== */
const emit = defineEmits([
  "update:amount",
  "update:phoneFilled",
])

/* ======================
   STATE
====================== */
const amounts = [100_000, 300_000, 500_000, 1_000_000, 2_000_000]
const selected = ref(1_000_000)

const phone = ref("+998 ") 
const message = ref("")
const dateValue = ref(null)
const dateInput = ref(null)

/* ======================
   PHONE FORMAT
====================== */
function formatPhone(value) {
  let digits = value.replace(/\D/g, "")

  // если ничего не ввели — оставляем пусто
  if (!digits.length) return ""

  // всегда принудительно 998
  if (!digits.startsWith("998")) {
    digits = "998" + digits.replace(/^998/, "")
  }

  digits = digits.slice(0, 12)

  let result = "+998"

  if (digits.length > 3) result += " " + digits.slice(3, 5)
  if (digits.length > 5) result += " " + digits.slice(5, 8)
  if (digits.length > 8) result += " " + digits.slice(8, 10)
  if (digits.length > 10) result += " " + digits.slice(10, 12)

  return result
}

/* ======================
   INIT
====================== */
onMounted(() => {
  emit("update:amount", selected.value)

  flatpickr(dateInput.value, {
    enableTime: true,
    time_24hr: true,
    dateFormat: "d.m.Y H:i",
    defaultDate: new Date(),
    minDate: "today",
    onChange: (_, dateStr) => {
      dateValue.value = dateStr
    },
  })
})

/* ======================
   WATCHERS
====================== */
watch(selected, (val) => {
  emit("update:amount", val)
})

watch(phone, (val) => {
  const formatted = formatPhone(val)

  if (formatted !== val) {
    phone.value = formatted
  }

  const digitsCount = formatted.replace(/\D/g, "").length
  emit("update:phoneFilled", digitsCount === 12)
})
</script>

<template>
  <section class="form">
    <h3>Укажите сумму</h3>

    <!-- AMOUNTS -->
    <div class="amounts">
      <button
        v-for="a in amounts"
        :key="a"
        :class="{ active: selected === a }"
        @click="selected = a"
      >
        {{ a.toLocaleString("ru-RU") }} сум
      </button>
    </div>

    <!-- PHONE -->
    <div class="field">
      <label>Номер телефона получателя</label>
      <input
        v-model="phone"
        inputmode="tel"
        placeholder="+998 90 123 45 67"
      />
    </div>

    <!-- MESSAGE -->
    <div class="field">
      <label>Сообщение (необязательно)</label>
      <textarea
        v-model="message"
        placeholder="Текст поздравления или комментарий"
      />
    </div>

    <!-- DATE -->
    <div class="field">
      <label>Дата и время получения</label>
      <input
        ref="dateInput"
        placeholder="Выберите дату и время"
        readonly
      />
    </div>
  </section>
</template>

<style scoped>
/* ======================
   BASE (LIGHT)
====================== */
.form {
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 24px;
  padding: 28px;
}

h3 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 18px;
  color: #0f172a;
}

/* ======================
   AMOUNTS
====================== */
.amounts {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 12px;
  margin-bottom: 22px;
}

.amounts button {
  padding: 14px 12px;
  border-radius: 14px;
  border: 1px solid #dbe2ea;
  background: #f8fafc;
  color: #0f172a;
  font-weight: 500;
  font-size: 13px;
  cursor: pointer;
}

.amounts button.active {
  background: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}

/* ======================
   FIELDS
====================== */
.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 16px;
}

label {
  font-size: 13px;
  color: #475569;
}

input,
textarea {
  padding: 13px 14px;
  border-radius: 14px;
  background: #f8fafc;
  border: 1px solid #dbe2ea;
  font-size: 14px;
}

textarea {
  resize: vertical;
  min-height: 80px;
}

/* ======================
   DARK
====================== */
.dark .form {
  background: #0b1220;
  border-color: #1e293b;
}

.dark h3 {
  color: #f8fafc;
}

.dark .amounts button {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}

.dark input,
.dark textarea {
  background: #020617;
  border-color: #1e293b;
  color: #e5e7eb;
}
/* ======================
   ACTIVE (DARK FIX)
====================== */
.dark .amounts button.active {
  background: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}
</style>