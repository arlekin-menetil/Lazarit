<script setup>
import { ref, onMounted, onBeforeUnmount } from "vue"
import { ChevronLeft, ChevronRight } from "lucide-vue-next"

const slides = ref([
  {
    id: 1,
    image: "/img/banner/banner1.png",
    title: "Lazarit — больше чем магазин техники",
    subtitle: "Мы создаём сервис, которому доверяют.",
    link: "/about"
  },
  {
    id: 2,
    image: "/img/banner/banner2.jpg",
    title: "VIP-обслуживание для наших клиентов",
    subtitle: "Персональный подход и приоритетная поддержка.",
    link: "/vipservice"
  },
  {
    id: 3,
    image: "/img/banner/banner3.jpg",
    title: "Подарочные карты Lazarit",
    subtitle: "Идеальный подарок для любого случая.",
    link: "/giftcard"
  }
])

const current = ref(0)
let timer = null

const nextSlide = () => {
  current.value = (current.value + 1) % slides.value.length
}

const prevSlide = () => {
  current.value =
    current.value === 0
      ? slides.value.length - 1
      : current.value - 1
}

const goTo = (i) => {
  current.value = i
  startAuto()
}

const startAuto = () => {
  stopAuto()
  timer = setInterval(nextSlide, 6000)
}

const stopAuto = () => {
  if (timer) clearInterval(timer)
}

onMounted(startAuto)
onBeforeUnmount(stopAuto)
</script>

<template>
<section
  class="relative mx-auto max-w-7xl mt-8 overflow-hidden rounded-2xl h-[360px] sm:h-[460px]"
  @mouseenter="stopAuto"
  @mouseleave="startAuto"
>

  <!-- SLIDER TRACK -->
  <div
    class="flex h-full transition-transform duration-700 ease-[cubic-bezier(.22,.9,.3,1)]"
    :style="{ transform: `translateX(-${current * 100}%)` }"
  >
    <div
      v-for="slide in slides"
      :key="slide.id"
      class="min-w-full h-full relative"
    >
      <!-- IMAGE 100% WIDTH + HEIGHT -->
      <img
        :src="slide.image"
        :alt="slide.title"
        class="absolute inset-0 w-full h-full object-cover"
      />

      <!-- OVERLAY -->
      <div class="absolute inset-0 bg-black/55"></div>

      <!-- CONTENT -->
      <div class="relative z-10 h-full flex items-center px-6 sm:px-16">
        
        <div class="w-full flex flex-col sm:flex-row sm:items-center sm:justify-between gap-8">

          <!-- LEFT TEXT -->
          <div class="max-w-xl">
            <h1 class="text-3xl sm:text-4xl font-bold text-white leading-tight">
              {{ slide.title }}
            </h1>

            <p class="mt-4 text-gray-300 text-base sm:text-lg">
              {{ slide.subtitle }}
            </p>
          </div>

          <!-- RIGHT BUTTON -->
          <div class="shrink-0">
            <a :href="slide.link">
              <button
                class="px-8 py-3 rounded-xl
                       bg-white text-black
                       hover:bg-gray-200
                       font-semibold
                       transition-all duration-300
                       hover:scale-105 active:scale-95"
              >
                Узнать больше
              </button>
            </a>
          </div>

        </div>

      </div>
    </div>
  </div>

  <!-- ARROWS -->
  <button @click="prevSlide" class="slider-arrow left">
    <ChevronLeft class="arrow-icon" />
  </button>

  <button @click="nextSlide" class="slider-arrow right">
    <ChevronRight class="arrow-icon" />
  </button>

  <!-- DOTS -->
  <div class="absolute bottom-6 left-1/2 -translate-x-1/2 flex gap-3">
    <button
      v-for="(_, i) in slides"
      :key="i"
      @click="goTo(i)"
      class="h-2 rounded-full transition-all duration-300"
      :class="current === i ? 'w-8 bg-white' : 'w-2 bg-white/40'"
    />
  </div>

</section>
</template>

<style scoped>
.slider-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%) scale(0.9);

  width: 52px;
  height: 52px;
  border-radius: 50%;

  background: #ffffff;
  border: none;

  display: flex;
  align-items: center;
  justify-content: center;

  cursor: pointer;
  z-index: 10;

  opacity: 0;
  pointer-events: none;

  box-shadow:
    0 10px 25px rgba(0,0,0,0.18),
    inset 0 0 0 1px rgba(15,23,42,0.08);

  transition:
    opacity 0.25s ease,
    transform 0.25s ease,
    box-shadow 0.25s ease,
    background 0.25s ease;
}

.arrow-icon {
  width: 28px;
  height: 28px;
  stroke-width: 2.5;
  color: #0f172a;
}

.slider-arrow.left { left: 18px; }
.slider-arrow.right { right: 18px; }

section:hover .slider-arrow {
  opacity: 1;
  pointer-events: auto;
  transform: translateY(-50%) scale(1);
}

.slider-arrow:hover {
  transform: translateY(-50%) scale(1.08);
  background: #f8fafc;
}

/* DARK MODE */
:root.dark .slider-arrow {
  background: #020617;
}

:root.dark .arrow-icon {
  color: #ffffff;
}
</style>
