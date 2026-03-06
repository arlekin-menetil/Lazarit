import { allProducts } from "./products"
import { productDetails } from "@/data/productDetails"

export function getProductBySlug(slug) {
  const base = allProducts.find(p => p.slug === slug)

  if (!base) return null

  return {
    ...base,
    details: productDetails[slug] || null,
  }
}
