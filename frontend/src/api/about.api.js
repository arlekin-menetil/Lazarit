import api from "./axios"

/**
 * Получить всю страницу "О компании"
 */
export const getAboutPage = async () => {
  const { data } = await api.get("/about")
  return data
}

/**
 * Обновить данные (для админки)
 */
export const updateAboutPage = async (payload) => {
  const { data } = await api.put("/about", payload)
  return data
}
