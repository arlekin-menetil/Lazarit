<script setup>
import { ref, computed, watch } from "vue"
import { useRoute, useRouter } from "vue-router"
import {
  Search,
  ChevronDown,
  X,
  Flame,
  Sparkles,
  Gift,
  Percent
} from "lucide-vue-next"

import { useCatalogFilters } from "@/composable/useCatalogFilters"
import { allProducts } from "@/data/categories/products"

/* ================= ROUTER ================= */
const route = useRoute()
const router = useRouter()

/* ================= FILTERS ================= */
const { filters, applyFilters, resetFilters } = useCatalogFilters()

/* ================= PRICE LIMITS ================= */
const MIN_PRICE = 20_000
const MAX_PRICE = 20_000_000

/* ================= UI STATE ================= */
const mobileOpen = ref(false)
const quickOpen = ref(true)
const subsOpen = ref(true)
const brandsOpen = ref(true)

/* =================================================
   🔍 SEARCH
================================================= */
const localSearch = ref(filters.value.search ?? "")

watch(
  () => filters.value.search,
  v => (localSearch.value = v ?? "")
)

let searchTimer
const applySearch = () => {
  clearTimeout(searchTimer)
  searchTimer = setTimeout(() => {
    applyFilters({ search: localSearch.value || undefined })
  }, 400)
}

/* =================================================
   💰 PRICE
================================================= */
const localFrom = ref(filters.value.price?.from ?? MIN_PRICE)
const localTo   = ref(filters.value.price?.to   ?? MAX_PRICE)

watch(
  () => filters.value.price,
  v => {
    localFrom.value = v?.from ?? MIN_PRICE
    localTo.value   = v?.to   ?? MAX_PRICE
  }
)

const applyPrice = () => {
  if (localFrom.value < MIN_PRICE) localFrom.value = MIN_PRICE
  if (localTo.value > MAX_PRICE) localTo.value = MAX_PRICE
  if (localFrom.value > localTo.value) {
    localFrom.value = localTo.value
  }

  applyFilters({
    price: {
      from: localFrom.value,
      to: localTo.value
    }
  })
}

/* ================= RANGE UI ================= */
const left = computed(() =>
  ((localFrom.value - MIN_PRICE) / (MAX_PRICE - MIN_PRICE)) * 100
)

const right = computed(() =>
  ((localTo.value - MIN_PRICE) / (MAX_PRICE - MIN_PRICE)) * 100
)

/* =================================================
   📦 PRODUCTS (COUNTS)
================================================= */
const productsInCategory = computed(() => {
  const category = route.params.category
  return allProducts.filter(
    p => !category || p.category === category
  )
})

/* =================================================
   ⚡ QUICK FILTERS
================================================= */
const quickFilters = [
  { key: "is_hit",  label: "Хиты",     icon: Flame },
  { key: "is_new",  label: "Новинки",  icon: Sparkles },
  { key: "is_gift", label: "Подарки",  icon: Gift },
  { key: "is_sale", label: "Выгодные", icon: Percent }
]

const toggleFlag = key => {
  applyFilters({
    flags: {
      ...filters.value.flags,
      [key]: !filters.value.flags[key]
    }
  })
}

/* =================================================
   🧩 SUB CATEGORIES (через QUERY)
================================================= */
const availableSubs = computed(() => {
  const map = {}
  productsInCategory.value.forEach(p => {
    if (!p.sub) return
    map[p.sub] = (map[p.sub] || 0) + 1
  })
  return Object.entries(map).map(([key, count]) => ({ key, count }))
})

const toggleSub = sub => {
  const category = route.params.category

  const newQuery = { ...route.query }

  if (route.query.sub === sub) {
    delete newQuery.sub
  } else {
    newQuery.sub = sub
  }

  router.push({
    name: "catalog-items",
    params: { category },
    query: newQuery
  })
}

