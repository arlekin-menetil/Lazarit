import { productDetails } from "@/data/productDetails"

const PLACEHOLDER = "/img/placeholder-product.png"

export const getImage = (product) => {
  if (!product) return PLACEHOLDER

  // 🔹 Нормализуем slug
  const rawSlug = product.slug
  if (!rawSlug) return PLACEHOLDER

  const slug = String(rawSlug).trim().toLowerCase()

  // 🔹 Пытаемся найти точное совпадение
  let details = productDetails[slug]

  // 🔹 Если нет — пробуем найти без учёта регистра
  if (!details) {
    const foundKey = Object.keys(productDetails).find(
      key => key.toLowerCase() === slug
    )

    if (foundKey) {
      details = productDetails[foundKey]
    }
  }

  if (details?.images?.length) {
    return details.images[0]
  }

  // 🔹 Если в product всё же есть image
  if (product.image) {
    return product.image
  }

  return PLACEHOLDER
}
