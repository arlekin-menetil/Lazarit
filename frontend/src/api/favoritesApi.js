import axios from "@/api/axios"

export const addToFavoritesAPI = (productId) =>
  axios.post(`/favorites/add`, { productId })

export const removeFromFavoritesAPI = (productId) =>
  axios.delete(`/favorites/remove/${productId}`)