/* =================================================
   🏷 BRANDS
================================================= */
const availableBrands = computed(() => {
  const map = {}
  productsInCategory.value.forEach(p => {
    if (!p.brand) return
    map[p.brand] = (map[p.brand] || 0) + 1
  })
  return Object.entries(map).map(([name, count]) => ({ name, count }))
})

const isBrandActive = (name) => {
  return filters.value.brands.includes(String(name).toLowerCase())
}

const toggleBrand = brand => {
  const value = String(brand).toLowerCase()
  const set = new Set(filters.value.brands)

  set.has(value) ? set.delete(value) : set.add(value)

  applyFilters({
    brands: [...set]
  })
}
</script>

<template>
  <!-- MOBILE FILTER BUTTON -->
  <button
    class="lg:hidden mb-3 px-3 py-1.5 rounded-lg text-sm font-medium
           bg-blue-600 text-white hover:bg-blue-700 transition"
    @click="mobileOpen = true"
  >
    Фильтры
  </button>

  <!-- OVERLAY -->
  <transition name="fade">
    <div
      v-if="mobileOpen"
      class="mobile-overlay open lg:hidden fixed inset-0 bg-black/50 z-40"
      @click="mobileOpen = false"
    />
  </transition>

  <!-- SIDEBAR -->
  <aside
    class="sidebar lg:w-[260px] bg-gray-50 dark:bg-[#0d1520] rounded-xl
           fixed lg:static inset-x-0 bottom-0 lg:bottom-auto
           z-50"
    :class="{ open: mobileOpen }"
  >
    <!-- MOBILE HEADER -->
    <div v-if="mobileOpen" class="mobile-header lg:hidden">
      <span>Фильтры</span>
      <X class="w-6 h-6 cursor-pointer" @click="mobileOpen = false" />
    </div>

    <div class="p-4">

      <!-- ================= SEARCH ================= -->
      <div class="sidebar-block">
        <div class="search-wrapper">
          <Search class="search-icon" />
          <input
            v-model="localSearch"
            @input="applySearch"
            placeholder="Поиск товара"
            class="search-input"
          />
        </div>
      </div>

      <!-- ================= QUICK FILTERS ================= -->
      <div class="sidebar-block">
        <button class="accordion-header" @click="quickOpen = !quickOpen">
          <span>Подборки</span>
          <ChevronDown class="accordion-icon" :class="{ open: quickOpen }" />
        </button>

        <Transition name="accordion">
          <div v-if="quickOpen" class="mt-3 space-y-2">
            <button
              v-for="f in quickFilters"
              :key="f.key"
              @click.stop="toggleFlag(f.key)"
              class="quick-filter-btn w-full px-3 py-2 rounded-lg
                     text-sm font-medium flex items-center transition"
              :class="{
                'bg-blue-600 text-white': filters.flags[f.key],
                'bg-gray-100 dark:bg-[#111827] hover:bg-gray-200 dark:hover:bg-[#1f2937]':
                  !filters.flags[f.key]
              }"
            >
              <component :is="f.icon" class="w-4 h-4 shrink-0" />
              <span class="quick-filter-text">{{ f.label }}</span>
            </button>
          </div>
        </Transition>
      </div>

      <!-- ================= SUB CATEGORIES ================= -->
      <div class="sidebar-block">
        <button class="accordion-header" @click="subsOpen = !subsOpen">
          <span>Подкатегории</span>
          <ChevronDown class="accordion-icon" :class="{ open: subsOpen }" />
        </button>

        <Transition name="accordion">
          <ul v-if="subsOpen" class="sidebar-list mt-2">
            <li
              v-for="s in availableSubs"
              :key="s.key"
              @click.stop="toggleSub(s.key)"
              class="category-item"
              :class="{ active: route.query.sub === s.key }"
            >
              <span class="category-name">{{ s.key }}</span>
              <span class="category-count">{{ s.count }}</span>
            </li>
          </ul>
        </Transition>
      </div>

      <!-- ================= PRICE ================= -->
      <div class="sidebar-block">
        <h3 class="sidebar-title">Цена</h3>

        <div class="range-inputs">
          <input
            type="number"
            :min="MIN_PRICE"
            :max="MAX_PRICE"
            v-model.number="localFrom"
            @change="applyPrice"
          />
          <span class="dash">—</span>
          <input
            type="number"
            :min="MIN_PRICE"
            :max="MAX_PRICE"
            v-model.number="localTo"
            @change="applyPrice"
          />
        </div>

        <div class="range-wrapper">
          <div class="range-track" />
          <div
            class="range-active"
            :style="{ left: left + '%', width: (right - left) + '%' }"
          />

          <input
            type="range"
            :min="MIN_PRICE"
            :max="MAX_PRICE"
            v-model.number="localFrom"
            @input="applyPrice"
            class="range"
          />
          <input
            type="range"
            :min="MIN_PRICE"
            :max="MAX_PRICE"
            v-model.number="localTo"
            @input="applyPrice"
            class="range"
          />
        </div>
      </div>

      <!-- ================= BRANDS (🔥 FIXED) ================= -->
      <div class="sidebar-block">
        <button class="accordion-header" @click="brandsOpen = !brandsOpen">
          <span>Бренды</span>
          <ChevronDown class="accordion-icon" :class="{ open: brandsOpen }" />
        </button>

        <Transition name="accordion">
          <div v-if="brandsOpen" class="mt-2">
            <label
              v-for="b in availableBrands"
              :key="b.name"
              class="checkbox brand-item"
              :class="{ active: isBrandActive(b.name) }"
            >
              <input
                type="checkbox"
                :checked="isBrandActive(b.name)"
                @change="toggleBrand(b.name)"
              />

              <span class="brand-name">{{ b.name }}</span>
              <span class="brand-count">{{ b.count }}</span>
            </label>
          </div>
        </Transition>
      </div>

      <!-- ================= RESET ================= -->
      <button class="reset-btn" @click="resetFilters()">
        Сбросить фильтры
      </button>

    </div>
  </aside>
