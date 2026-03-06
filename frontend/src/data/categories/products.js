import { smartfonyProducts } from "../products/smartfony"
import { laptopProducts } from "../products/laptops"
import { tvProducts } from "../products/tv"
import { gameProducts } from "../products/games"
import { headphoneProducts } from "../products/headphones"
import { applianceProducts } from "../products/appliances"
import { healthProducts } from "../products/health"
import { homeProducts } from "../products/home"

import { productDetails } from "@/data/productDetails"

/* ================= ALL PRODUCTS ================= */
export const allProducts = [
  ...smartfonyProducts,
  ...laptopProducts,
  ...tvProducts,
  ...gameProducts,
  ...headphoneProducts,
  ...applianceProducts,
  ...healthProducts,
  ...homeProducts,
].map(product => ({
  ...product,
  details: productDetails[product.slug] || null,
}))

/* ================= GET BY SLUG ================= */
export function getProductBySlug(slug) {
  return allProducts.find(p => p.slug === slug) || null
}
