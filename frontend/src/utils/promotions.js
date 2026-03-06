// src/utils/promotions.js

export const isPromotionActive = (promo) => {
  if (!promo?.endsAt) return true

  return new Date(promo.endsAt).getTime() > Date.now()
}