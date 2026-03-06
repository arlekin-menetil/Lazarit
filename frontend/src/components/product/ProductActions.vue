<script setup>
import { ref } from "vue"

defineProps({
  product: Object
})

const inCart = ref(false)
const isFavorite = ref(false)

const addToCart = () => {
  inCart.value = true
}

const toggleFavorite = () => {
  isFavorite.value = !isFavorite.value
}
</script>

<template>
  <div class="actions">

    <button class="btn primary" @click="addToCart">
      {{ inCart ? "В корзине" : "Добавить в корзину" }}
    </button>

    <button
      class="btn outline"
      :class="{ active: isFavorite }"
      @click="toggleFavorite"
    >
      {{ isFavorite ? "В избранном" : "В избранное" }}
    </button>

  </div>
</template>

<style scoped>
.actions {
  display: flex;
  gap: 16px;
  margin: 32px 0;
}

.btn {
  padding: 14px 22px;
  border-radius: 14px;
  font-weight: 600;
  cursor: pointer;
}

.primary {
  background: #2563eb;
  color: white;
  border: none;
}

.outline {
  border: 1px solid #e5e7eb;
  background: transparent;
}

.outline.active {
  border-color: #ef4444;
  color: #ef4444;
}
</style>
