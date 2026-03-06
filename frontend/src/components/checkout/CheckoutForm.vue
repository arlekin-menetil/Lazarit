<script setup>
import { reactive, ref } from "vue"
import { ChevronDown } from "lucide-vue-next"

const isOpen = ref(true)

const form = reactive({
  name: "",
  phone: "",
  city: "",
  address: "",
  comment: ""
})

const toggle = () => {
  isOpen.value = !isOpen.value
}
</script>

<template>
  <div class="form-section">

    <!-- HEADER -->
    <div class="section-header" @click="toggle">
      <h3>Данные получателя</h3>

      <ChevronDown
        class="arrow"
        :class="{ open: isOpen }"
      />
    </div>

    <!-- BODY -->
    <transition name="collapse">
      <div v-show="isOpen" class="form-grid">
        <input v-model="form.name" placeholder="ФИО" />
        <input v-model="form.phone" placeholder="Телефон" />
        <input v-model="form.city" placeholder="Город" />
        <input v-model="form.address" placeholder="Адрес доставки" />
        <textarea v-model="form.comment" placeholder="Комментарий (необязательно)" />
      </div>
    </transition>

  </div>
</template>

<style scoped>
.form-section {
  margin-bottom: 40px;
  border-radius: 18px;
  border: 1px solid #e5e7eb;
  padding: 20px;
  background: #ffffff;
}

/* HEADER */
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: pointer;
}

h3 {
  font-size: 18px;
  font-weight: 600;
}

/* ARROW */
.arrow {
  width: 20px;
  height: 20px;
  transition: transform .25s ease;
}

.arrow.open {
  transform: rotate(180deg);
}

/* FORM */
.form-grid {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin-top: 18px;
}

input, textarea {
  padding: 14px 16px;
  border-radius: 12px;
  border: 1px solid #e5e7eb;
  font-size: 14px;
  transition: .2s;
}

input:focus, textarea:focus {
  border-color: #2563eb;
  outline: none;
}

textarea {
  resize: none;
  min-height: 90px;
}

/* COLLAPSE ANIMATION */
.collapse-enter-active,
.collapse-leave-active {
  transition: all .25s ease;
}

.collapse-enter-from,
.collapse-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}

/* DARK MODE */
:root.dark .form-section {
  background: #0f172a;
  border-color: #1e293b;
}

:root.dark input,
:root.dark textarea {
  background: #1e293b;
  border-color: #334155;
  color: #e5e7eb;
}
</style>