</template>

<style scoped>
  /* =====================================================
   BASE
===================================================== */
.sidebar-block {
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 14px;
  padding: 16px;
  margin-bottom: 16px;
  transition:
    transform .25s ease,
    box-shadow .25s ease,
    border-color .25s ease;
}

.sidebar-block:hover {
  transform: translateY(-1px);
  box-shadow: 0 8px 28px rgba(0,0,0,.08);
  border-color: #d1d5db;
}

/* DARK */
:root.dark .sidebar-block {
  background: #0f1621;
  border-color: #1f2a3a;
}

:root.dark .sidebar-block:hover {
  box-shadow: 0 0 25px rgba(59,130,246,.35);
  border-color: #334155;
}

/* =====================================================
   TITLES
===================================================== */
.sidebar-title {
  font-size: 14px;
  font-weight: 600;
  color: #111827;
  margin-bottom: 10px;
}

:root.dark .sidebar-title {
  color: #e5e7eb;
}

/* =====================================================
   ACCORDION
===================================================== */
.accordion-header {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: none;
  border: none;
  color: #111827;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  padding: 0;
}

:root.dark .accordion-header {
  color: #e5e7eb;
}

.accordion-icon {
  width: 18px;
  height: 18px;
  color: #64748b;
  transition: transform .25s ease;
}

.accordion-icon.open {
  transform: rotate(180deg);
}

.accordion-body {
  overflow: hidden;
}

/* =====================================================
   SEARCH
===================================================== */
.search-wrapper {
  position: relative;
}

.search-icon {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 16px;
  color: #64748b;
}

.search-input {
  width: 100%;
  padding: 10px 12px 10px 36px;
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 10px;
  color: #111827;
}

