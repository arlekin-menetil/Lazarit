// composable/useCatalogFilters.js
import { computed } from "vue"
import { useRoute, useRouter } from "vue-router"

/* ===============================
   DEFAULTS
=============================== */
const DEFAULTS = {
  search: "",
  category: null,
  sub: null,
  brands: [],
  gift_for: [],
  flags: {
    is_hit: false,
    is_new: false,
    is_sale: false,
    is_gift: false, // ✅ ПОДАРКИ
  },
  price: {
    from: null,
    to: null,
  },
}

/* ===============================
   HELPERS
=============================== */
const normalizeArray = (v) =>
  Array.isArray(v) ? v : v ? [v] : []

const bool = (v) => v === "true"

/* ===============================
   COMPOSABLE
=============================== */
export function useCatalogFilters() {
  const route = useRoute()
  const router = useRouter()

  /* ===============================
     QUERY → FILTERS
     🔥 SOURCE OF TRUTH
  =============================== */
  const filters = computed(() => {
    const q = route.query
    const p = route.params

    return {
      search: q.search ?? DEFAULTS.search,
      category: p.category ?? DEFAULTS.category,
      sub: q.sub ?? DEFAULTS.sub,

      brands: normalizeArray(q.brand).filter(Boolean),
      gift_for: normalizeArray(q.gift_for).filter(Boolean),

      flags: {
        is_hit: bool(q.is_hit),
        is_new: bool(q.is_new),
        is_sale: bool(q.is_sale),
        is_gift: bool(q.is_gift), // ✅ ВАЖНО
      },

      price: {
        from: q.price_from ? Number(q.price_from) : null,
        to: q.price_to ? Number(q.price_to) : null,
      },
    }
  })

  /* ===============================
     APPLY FILTERS (SAFE MERGE)
  =============================== */
  const applyFilters = (patch = {}, { replace = true } = {}) => {
    const current = filters.value

    const next = {
      ...current,
      ...patch,
      flags: {
        ...current.flags,
        ...(patch.flags || {}),
      },
      price: {
        ...current.price,
        ...(patch.price || {}),
      },
    }

    router[replace ? "replace" : "push"]({
      query: {
        search: next.search || undefined,
        sub: next.sub || undefined,

        brand: next.brands.length ? next.brands : undefined,
        gift_for: next.gift_for.length ? next.gift_for : undefined,

        is_hit: next.flags.is_hit ? "true" : undefined,
        is_new: next.flags.is_new ? "true" : undefined,
        is_sale: next.flags.is_sale ? "true" : undefined,
        is_gift: next.flags.is_gift ? "true" : undefined, // ✅ ВАЖНО

        price_from:
          typeof next.price.from === "number"
            ? next.price.from
            : undefined,

        price_to:
          typeof next.price.to === "number"
            ? next.price.to
            : undefined,
      },
    })
  }

  /* ===============================
     RESET FILTERS
     category остаётся в params
  =============================== */
  const resetFilters = () => {
    router.replace({ query: {} })
  }

  return {
    filters,
    applyFilters,
    resetFilters,
  }
}
