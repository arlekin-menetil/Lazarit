<script setup>
import { ref } from "vue"
import { Star } from "lucide-vue-next"

/* MOCK REVIEWS */
const reviews = ref([
  {
    id: 1,
    name: "Алексей",
    rating: 5,
    text: "Отличные наушники, звук шикарный, шумодав 🔥",
    date: "12 апреля 2025"
  },
  {
    id: 2,
    name: "Мария",
    rating: 4,
    text: "Очень довольна, но цена кусается.",
    date: "2 апреля 2025"
  }
])
</script>

<template>
  <div class="reviews">

    <div
      v-for="review in reviews"
      :key="review.id"
      class="review"
    >
      <div class="review-header">
        <strong>{{ review.name }}</strong>
        <span class="date">{{ review.date }}</span>
      </div>

      <div class="stars">
        <Star
          v-for="i in 5"
          :key="i"
          class="star"
          :class="{ active: i <= review.rating }"
        />
      </div>

      <p class="text">
        {{ review.text }}
      </p>
    </div>

  </div>
</template>

<style scoped>
.reviews {
  display: flex;
  flex-direction: column;
  gap: 28px;
}

.review {
  padding-bottom: 24px;
  border-bottom: 1px solid #e5e7eb;
}

:root.dark .review {
  border-color: #1f2937;
}

.review-header {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
  color: #111827;
}

:root.dark .review-header {
  color: #ffffff;
}

.date {
  color: #64748b;
}

.stars {
  margin: 8px 0;
  display: flex;
  gap: 4px;
}

.star {
  width: 18px;
  height: 18px;
  color: #d1d5db;
}

.star.active {
  color: #fbbf24;
}

.text {
  font-size: 15px;
  line-height: 1.6;
  color: #374151;
}

:root.dark .text {
  color: #cbd5e1;
}
</style>
