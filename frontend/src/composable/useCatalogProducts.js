import { computed } from "vue"
import { useRoute } from "vue-router"
import { allProducts } from "@/data/categories/products"

export function useCatalogProducts() {
  const route = useRoute()

  /* ================= FILTERED PRODUCTS ================= */
  const products = computed(() => {
    const { category } = route.params
    const { sub, brand, search } = route.query

    return allProducts.filter(p => {
      if (category && p.category !== category) return false
      if (sub && p.sub !== sub) return false
      if (brand && p.brand !== brand) return false
      if (search && !p.title.toLowerCase().includes(search.toLowerCase()))
        return false
      return true
    })
  })

  /* ================= AVAILABLE BRANDS ================= */
  const availableBrands = computed(() => {
    const map = new Map()

    products.value.forEach(p => {
      if (!map.has(p.brand)) {
        map.set(p.brand, {
          slug: p.brand,
          name: p.brand.charAt(0).toUpperCase() + p.brand.slice(1)
        })
      }
    })

    return Array.from(map.values())
  })

  /* ================= PRICE RANGE ================= */
  const priceRange = computed(() => {
    if (!products.value.length) return { min: null, max: null }

    const prices = products.value.map(p => p.price)
    return {
      min: Math.min(...prices),
      max: Math.max(...prices),
    }
  })

  return {
    products,
    availableBrands,
    priceRange,
  }
}
