<template>
  <section class="max-w-7xl mx-auto mt-14">
    <h2 class="text-xl font-semibold mb-4">Горячие предложения</h2>

    <div class="relative w-full overflow-x-auto flex space-x-6 pb-4">

      <div
        v-for="deal in deals"
        :key="deal.id"
        class="min-w-[340px] h-[180px] bg-dark-2 rounded-xl relative overflow-hidden
               border border-dark-3 hover:border-accent-primary/40 transition cursor-pointer"
      >
        <img :src="deal.image" class="absolute inset-0 w-full h-full object-cover opacity-60" />

        <div class="absolute inset-0 p-5 flex flex-col justify-between">
          <h3 class="text-lg font-semibold text-white">{{ deal.title }}</h3>
          <p class="text-gray-300 text-sm">{{ deal.desc }}</p>
          <button class="self-start bg-accent-primary px-4 py-2 rounded-md text-sm mt-2">
            Подробнее
          </button>
        </div>
      </div>

    </div>
  </section>
</template>

<script setup>
const deals = [
  { id: 1, title: "Скидка 20% на смартфоны", desc: "Только до конца недели", image: "/img/banners/phones.jpg" },
  { id: 2, title: "Геймерская распродажа", desc: "Наушники, мыши, клавиатуры", image: "/img/banners/gaming.jpg" },
  { id: 3, title: "Бытовая техника", desc: "Скидки до 30%", image: "/img/banners/home.jpg" },
]
</script>
