<script setup>
import { ref, computed } from "vue"
import { Star, User } from "lucide-vue-next"
import { addReview } from "@/data/productReviews"

/* ================= PROPS ================= */
const props = defineProps({
  description: {
    type: Object, // 👈 ВАЖНО
    default: () => ({}),
  },
  specs: {
    type: Object, // 👈 ВАЖНО
    default: () => ({}),
  },
  reviews: {
    type: Array,
    default: () => [],
  },
  slug: {
    type: String,
    required: true,
  },
})

const emit = defineEmits(["review-added"])

/* ================= LANGUAGE (пока RU) ================= */
const lang = "ru"

/* ================= COMPUTED ================= */
const localizedDescription = computed(() =>
  props.description?.[lang] || ""
)

const specsList = computed(() =>
  props.specs?.[lang]
    ? Object.entries(props.specs[lang]).map(([label, value]) => ({
        label,
        value,
      }))
    : []
)

/* ================= TABS ================= */
const tabs = [
  { key: "description", label: "Описание" },
  { key: "specs", label: "Характеристики" },
  { key: "reviews", label: "Отзывы" },
]

const activeTab = ref("description")

/* ================= REVIEW FORM ================= */
const newName = ref("")
const newText = ref("")
const newRating = ref(0)
const hoverRating = ref(0)

const submitReview = () => {
  if (!newName.value || !newText.value || !newRating.value) return

  addReview(props.slug, {
    name: newName.value,
    rating: newRating.value,
    text: newText.value,
  })

  emit("review-added")

  newName.value = ""
  newText.value = ""
  newRating.value = 0
}
</script>

<template>
  <div class="tabs">

    <!-- TAB HEADERS -->
    <div class="tab-header">
      <button
        v-for="tab in tabs"
        :key="tab.key"
        class="tab-btn"
        :class="{ active: activeTab === tab.key }"
        @click="activeTab = tab.key"
      >
        {{ tab.label }}
      </button>
    </div>

    <!-- TAB CONTENT -->
    <div class="tab-content">

      <!-- DESCRIPTION -->
      <div v-if="activeTab === 'description'" class="description">
        {{ localizedDescription }}
      </div>

      <!-- SPECS -->
      <div v-if="activeTab === 'specs'" class="specs-grid">
        <div
          v-for="(item, i) in specsList"
          :key="i"
          class="spec-item"
        >
          <span class="spec-label">{{ item.label }}</span>
          <span class="spec-value">{{ item.value }}</span>
        </div>
      </div>

      <!-- REVIEWS -->
      <div v-if="activeTab === 'reviews'" class="reviews">

        <div class="reviews-layout">

          <!-- FORM -->
          <div class="review-form">
            <input v-model="newName" class="input" placeholder="Ваше имя" />

            <div class="rating-picker">
              <Star
                v-for="i in 5"
                :key="i"
                class="star"
                :class="{ active: i <= (hoverRating || newRating) }"
                @mouseenter="hoverRating = i"
                @mouseleave="hoverRating = 0"
                @click="newRating = i"
              />
            </div>

            <textarea
              v-model="newText"
              class="textarea"
              placeholder="Ваш отзыв"
            />

            <button class="submit-btn" @click="submitReview">
              Отправить отзыв
            </button>
          </div>

          <!-- LIST -->
          <div class="reviews-list">
            <div
              v-for="review in reviews"
              :key="review.id"
              class="review"
            >
              <div class="review-header">
                <div class="user">
                  <div class="avatar"><User /></div>
                  <strong>{{ review.name }}</strong>
                </div>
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

              <p class="review-text">{{ review.text }}</p>
            </div>
          </div>

        </div>
      </div>

    </div>
  </div>
</template>


<style scoped>
/* ❌ УБИРАЕМ ЧЁРНЫЕ КВАДРАТЫ */
.tab-btn:focus,
.tab-btn:focus-visible,
.tab-btn:active {
  outline: none;
  box-shadow: none;
}

/* ===== WRAPPER ===== */
.tabs {
  margin-top: 80px;
  width: 100%;       
}

/* ===== HEADER ===== */
.tab-header {
  display: flex;
  gap: 36px;
  border-bottom: 1px solid #e5e7eb;
}

.tab-btn {
  padding: 14px 0;
  font-size: 15px;
  font-weight: 500;
  background: none;
  border: none;
  cursor: pointer;
  color: #64748b;
  position: relative;
}

.tab-btn.active {
  color: #111827;
  font-weight: 600;
}

.tab-btn.active::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -1px;
  width: 100%;
  height: 2px;
  background: #111827;
}

/* dark */
:root.dark .tab-header {
  border-color: #1f2a3a;
}
:root.dark .tab-btn {
  color: #94a3b8;
}
:root.dark .tab-btn.active {
  color: #ffffff;
}
:root.dark .tab-btn.active::after {
  background: #ffffff;
}

/* ===== CONTENT ===== */
.tab-content {
  margin-top: 32px;
  width: 100%;              
  max-width: none;          
  padding-right: 20px;      
  font-size: 16px;
  line-height: 1.75;
  color: #334155;
}

:root.dark .tab-content {
  color: #cbd5e1;
}

/* ===== DESCRIPTION ===== */
.description {
  width: 100%;
  max-width: none;          /* 🔥 */
  font-size: 17.5px;
  line-height: 1.85;
}

/* ===== SPECS ===== */
.specs-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 32px 56px;
  width: 100%;
}

.spec-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding-right: 20px;
}

.spec-label {
  font-size: 13px;
  color: #64748b;
}

.spec-value {
  font-size: 15.5px;
  font-weight: 500;
  color: #111827;
}

:root.dark .spec-label {
  color: #94a3b8;
}
:root.dark .spec-value {
  color: #ffffff;
}

/* ===== REVIEWS ===== */
.reviews {
  display: flex;
  flex-direction: column;
  gap: 28px;
  width: 100%;
}

/* GRID: FORM + LIST */
.reviews-layout {
  display: grid;
  grid-template-columns: 380px 1fr;
  gap: 40px;
  align-items: flex-start;
  width: 100%;
}

.reviews-list {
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
}

.user {
  display: flex;
  align-items: center;
  gap: 10px;
}

.avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: #e5e7eb;
  display: flex;
  align-items: center;
  justify-content: center;
}

.avatar svg {
  width: 18px;
  height: 18px;
  color: #64748b;
}

/* ===== STARS ===== */
.stars,
.rating-picker {
  margin: 10px 0;
  display: flex;
  gap: 6px;
}

.star {
  width: 18px;
  height: 18px;
  color: #d1d5db;
  cursor: pointer;
}

.star.active {
  color: #fbbf24;
}

/* ===== FORM ===== */
.review-form {
  padding: 24px;
  border-radius: 16px;
  background: #f8fafc;
}

:root.dark .review-form {
  background: #0f172a;
}

.input,
.textarea {
  width: 100%;
  margin-top: 14px;
  padding: 12px 14px;
  border-radius: 12px;
  border: 1px solid #e5e7eb;
}

.textarea {
  min-height: 90px;
}

.submit-btn {
  margin-top: 18px;
  padding: 12px 20px;
  border-radius: 14px;
  background: #2563eb;
  color: white;
  font-weight: 600;
  border: none;
  cursor: pointer;
}

/* ===== MOBILE ===== */
@media (max-width: 900px) {
  .reviews-layout {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .specs-grid {
    grid-template-columns: 1fr;
  }
}

</style>