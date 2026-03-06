// src/composable/useAvailableBrands.js
import { computed } from "vue"
import { productsMock } from "@/data/products/productsMock"
import { brandsByCategory } from "@/data/brands"

export function useAvailableBrands(categorySlug) {
  return computed(() => {
    const activeProducts = productsMock.filter(
      p =>
        p.category === categorySlug &&
        p.is_active &&
        p.in_stock
    )

    const usedBrandSlugs = new Set(
      activeProducts.map(p => p.brand)
    )

    return brandsByCategory[categorySlug].filter(brand =>
      usedBrandSlugs.has(brand.slug)
    )
  })
}
