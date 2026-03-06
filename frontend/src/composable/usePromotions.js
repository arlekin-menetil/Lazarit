import { ref } from "vue"
import {
  fetchPromotions,
  fetchPromotionBySlug,
} from "@/api/promotions.api"

export function usePromotions() {
  const promotions = ref([])
  const promotion = ref(null)

  const loading = ref(false)
  const error = ref(null)

  let currentRequestId = 0

  /* =====================
     LIST
  ===================== */
  const loadPromotions = async () => {
    const requestId = ++currentRequestId
    loading.value = true
    error.value = null

    try {
      const data = await fetchPromotions()
      if (requestId !== currentRequestId) return
      promotions.value = Array.isArray(data) ? data : []
    } catch (e) {
      if (requestId !== currentRequestId) return
      error.value = e
    } finally {
      if (requestId === currentRequestId) {
        loading.value = false
      }
    }
  }

  /* =====================
     SINGLE
  ===================== */
  const loadPromotion = async (slug) => {
    if (!slug) return
    const requestId = ++currentRequestId

    loading.value = true
    error.value = null
    promotion.value = null

    try {
      const data = await fetchPromotionBySlug(slug)
      if (requestId !== currentRequestId) return
      promotion.value = data || null
    } catch (e) {
      if (requestId !== currentRequestId) return
      error.value = e
    } finally {
      if (requestId === currentRequestId) {
        loading.value = false
      }
    }
  }

  /* =====================
     PROMO HELPERS
  ===================== */
  const isPromotionApplicable = (product, promo) => {
    if (!product?.promotions || !promo?.type) return false
    return Boolean(product.promotions[promo.type])
  }

  const getPromoPrice = (product, promo) => {
    if (!isPromotionApplicable(product, promo)) {
      return product.price
    }

    const promoData = product.promotions[promo.type]

    if (promo.type === "discount") {
      return Math.round(
        product.price * (1 - promoData.percent / 100)
      )
    }

    return product.price
  }

  const getPromoMeta = (product, promo) => {
    if (!isPromotionApplicable(product, promo)) return null
    return {
      type: promo.type,
      ...product.promotions[promo.type],
    }
  }

  const reset = () => {
    promotions.value = []
    promotion.value = null
    error.value = null
    loading.value = false
  }

  return {
    promotions,
    promotion,
    loading,
    error,

    loadPromotions,
    loadPromotion,
    reset,

    // 🔥 promo logic
    isPromotionApplicable,
    getPromoPrice,
    getPromoMeta,
  }
}
