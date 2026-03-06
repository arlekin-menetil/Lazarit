<script setup>
import HeroBanner from '@/components/home/HeroBanner.vue'
import CategoryCarousel from '@/components/home/CategoryCarousel.vue'
import BestsellerGrid from '@/components/home/BestsellerGrid.vue'
import NewItemsGrid from '@/components/home/NewItemsGrid.vue'
/*import BrandStrip from '@/components/home/BrandStrip.vue'*/
import BuyEffect from '@/components/home/BuyProfitably.vue'
import IdealSet from '@/components/home/IdealSet.vue'
</script>

<template>
  <div>
    <HeroBanner />
    <CategoryCarousel />
    <BestsellerGrid />
    <NewItemsGrid />
    <BrandStrip />
    <BuyEffect />
    <IdealSet />
  </div>
</template>