:root.dark .search-input {
  background: #111827;
  border-color: #1f2a3a;
  color: #ffffff;
}

/* =====================================================
   INPUT PAIRS
===================================================== */
.range-inputs {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
}

.range-inputs input {
  width: 100%;
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 6px;
  color: #111827;
}

:root.dark .range-inputs input {
  background: #111827;
  border-color: #1f2a3a;
  color: #ffffff;
}

.range-inputs input::-webkit-inner-spin-button,
.range-inputs input::-webkit-outer-spin-button {
  -webkit-appearance: none;
}

.range-inputs input {
  appearance: textfield;
  -moz-appearance: textfield;
}

.dash {
  color: #6b7280;
}

/* =====================================================
   RANGE
===================================================== */
.range-wrapper {
  position: relative;
  height: 24px;
}

.range-track {
  position: absolute;
  inset: 0;
  top: 50%;
  height: 4px;
  background: #e5e7eb;
  transform: translateY(-50%);
}

:root.dark .range-track {
  background: #1f2937;
}

.range-active {
  position: absolute;
  top: 50%;
  height: 4px;
  background: #2563eb;
  transform: translateY(-50%);
}

.range {
  position: absolute;
  inset: 0;
  appearance: none;
  background: none;
  pointer-events: none;
}

.range::-webkit-slider-thumb,
.range::-moz-range-thumb {
  pointer-events: all;
  width: 14px;
  height: 14px;
  background: #2563eb;
  border-radius: 50%;
}

/* =====================================================
   LISTS
===================================================== */
.sidebar-list li {
  font-size: 14px;
  cursor: pointer;
}

.category-item.active {
  background: #2563eb;
  color: #fff;
}

/* =====================================================
   RESET BUTTON
===================================================== */
.reset-btn {
  width: 100%;
  padding: 10px;
  border-radius: 10px;
}

/* =====================================================
   MOBILE OVERLAY
===================================================== */
.mobile-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,.55);
  z-index: 40;
  opacity: 0;
  pointer-events: none;
  transition: opacity .3s ease;
}

.mobile-overlay.open {
  opacity: 1;
  pointer-events: auto;
}

/* =====================================================
   🔥 FINAL FIX — НЕ ЛОМАЕТ НИЧЕГО
===================================================== */

/* DESKTOP — sidebar ВСЕГДА обычный */
@media (min-width: 1025px) {
  aside {
    position: static !important;
    transform: none !important;
    opacity: 1 !important;
    display: block !important;
    box-shadow: none !important;
  }
}

/* MOBILE — sidebar ТОЛЬКО через .open */
@media (max-width: 1024px) {
  aside {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;

    transform: translateY(100%);
    opacity: 0;
    display: block;

    transition: transform .35s ease, opacity .35s ease;
  }

  aside.open {
    transform: translateY(0);
    opacity: 1;
  }
}

/* DARK */
:root.dark .sidebar-block {
  background: #0f1621;
  border-color: #1f2a3a;
}

:root.dark .sidebar-block:hover {
  box-shadow: 0 0 25px rgba(59,130,246,.35);
  border-color: #334155;
}

/* =====================================================
   TITLES
===================================================== */
.sidebar-title {
  font-size: 14px;
  font-weight: 600;
  color: #111827;
  margin-bottom: 10px;
}

:root.dark .sidebar-title {
  color: #e5e7eb;
}

/* =====================================================
   ACCORDION
===================================================== */
.accordion-header {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: none;
  border: none;
  color: #111827;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  padding: 0;
}

:root.dark .accordion-header {
  color: #e5e7eb;
}

.accordion-icon {
  width: 18px;
  height: 18px;
  color: #64748b;
  transition: transform .25s ease;
}

.accordion-icon.open {
  transform: rotate(180deg);
}

.accordion-body {
  overflow: hidden;
}

/* =====================================================
   SEARCH
===================================================== */
.search-wrapper {
  position: relative;
}

