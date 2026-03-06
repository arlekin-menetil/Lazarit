<script setup>
import { computed, ref, watch } from "vue"
import { Gift, AlertTriangle } from "lucide-vue-next"

const emit = defineEmits([
  "choose-card",
  "remove-card",
  "update:amount",
])

const props = defineProps({
  phoneFilled: {
    type: Boolean,
    default: false,
  },
  cardType: {
    type: String,
    default: null,
  },
  amount: {
    type: Number,
    default: null,
  },
})

const hasCard = computed(() => !!props.cardType)

/* ======================
   AMOUNT WITH AUTO SPACES
====================== */
const inputRef = ref(null)
const amountInput = ref("")

watch(
  () => props.amount,
  (val) => {
    amountInput.value =
      typeof val === "number"
        ? val.toLocaleString("ru-RU")
        : ""
  },
  { immediate: true }
)

function onAmountInput(e) {
  const el = e.target
  const raw = el.value
  const cursor = el.selectionStart

  const digits = raw.replace(/\D/g, "")
  const number = digits ? Number(digits) : null

  const formatted = digits
    ? number.toLocaleString("ru-RU")
    : ""

  const diff = formatted.length - raw.length
  amountInput.value = formatted

  requestAnimationFrame(() => {
    el.setSelectionRange(cursor + diff, cursor + diff)
  })

  emit("update:amount", number)
}
</script>

<template>
  <aside class="summary">
    <!-- EMPTY -->
    <div v-if="!hasCard" class="empty">
      <Gift class="empty-icon" />

      <p class="empty-text">
        Карта ещё не выбрана
      </p>

      <button class="choose" @click="emit('choose-card')">
        + Добавить карту
      </button>
    </div>

    <!-- FILLED -->
    <template v-else>
      <p v-if="!phoneFilled" class="warning">
        <AlertTriangle size="16" />
        Заполните номер телефона получателя
      </p>

      <!-- AMOUNT INPUT -->
      <div class="amount-field">
        <label>Сумма подарка</label>

        <div class="amount-input">
          <input
            ref="inputRef"
            type="text"
            inputmode="numeric"
            placeholder="Введите сумму"
            :value="amountInput"
            @input="onAmountInput"
          />
          <span class="currency">сум</span>
        </div>
      </div>

      <!-- INFO -->
      <div class="price">
        <span class="type">{{ cardType }}</span>
        <strong class="sum">
          {{ props.amount ? props.amount.toLocaleString("ru-RU") + " сум" : "—" }}
        </strong>
      </div>

      <!-- ACTIONS -->
      <div class="action-row">
        <button class="change" @click="emit('choose-card')">
          Изменить
        </button>

        <button class="remove" @click="emit('remove-card')">
          Удалить
        </button>
      </div>

      <button
        class="checkout"
        :disabled="!phoneFilled || !props.amount"
      >
        Перейти к оформлению
      </button>
    </template>
  </aside>
</template>

<style scoped>
.summary {
  border-radius: 24px;
  padding: 24px;
  border: 1px solid;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* EMPTY */
.empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;
  padding: 16px 0;
}

.empty-icon {
  width: 32px;
  height: 32px;
  color: #2563eb;
}

.choose {
  padding: 14px 18px;
  border-radius: 14px;
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  color: #fff;
  font-weight: 600;
  border: none;
}

/* WARNING */
.warning {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #fb923c;
  font-size: 14px;
}

/* AMOUNT */
.amount-field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.amount-input {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(0,0,0,.03);
  border-radius: 14px;
  padding: 12px 14px;
}

.amount-input input {
  border: none;
  background: transparent;
  font-size: 16px;
  font-weight: 600;
  width: 100%;
  outline: none;
}

.currency {
  font-size: 14px;
  opacity: 0.7;
}

/* INFO */
.price {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.sum {
  font-size: 18px;
  font-weight: 700;
}

/* ACTIONS */
.action-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.change,
.remove {
  padding: 12px;
  border-radius: 14px;
  background: transparent;
  border: 1px dashed;
  font-weight: 500;
  cursor: pointer;
}

/* 🔹 FIX: CHANGE BUTTON */
.change {
  color: #0f172a;
  border-color: #cbd5e1;
}

.change:hover {
  background: rgba(0,0,0,.04);
}

/* REMOVE */
.remove {
  border-color: #ef4444;
  color: #ef4444;
}

.remove:hover {
  background: rgba(239,68,68,.08);
}

/* CTA */
.checkout {
  width: 100%;
  padding: 16px;
  border-radius: 16px;
  background: linear-gradient(135deg, #ea580c, #f97316);
  color: #fff;
  font-weight: 600;
  border: none;
}

.checkout:disabled {
  opacity: 0.5;
}

/* LIGHT / DARK */
.summary {
  background: #fff;
  border-color: #dbe2ea;
  color: #0f172a;
}

.dark .summary {
  background: radial-gradient(circle at top, #0f172a, #020617);
  border-color: #1e293b;
  color: #e5e7eb;
}

.dark .amount-input {
  background: rgba(255,255,255,.05);
}

.dark .change {
  color: #cbd5e1;
  border-color: #334155;
}
</style>