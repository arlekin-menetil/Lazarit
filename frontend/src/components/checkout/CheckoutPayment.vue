<script setup>
import { ref, watch, computed, nextTick } from "vue"
import { ChevronDown, CreditCard, Smartphone, Banknote } from "lucide-vue-next"
import PaymentCardOption from "./PaymentCardOption.vue"

const isOpen = ref(true)
const payment = ref("card")
const selectedProvider = ref("payme")

const emit = defineEmits(["update:payment"])

watch(payment, (val) => {
  emit("update:payment", val)
})

const toggle = () => {
  isOpen.value = !isOpen.value
}

/* ================= CARD FORM ================= */

const cardNumber = ref("")
const expiry = ref("")
const cvv = ref("")

/* строго 16 цифр + пробел каждые 4 */
const formatCardNumber = (value) => {
  const digits = value.replace(/\D/g, "").slice(0, 16)
  const groups = digits.match(/.{1,4}/g)
  return groups ? groups.join(" ") : ""
}

const onCardInput = async (e) => {
  const input = e.target
  const start = input.selectionStart

  const rawValue = input.value
  const formatted = formatCardNumber(rawValue)

  cardNumber.value = formatted

  await nextTick()

  // корректируем позицию курсора
  let newPos = start
  if (rawValue.length < formatted.length) {
    newPos += 1
  }

  input.setSelectionRange(newPos, newPos)
}

/* формат MM/YY */
const onExpiryInput = (e) => {
  let val = e.target.value.replace(/\D/g, "").slice(0, 4)
  if (val.length >= 3) {
    val = val.slice(0, 2) + "/" + val.slice(2)
  }
  expiry.value = val
}

/* определяем тип карты */
const cardType = computed(() => {
  const digits = cardNumber.value.replace(/\s/g, "")
  if (digits.startsWith("8600")) return "uzcard"
  if (digits.startsWith("9860")) return "humo"
  return "international"
})

const showCVV = computed(() => {
  return cardType.value === "international"
})

/* ================= ONLINE PAYMENT ================= */

const payWith = () => {
  const fakeAmount = 500000
  const fakeOrderId = Date.now()

  const links = {
    payme: `https://checkout.payme.uz/?amount=${fakeAmount}&order_id=${fakeOrderId}`,
    click: `https://my.click.uz/services/pay?amount=${fakeAmount}&order_id=${fakeOrderId}`,
    uzum: `https://uzumbank.uz/pay?amount=${fakeAmount}&order_id=${fakeOrderId}`
  }

  window.location.href = links[selectedProvider.value]
}
</script>

<template>
  <div class="payment-section">

    <!-- HEADER -->
    <div class="section-header">
      <h3>Способ оплаты</h3>
      <ChevronDown
        class="arrow"
        :class="{ open: isOpen }"
        @click.stop="toggle"
      />
    </div>

    <transition name="collapse">
      <div v-show="isOpen" class="options">

        <!-- CARD OPTION -->
        <PaymentCardOption
          v-model="payment"
          value="card"
          title="Банковская карта"
          subtitle="Visa, Mastercard, Uzcard, Humo"
          :icon="CreditCard"
        />

        <!-- CARD FORM -->
        <div v-if="payment === 'card'" class="card-form">
          <input
            :value="cardNumber"
            @input="onCardInput"
            placeholder="0000 0000 0000 0000"
          />

          <div class="row">
            <input
              :value="expiry"
              @input="onExpiryInput"
              placeholder="MM/YY"
            />

            <input
              v-if="showCVV"
              v-model="cvv"
              placeholder="CVV"
              maxlength="4"
            />
          </div>
        </div>

        <!-- ONLINE OPTION -->
        <PaymentCardOption
          v-model="payment"
          value="online"
          title="Онлайн через приложение"
          subtitle="Click, Payme, Uzum Bank"
          :icon="Smartphone"
        />

        <!-- PROVIDER SELECT (как Payme) -->
        <div v-if="payment === 'online'" class="providers">
          <div
            class="provider"
            :class="{ active: selectedProvider === 'payme' }"
            @click="selectedProvider = 'payme'"
          >
            Payme
          </div>

          <div
            class="provider"
            :class="{ active: selectedProvider === 'click' }"
            @click="selectedProvider = 'click'"
          >
            Click
          </div>

          <div
            class="provider"
            :class="{ active: selectedProvider === 'uzum' }"
            @click="selectedProvider = 'uzum'"
          >
            Uzum Bank
          </div>

          <button class="pay-btn" @click="payWith">
            Оплатить
          </button>
        </div>

        <!-- CASH OPTION -->
        <PaymentCardOption
          v-model="payment"
          value="cash"
          title="Наличными"
          subtitle="Оплата при получении"
          :icon="Banknote"
        />

      </div>
    </transition>

  </div>
</template>

<style scoped>
.payment-section {
  border-radius: 24px;
  padding: 28px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  display: flex;
  flex-direction: column;
  gap: 22px;
}

/* HEADER */
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

h3 {
  font-size: 18px;
  font-weight: 600;
  color: #0f172a;
}

.arrow {
  width: 20px;
  height: 20px;
  cursor: pointer;
  transition: transform .25s ease;
}

.arrow.open {
  transform: rotate(180deg);
}

/* OPTIONS */
.options {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

/* CARD FORM */
.card-form {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.card-form input {
  padding: 16px;
  border-radius: 16px;
  border: 1px solid #e2e8f0;
  font-size: 15px;
  background: #ffffff;
}

.card-form input:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37,99,235,0.15);
  outline: none;
}

.row {
  display: flex;
  gap: 14px;
}

/* PROVIDERS */
.providers {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.provider {
  padding: 14px;
  border-radius: 16px;
  border: 1px solid #e2e8f0;
  cursor: pointer;
  text-align: center;
  font-weight: 600;
  background: #ffffff;
  transition: .2s;
}

.provider.active {
  border-color: #2563eb;
  background: #eff6ff;
}

.pay-btn {
  margin-top: 10px;
  height: 52px;
  border-radius: 18px;
  border: none;
  background: #111827;
  color: #ffffff;
  font-weight: 600;
  cursor: pointer;
  transition: .2s;
}

.pay-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(0,0,0,0.2);
}

/* DARK */
:root.dark .payment-section {
  background: #0f172a;
  border-color: #1e293b;
}

:root.dark h3 {
  color: #e2e8f0;
}

:root.dark .card-form input {
  background: #1e293b;
  border-color: #334155;
  color: #e2e8f0;
}

:root.dark .provider {
  background: #1e293b;
  border-color: #334155;
  color: #e2e8f0;
}

:root.dark .provider.active {
  background: #1e293b;
  border-color: #2563eb;
}
</style>