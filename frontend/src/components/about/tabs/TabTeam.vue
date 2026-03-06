<script setup>
import { ref, watch, onMounted, onBeforeUnmount } from "vue"
import {
  TrendingUp,
  Users,
  Briefcase,
  HeartHandshake,
  Headset,
  CheckCircle,
  Shield,
} from "lucide-vue-next"

/* ======================
   PROPS
====================== */
defineProps({
  team: {
    type: Object,
    required: true,
  },
})

/* ======================
   ICON MAP
====================== */
const Icons = {
  TrendingUp,
  Users,
  Briefcase,
  HeartHandshake,
  Headset,
  CheckCircle,
  Shield,
}

/* ======================
   CLICKABLE RULES
====================== */
const ALLOWED_TITLES = [
  "Служба поддержки",
  "Отдел продаж",
  "Логистика",
  "IT и продукт",
]

const isClickable = (item) => {
  const title = item.title || item.label
  return ALLOWED_TITLES.includes(title)
}

/* ======================
   MODAL STATE
====================== */
const modalOpen = ref(false)
const modalData = ref(null)

const openModal = (item) => {
  if (!isClickable(item)) return
  modalData.value = item
  modalOpen.value = true
}

const closeModal = () => {
  modalOpen.value = false
  modalData.value = null
}

/* ======================
   ESC + SCROLL LOCK
====================== */
const onKey = (e) => {
  if (e.key === "Escape") closeModal()
}

onMounted(() => {
  window.addEventListener("keydown", onKey)
})

onBeforeUnmount(() => {
  window.removeEventListener("keydown", onKey)
  document.body.style.overflow = ""
})

watch(modalOpen, (open) => {
  document.body.style.overflow = open ? "hidden" : ""
})
</script>

<template>
  <section class="about-section">
    <!-- TITLE -->
    <h2>{{ team.title }}</h2>
    <p class="team-intro">{{ team.intro }}</p>

    <!-- STATS -->
    <div class="team-stats">
      <div
        v-for="stat in team.stats"
        :key="stat.label"
        class="team-stat"
        :class="{ clickable: isClickable(stat) }"
        @click="openModal(stat)"
      >
        <div class="team-stat-head">
          <component
            v-if="Icons[stat.icon]"
            :is="Icons[stat.icon]"
            class="team-stat-icon"
          />
          <strong>{{ stat.value }}</strong>
        </div>
        <span class="team-stat-label">{{ stat.label }}</span>
      </div>
    </div>

    <!-- VALUES -->
    <div class="team-values">
      <div
        v-for="value in team.values"
        :key="value.title"
        class="team-value"
        :class="{ clickable: isClickable(value) }"
        @click="openModal(value)"
      >
        <div class="team-value-head">
          <component
            v-if="Icons[value.icon]"
            :is="Icons[value.icon]"
            class="team-value-icon"
          />
          <h3>{{ value.title }}</h3>
        </div>
        <p>{{ value.text }}</p>
      </div>
    </div>

    <!-- GALLERY -->
    <h3 class="team-gallery-title">Наша команда</h3>

    <div class="team-gallery">
      <div
        v-for="member in team.gallery"
        :key="member.title"
        class="team-card"
        :class="{ clickable: isClickable(member) }"
        @click="openModal(member)"
      >
        <img :src="member.image" :alt="member.title" />
        <span>{{ member.title }}</span>
      </div>
    </div>

    <!-- MODAL -->
    <transition name="modal">
      <div
        v-if="modalOpen && modalData"
        class="fixed inset-0 z-50 flex items-center justify-center"
      >
        <!-- overlay -->
        <div
          class="absolute inset-0 bg-black/60 backdrop-blur-sm"
          @click="closeModal"
        />

        <!-- modal -->
        <div class="modal-card" @click.stop>
          <button
            class="modal-close"
            @click="closeModal"
            aria-label="Close"
          >
            ✕
          </button>

          <img
            v-if="modalData.image"
            :src="modalData.image"
            class="modal-banner"
            alt=""
          />

          <div class="modal-head">
            <component
              v-if="modalData.icon && Icons[modalData.icon]"
              :is="Icons[modalData.icon]"
              class="modal-icon"
            />
            <h3 class="modal-title">
              {{ modalData.title || modalData.label }}
            </h3>
          </div>

          <p v-if="modalData.text" class="modal-text">
            {{ modalData.text }}
          </p>

          <p v-if="modalData.description" class="modal-text">
            {{ modalData.description }}
          </p>
        </div>
      </div>
    </transition>
  </section>
</template>

<style scoped>
/* ======================
   BASE
====================== */
.about-section h2 {
  margin: 30px 0 14px;
  letter-spacing: -0.01em;
  color: #0f172a;
}

.team-intro {
  max-width: 760px;
  margin-bottom: 36px;
  line-height: 1.65;
  color: #334155;
}

/* ======================
   CLICKABLE
====================== */
.clickable {
  cursor: pointer;
}

.team-stat:not(.clickable),
.team-value:not(.clickable),
.team-card:not(.clickable) {
  cursor: default;
}

