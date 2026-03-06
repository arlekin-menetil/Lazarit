import { promotions } from "@/data/promotions.data"

/* =====================
   HELPERS
===================== */
const isPromotionActive = (promo) => {
  if (!promo?.endsAt) return true
  return new Date(promo.endsAt).getTime() > Date.now()
}

/* =====================
   LIST
===================== */
export const fetchPromotionsMock = async () => {
  return new Promise(resolve => {
    setTimeout(() => {
      resolve(
        promotions.filter(
          p => p.active && isPromotionActive(p)
        )
      )
    }, 200)
  })
}

/* =====================
   SINGLE
===================== */
export const fetchPromotionBySlugMock = async (slug) => {
  return new Promise(resolve => {
    setTimeout(() => {
      const promo = promotions.find(
        p =>
          p.slug === slug &&
          p.active &&
          isPromotionActive(p)
      )

      resolve(promo || null)
    }, 200)
  })
}