.search-icon {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 16px;
  color: #64748b;
}

.search-input {
  width: 100%;
  padding: 10px 12px 10px 36px;
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 10px;
  color: #111827;
}

:root.dark .search-input {
  background: #111827;
  border-color: #1f2a3a;
  color: #ffffff;
}

/* LIGHT */
.search-input {
  width: 100%;
  padding: 10px 12px 10px 36px;
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 10px;
  color: #111827;
  transition: border-color .2s, box-shadow .2s;
}

.search-input::placeholder {
  color: #9ca3af;
}

.search-input:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37,99,235,.15);
}

/* DARK */
:root.dark .search-input {
  background: #111827;
  border-color: #1f2a3a;
  color: #ffffff;
}

:root.dark .search-input::placeholder {
  color: #6b7280;
}

/* =====================================================
   INPUT PAIRS
===================================================== */
.range-inputs {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
}

/* LIGHT */
.range-inputs input {
  width: 100%;
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 6px;
  color: #111827;
  font-size: 13px;
  transition: border-color .2s, box-shadow .2s;
}

.range-inputs input:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37,99,235,.15);
}

/* DARK */
:root.dark .range-inputs input {
  background: #111827;
  border-color: #1f2a3a;
  color: #ffffff;
}

/* remove arrows */
.range-inputs input::-webkit-inner-spin-button,
.range-inputs input::-webkit-outer-spin-button {
  -webkit-appearance: none;
}
.range-inputs input {
  appearance: textfield;
  -moz-appearance: textfield;
}


.dash {
  color: #6b7280;
}

/* =====================================================
   RANGE (FIXED, CENTERED)
===================================================== */
.range-wrapper {
  position: relative;
  height: 24px;
  display: flex;
  align-items: center;
}

.range-track {
  position: absolute;
  left: 0;
  right: 0;
  top: 50%;
  height: 4px;
  background: #e5e7eb;
  border-radius: 4px;
  transform: translateY(-50%);
}

:root.dark .range-track {
  background: #1f2937;
}

.range-active {
  position: absolute;
  top: 50%;
  height: 4px;
  background: #2563eb;
  border-radius: 4px;
  transform: translateY(-50%);
}

.range {
  position: absolute;
  left: 0;
  right: 0;
  height: 24px;
  margin: 0;
  padding: 0;
  appearance: none;
  background: none;
  pointer-events: none;
}

.range::-webkit-slider-runnable-track {
  height: 4px;
  background: transparent;
}

.range::-moz-range-track {
  height: 4px;
  background: transparent;
}

.range::-webkit-slider-thumb {
  pointer-events: all;
  appearance: none;
  width: 14px;
  height: 14px;
  background: #2563eb;
  border-radius: 50%;
  cursor: pointer;
  margin-top: -5px;
}

.range::-moz-range-thumb {
  pointer-events: all;
  width: 14px;
  height: 14px;
  background: #2563eb;
  border-radius: 50%;
  cursor: pointer;
}

/* =====================================================
   LISTS
===================================================== */
.sidebar-list li {
  color: #374151;
  font-size: 14px;
  margin-bottom: 6px;
  cursor: pointer;
  transition: color .2s;
}

.sidebar-list li:hover {
  color: #111827;
}

:root.dark .sidebar-list li {
  color: #cbd5e1;
}

:root.dark .sidebar-list li:hover {
  color: #ffffff;
}

/* =====================================================
   BRANDS
===================================================== */
.checkbox {
  display: flex;
  gap: 8px;
  font-size: 14px;
  color: #374151;
  margin-bottom: 6px;
}

:root.dark .checkbox {
  color: #cbd5e1;
}

/* =====================================================
   RESET BUTTON
===================================================== */
.reset-btn {
  width: 100%;
  padding: 10px;
  background: #f1f5f9;
  border-radius: 10px;
  color: #111827;
  border: 1px solid #d1d5db;
  transition: background .2s, border-color .2s;
}