/* ======================
   STATS
====================== */
.team-stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 22px;
  margin: 32px 0 48px;
}

.team-stat {
  padding: 24px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 8px 22px rgba(0,0,0,.06);
  transition: transform .25s ease, box-shadow .25s ease;
}

/* базовый hover */
.team-stat:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 26px rgba(0,0,0,.08);
}

/* усиленный hover */
.team-stat.clickable:hover {
  transform: translateY(-4px);
  box-shadow: 0 14px 34px rgba(0,0,0,.16);
}

.team-stat-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 6px;
}

.team-stat-icon {
  width: 22px;
  height: 22px;
  color: #2563eb;
}

.team-stat strong {
  font-size: 22px;
  color: #0f172a;
}

.team-stat-label {
  font-size: 13px;
  color: #64748b;
}

/* ======================
   VALUES
====================== */
.team-values {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
  margin-bottom: 56px;
}

.team-value {
  padding: 26px 24px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 8px 22px rgba(0,0,0,.06);
  transition: transform .25s ease, box-shadow .25s ease;
}

.team-value:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 26px rgba(0,0,0,.08);
}

.team-value.clickable:hover {
  transform: translateY(-4px);
  box-shadow: 0 14px 34px rgba(0,0,0,.16);
}

.team-value-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.team-value-icon {
  width: 22px;
  height: 22px;
  color: #2563eb;
}

.team-value h3 {
  font-size: 16px;
  margin: 0;
  color: #0f172a;
}

.team-value p {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

/* ======================
   GALLERY
====================== */
.team-gallery-title {
  margin: 48px 0 24px;
  font-size: 18px;
}

.team-gallery {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 22px;
}

.team-card {
  position: relative;
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid rgba(0,0,0,.06);
  transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
}

.team-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 26px rgba(0,0,0,.18);
}

.team-card.clickable:hover {
  transform: translateY(-4px);
  border-color: rgba(96,165,250,.55);
  box-shadow: 0 14px 36px rgba(0,0,0,.35);
}

.team-card img {
  width: 100%;
  height: 180px;
  object-fit: cover;
}

.team-card::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(7,17,26,.85), transparent);
}

.team-card span {
  position: absolute;
  inset: 0;

  display: flex;
  align-items: center;
  justify-content: center;

  padding: 16px;

  font-size: 18px;
  font-weight: 600;
  text-align: center;
  color: #ffffff;

  z-index: 2;
  pointer-events: none;
}

/* ======================
   MODAL
====================== */
.modal-card {
  position: relative;
  width: 100%;
  max-width: 680px;
  padding: 26px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 20px 50px rgba(0,0,0,.25);
}

.modal-banner {
  width: 100%;
  height: 200px;
  object-fit: cover;
  border-radius: 14px;
  margin-bottom: 16px;
}

.modal-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.modal-icon {
  width: 28px;
  height: 28px;
  color: #2563eb;
}

.modal-title {
  font-size: 18px;
  font-weight: 600;
  color: #0f172a;
}

.modal-text {
  font-size: 14px;
  line-height: 1.6;
  color: #475569;
}

/* CLOSE */
.modal-close {
  position: absolute;
  top: 14px;
  right: 14px;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  color: #475569;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  cursor: pointer;
  transition: transform .25s ease, background .2s ease, color .2s ease;
}

.modal-close:hover {
  background: #e5e7eb;
  color: #0f172a;
  transform: rotate(90deg);
}

/* ======================
   ANIMATION
====================== */
.modal-enter-active {
  animation: modal-in .25s ease-out;
}

.modal-leave-active {
  animation: modal-out .2s ease-in forwards;
}

@keyframes modal-in {
  from { opacity: 0; transform: scale(.96); }
  to { opacity: 1; transform: scale(1); }
}

@keyframes modal-out {
  from { opacity: 1; transform: scale(1); }
  to { opacity: 0; transform: scale(.96); }
}

/* ======================
   DARK MODE
====================== */
:root.dark .about-section h2 {
  color: #e5e7eb;
}

:root.dark .team-intro {
  color: #cbd5e1;
}

:root.dark .team-stat,
:root.dark .team-value,
:root.dark .modal-card {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,.45);
}

:root.dark .team-stat strong,
:root.dark .team-value h3,
:root.dark .modal-title {
  color: #e5e7eb;
}

:root.dark .team-stat-label,
:root.dark .team-value p,
:root.dark .modal-text {
  color: #cbd5e1;
}

:root.dark .team-stat-icon,
:root.dark .team-value-icon,
:root.dark .modal-icon {
  color: #60a5fa;
}

:root.dark .modal-close {
  background: #020617;
  border-color: #1e293b;
  color: #cbd5e1;
}

:root.dark .modal-close:hover {
  color: #60a5fa;
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 1024px) {
  .team-stats,
  .team-values,
  .team-gallery {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .team-stats,
  .team-values,
  .team-gallery {
    grid-template-columns: 1fr;
  }
}
</style>