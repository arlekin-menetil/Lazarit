import { defineStore } from "pinia"
import { allProducts } from "@/data/categories/products"

export const useSearchStore = defineStore("search", {
  state: () => ({
    query: "",
    products: [],
    brands: [],
    loading: false,
  }),

  actions: {
    async search(q) {
      this.query = q

      if (!q || q.length < 2) {
        this.clear()
        return
      }

      const currentQuery = q
      this.loading = true

      await new Promise(r => setTimeout(r, 150))

      if (this.query !== currentQuery) return

      const lowerQ = q.toLowerCase()

      // 🔹 Товары
      const matchedProducts = allProducts.filter(p =>
        p.title?.toLowerCase().includes(lowerQ) ||
        p.brand?.toLowerCase().includes(lowerQ)
      )

      this.products = matchedProducts.slice(0, 6)

      // 🔹 Бренды (объекты, не строки)
      const matchedBrands = [
        ...new Set(
          allProducts
            .map(p => p.brand)
            .filter(b => b?.toLowerCase().includes(lowerQ))
        ),
      ]

      this.brands = matchedBrands
        .slice(0, 5)
        .map(b => ({ name: b }))

      this.loading = false
    },

    clear() {
      this.query = ""
      this.products = []
      this.brands = []
      this.loading = false
    },
  },
})