.reset-btn:hover {
  background: #e5e7eb;
}

/* DARK */
:root.dark .reset-btn {
  background: #1f2937;
  border-color: #1f2a3a;
  color: #ffffff;
}

:root.dark .reset-btn:hover {
  background: #334155;
}

/* =====================================================
   CATEGORY ACTIVE STATE
===================================================== */
.category-item {
  padding: 6px 8px;
  border-radius: 8px;
  cursor: pointer;
  transition: background .2s ease, color .2s ease;
}

.category-item:hover {
  background: #e5e7eb;
}

.category-item.active {
  background: #2563eb;
  color: #ffffff;
}

:root.dark .category-item:hover {
  background: #1f2937;
}

:root.dark .category-item.active {
  background: #2563eb;
  color: #ffffff;
}

/* =====================================================
   BRANDS (ACTIVE LIKE CATEGORIES) 🔥
===================================================== */
.brand-item {
  padding: 6px 8px;
  border-radius: 8px;
  cursor: pointer;
  transition: background .2s ease, color .2s ease;
}

.brand-item:hover {
  background: #e5e7eb;
}

.brand-item.active {
  background: #2563eb;
  color: #ffffff;
}

/* DARK */
:root.dark .brand-item:hover {
  background: #1f2937;
}

:root.dark .brand-item.active {
  background: #2563eb;
  color: #ffffff;
}

/* чекбокс в стиле */
.brand-item input {
  accent-color: #2563eb;
}

/* =====================================================
   ACCORDION TRANSITIONS
===================================================== */
.accordion-enter-active,
.accordion-leave-active {
  transition: all .25s ease;
}

.accordion-enter-from {
  opacity: 0;
  transform: translateY(-6px);
}

.accordion-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}

/* =====================================================
   PRODUCTS APPEAR / LEAVE (ProductList)
===================================================== */
.products-enter-active,
.products-leave-active {
  transition: all .3s ease;
}

.products-enter-from {
  opacity: 0;
  transform: translateY(12px);
}

.products-leave-to {
  opacity: 0;
  transform: translateY(-12px);
}

/* =====================================================
   MOBILE SIDEBAR
===================================================== */
@media (max-width: 1024px) {
  aside {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    z-index: 50;
    max-height: 85vh;
    overflow-y: auto;
    border-radius: 18px 18px 0 0;
    box-shadow: 0 -12px 40px rgba(0,0,0,.25);
  }

  .sidebar-block {
    margin-bottom: 12px;
  }
}

/* =====================================================
   MOBILE OVERLAY (BACKGROUND DIM)
===================================================== */
.mobile-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.55);
  z-index: 40;
  opacity: 0;
  transition: opacity .3s ease;
}

.mobile-overlay.open {
  opacity: 1;
}

/* =====================================================
   MOBILE SIDEBAR SLIDE (ADD-ON, SAFE)
===================================================== */
@media (max-width: 1024px) {
  aside {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;

    z-index: 50;
    max-height: 85vh;
    overflow-y: auto;

    border-radius: 18px 18px 0 0;
    box-shadow: 0 -12px 40px rgba(0,0,0,.25);

    /* 👇 MAGIC */
    transform: translateY(100%);
    transition:
      transform .35s ease,
      opacity .35s ease;

    opacity: 0;
    will-change: transform;
  }

  aside.open {
    transform: translateY(0);
    opacity: 1;
  }
}

/* =====================================================
   MOBILE HEADER (OPTIONAL, SAFE)
===================================================== */
.mobile-header {
  display: flex;
  align-items: center;
  justify-content: space-between;

  padding: 14px 16px;
  font-size: 15px;
  font-weight: 600;

  border-bottom: 1px solid #e5e7eb;
}

:root.dark .mobile-header {
  border-color: #1f2a3a;
}

