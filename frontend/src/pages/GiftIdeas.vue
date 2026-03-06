<script setup>
import GiftHero from "@/components/gift-ideas/GiftHero.vue"
import GiftCardPromo from "@/components/gift-ideas/GiftCardPromo.vue"
import GiftCategories from "@/components/gift-ideas/GiftCategories.vue"
import GiftProducts from "@/components/gift-ideas/GiftProducts.vue"

import { useGiftIdeas } from "@/composable/useGiftIdeas"

const {
  hero,
  giftCardPromo,
  giftCategories,
  budgetOptions,
  giftProducts,
  appPromo,
} = useGiftIdeas()

const activeBudget = "all"
</script>

<template>
  <GiftHero :hero="hero" />

  <GiftCardPromo :promo="giftCardPromo" />

  <GiftCategories :categories="giftCategories" />

  <GiftProducts :products="giftProducts" />
</template>