<script setup>
import { ref } from "vue"

import GiftHero from "@/components/gift-cards/GiftHero.vue"
import GiftForm from "@/components/gift-cards/GiftForm.vue"
import GiftSummary from "@/components/gift-cards/GiftSummary.vue"
import GiftFaq from "@/components/gift-cards/GiftFaq.vue"
import CardSelectModal from "@/components/gift-cards/CardSelectModal.vue"

/* ======================
   SHARED STATE
====================== */
const amount = ref(null)
const phoneFilled = ref(false)

/* ❗ карты НЕТ по умолчанию */
const cardType = ref(null)

/* ======================
   MODAL
====================== */
const showCardModal = ref(false)

/* ======================
   HANDLERS
====================== */
const onCardSelect = (card) => {
  cardType.value = card.title
  showCardModal.value = false
}

const resetCard = () => {
  cardType.value = null
  amount.value = null
  phoneFilled.value = false
}
</script>

<template>
  <main class="gift-page">
    <h1 class="page-title">Подарочные карты</h1>

    <div class="gift-layout">
      <GiftHero @select-card="showCardModal = true" />

      <div class="gift-main">
        <!-- FORM -->
        <GiftForm
          @update:amount="amount = $event"
          @update:phoneFilled="phoneFilled = $event"
        />

        <!-- SUMMARY -->
        <GiftSummary
          :amount="amount"
          :phoneFilled="phoneFilled"
          :cardType="cardType"
          @update:amount="amount = $event"
          @choose-card="showCardModal = true"
          @remove-card="resetCard"
        />
      </div>
    </div>

    <GiftFaq />

    <!-- CARD SELECT MODAL -->
    <CardSelectModal
      v-if="showCardModal"
      @select="onCardSelect"
      @close="showCardModal = false"
    />
  </main>
</template>

<style scoped>
/* ======================
   PAGE (LIGHT DEFAULT)
====================== */
.gift-page {
  max-width: 1280px;
  margin: 0 auto;
  padding: 24px;
  color: #0f172a;
  background: #ffffff;
}

.page-title {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 24px;
}

/* ======================
   LAYOUT
====================== */
.gift-layout {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.gift-main {
  display: grid;
  grid-template-columns: 1fr 420px;
  gap: 24px;
}

@media (max-width: 1024px) {
  .gift-main {
    grid-template-columns: 1fr;
  }
}

/* ======================
   DARK MODE
====================== */
.dark .gift-page {
  background: #0c1520;
  color: #e5e7eb;
}
</style>