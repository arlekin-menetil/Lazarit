import axios from "axios"
import {
  fetchPromotionsMock,
  fetchPromotionBySlugMock,
} from "@/mocks/promotions.mock"

/* =====================
   CONFIG
===================== */
const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000/api",
})

const USE_MOCK = import.meta.env.VITE_USE_MOCK === "true"

console.log("🔥 promotions.api loaded")
console.log("🔥 VITE_USE_MOCK =", import.meta.env.VITE_USE_MOCK)

/* =====================
   LIST
===================== */
export const fetchPromotions = async () => {
  console.log("👉 fetchPromotions CALLED")

  if (USE_MOCK) {
    console.log("✅ USING MOCK PROMOTIONS")
    return fetchPromotionsMock()
  }

  console.log("⚠️ USING REAL API")
  const { data } = await API.get("/promotions")
  return data
}

/* =====================
   SINGLE
===================== */
export const fetchPromotionBySlug = async (slug) => {
  console.log("👉 fetchPromotionBySlug CALLED:", slug)

  if (USE_MOCK) {
    console.log("✅ USING MOCK PROMOTION")
    return fetchPromotionBySlugMock(slug)
  }

  console.log("⚠️ USING REAL API")
  const { data } = await API.get(`/promotions/${slug}`)
  return data
}