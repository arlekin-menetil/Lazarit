import axios from "@/api/axios"

export const addToCartAPI = (productId) =>
  axios.post(`/cart/add`, { productId })

export const removeFromCartAPI = (productId) =>
  axios.delete(`/cart/remove/${productId}`)
