import { airpodsPro2Reviews } from "./airpods-pro-2"

export const productReviews = {
  "airpods-pro-2": airpodsPro2Reviews,
}

/* ===== GET ===== */
export function getReviewsBySlug(slug) {
  return productReviews[slug] || []
}

export function getRatingStats(slug) {
  const reviews = getReviewsBySlug(slug)

  if (!reviews.length) {
    return { rating: 0, count: 0 }
  }

  const total = reviews.reduce((sum, r) => sum + r.rating, 0)

  return {
    rating: +(total / reviews.length).toFixed(1),
    count: reviews.length,
  }
}

/* ===== ADD ===== */
export function addReview(slug, review) {
  if (!productReviews[slug]) {
    productReviews[slug] = []
  }

  productReviews[slug].unshift({
    id: Date.now(),
    date: "Только что",
    ...review,
  })
}
