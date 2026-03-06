<script setup>
import { ChevronDown, X } from "lucide-vue-next"
import { useCatalogFilters } from "@/composable/useCatalogFilters"

const props = defineProps({
  servicesOpen: { type: Boolean, default: false }
})

const emit = defineEmits(["toggleServices"])

/* ================= FILTERS ================= */
const { filters } = useCatalogFilters()

/**
 * 🔥 ЕДИНАЯ МОДЕЛЬ НАВИГАЦИИ
 * category → params
 * sub / brand → query
 */
const leftLinks = [
  { label: "Акции", to: "/promotions" },

  { label: "Samsung", category: "smartfony", brand: "samsung" },
  { label: "Apple", category: "smartfony", brand: "apple" },

  { label: "Игры и приставки", category: "games" },
  { label: "Телевизоры", category: "tv" },

  { label: "Роботы-пылесосы", category: "appliances", sub: "vacuum" },
  { label: "Кофемашины", category: "appliances", sub: "coffee" },
  { label: "Стиральные машины", category: "appliances", sub: "washers" },

  { label: "Ноутбуки", category: "laptops" }
]

/**
 * ✅ ACTIVE STATE — ТОЛЬКО ЧЕРЕЗ filters
 */
const isActiveCatalogLink = (link) => {
  const { category, sub, brands } = filters.value

  if (category !== link.category) return false

  // sub
  if (link.sub) {
    if (sub !== link.sub) return false
  } else if (sub) {
    return false
  }

  // brand (filters.brands всегда lowercase)
  if (link.brand) {
    if (!brands.includes(link.brand.toLowerCase())) return false
  } else if (brands.length) {
    return false
  }

  return true
}
</script>

<template>
  <nav class="topnav select-none">
    <div class="container flex items-center justify-between py-3">

      <!-- ЛЕВОЕ МЕНЮ -->
      <ul class="hidden md:flex items-center space-x-6 text-sm tracking-tight">
        <li v-for="link in leftLinks" :key="link.label">

          <!-- ОБЫЧНЫЕ СТРАНИЦЫ -->
          <RouterLink
            v-if="link.to"
            :to="link.to"
            class="nav-link whitespace-nowrap"
            active-class="active"
          >
            {{ link.label }}
          </RouterLink>

          <!-- КАТАЛОГ -->
          <RouterLink
            v-else
            :to="{
              name: 'catalog-items',
              params: { category: link.category },
              query: {
                ...(link.sub ? { sub: link.sub } : {}),
                ...(link.brand ? { brand: link.brand } : {})
              }
            }"
            class="nav-link whitespace-nowrap"
            :class="{ active: isActiveCatalogLink(link) }"
          >
            {{ link.label }}
          </RouterLink>

        </li>
      </ul>

      <!-- MOBILE -->
      <div class="md:hidden text-sm text-muted">
        Навигация
      </div>

      <!-- СЕРВИСЫ -->
      <button
        @click="emit('toggleServices')"
        class="services-btn"
        :class="{ active: props.servicesOpen }"
      >
        <span class="services-text">Сервисы</span>

        <div class="relative w-5 h-5">
          <ChevronDown
            v-if="!props.servicesOpen"
            class="absolute inset-0 w-5 h-5 transition"
          />
          <X
            v-else
            class="absolute inset-0 w-5 h-5 transition rotate-90"
          />
        </div>
      </button>

    </div>
  </nav>
</template>


<style scoped>
/* ================= ОСНОВА ================= */
.topnav {
  background: #ffffff;
  border-bottom: 1px solid #e5e7eb;
  color: #0f172a;
}

:root.dark .topnav {
  background: #0f1621;
  border-bottom: 1px solid #1f2a3a;
  color: #e5e7eb;
}

/* ================= ТЕКСТ ================= */
.text-muted {
  color: #64748b;
}

:root.dark .text-muted {
  color: #94a3b8;
}

/* ================= ССЫЛКИ ================= */
.nav-link {
  cursor: pointer;
  color: #475569;
  transition: color .25s;
}

.nav-link:hover {
  color: #2563eb;
}

.nav-link.active {
  color: #0f172a;
  font-weight: 600;
}

:root.dark .nav-link {
  color: #cbd5e1;
}

:root.dark .nav-link:hover {
  color: #ffffff;
}

:root.dark .nav-link.active {
  color: #ffffff;
}

/* ================= КНОПКА СЕРВИСЫ ================= */
.services-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  border-radius: 8px;
  font-size: 14px;
  transition: background .25s;
}

.services-text {
  color: #ffffff;
}

.services-btn:hover {
  background: #2563eb;
}

.services-btn.active {
  background: #1d4ed8;
}

/* ================= CONTAINER ================= */
.container {
  width: 100%;
  padding-left: 1rem;
  padding-right: 1rem;
}

@media (min-width: 768px) {
  .container {
    max-width: 1400px;
    margin: 0 auto;
  }
}

@media (min-width: 1536px) {
  .container {
    max-width: 1600px;
  }
}
</style>