/* =====================================================
   RANGE / INPUT COMPATIBILITY (FIX)
===================================================== */
input,
.range {
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
}

/* =====================================================
   QUICK FILTERS — ICON LEFT / TEXT CENTER + COLORS
===================================================== */
.quick-filter-btn {
  position: relative;
  display: flex;
  align-items: center;

  padding: 10px 12px 10px 40px; /* место под иконку */
  border-radius: 10px;

  background: #f1f5f9;
  color: #111827;

  transition: background .2s ease, color .2s ease;
}

/* hover */
.quick-filter-btn:hover {
  background: #e5e7eb;
}

/* ACTIVE */
.quick-filter-btn.bg-blue-600 {
  background: #2563eb;
  color: #ffffff;
}

/* icon */
.quick-filter-btn svg {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
}

/* text perfectly centered */
.quick-filter-text {
  flex: 1;
  text-align: center;
  line-height: 1.2;
}

/* DARK */
:root.dark .quick-filter-btn {
  background: #111827;
  color: #e5e7eb;
}

:root.dark .quick-filter-btn:hover {
  background: #1f2937;
}

:root.dark .quick-filter-btn.bg-blue-600 {
  background: #2563eb;
  color: #ffffff;
}


/* =====================================================
   SUB CATEGORIES — ROW + COUNT BADGE
===================================================== */
.category-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;

  padding: 6px 8px;
  border-radius: 8px;
  cursor: pointer;

  transition: background .2s ease, color .2s ease;
}

.category-item:hover {
  background: #e5e7eb;
}

:root.dark .category-item:hover {
  background: #1f2937;
}

/* COUNT */
.category-count {
  min-width: 28px;
  padding: 2px 8px;

  font-size: 12px;
  font-weight: 600;
  text-align: center;

  border-radius: 999px;
  background: #e5e7eb;
  color: #374151;
}

/* ACTIVE */
.category-item.active {
  background: #2563eb;
  color: #ffffff;
}

.category-item.active .category-count {
  background: rgba(255,255,255,.25);
  color: #ffffff;
}

/* DARK */
:root.dark .category-count {
  background: #1f2937;
  color: #cbd5e1;
}

:root.dark .category-item.active {
  background: #2563eb;
}

:root.dark .category-item.active .category-count {
  background: rgba(255,255,255,.3);
}


/* =====================================================
   BRANDS — TEXT LEFT / COUNT RIGHT
===================================================== */
.brand-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

/* текст растягивается, счётчик уходит вправо */
.brand-item span:first-of-type {
  flex: 1;
}

/* COUNT */
.brand-count {
  min-width: 28px;
  padding: 2px 8px;

  font-size: 12px;
  font-weight: 600;
  text-align: center;

  border-radius: 999px;
  background: #e5e7eb;
  color: #374151;
}

/* ACTIVE */
.brand-item.active .brand-count {
  background: rgba(255,255,255,.25);
  color: #ffffff;
}

/* DARK */
:root.dark .brand-count {
  background: #1f2937;
  color: #cbd5e1;
}

:root.dark .brand-item.active .brand-count {
  background: rgba(255,255,255,.3);
}


/* =====================================================
   DESKTOP VS MOBILE VISIBILITY FIX
===================================================== */

/* 🖥 DESKTOP — sidebar всегда виден */
@media (min-width: 1025px) {
  aside {
    position: static !important;
    transform: none !important;
    opacity: 1 !important;
    max-height: none !important;
    box-shadow: none !important;
  }

  .mobile-overlay {
    display: none !important;
  }
}


/* =====================================================
   MOBILE FILTER BUTTON
===================================================== */
.mobile-filters-btn {
  display: none;
}

@media (max-width: 1024px) {
  .mobile-filters-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;

    padding: 10px 16px;
    margin-bottom: 12px;

    border-radius: 12px;
    background: #2563eb;
    color: #ffffff;
    font-weight: 600;
  }
}
</style>
