// src/utils/date.js

/**
 * Форматирует дату в человекочитаемый вид
 * Пример: "2026-01-10" → "10 января 2026"
 */
export const formatDate = (date) => {
  if (!date) return ""

  const d = new Date(date)
  if (Number.isNaN(d.getTime())) return ""

  return d.toLocaleDateString("ru-RU", {
    day: "numeric",
    month: "long",
    year: "numeric",
  })
}

/**
 * Возвращает, сколько времени осталось до даты
 * Используется для таймера акции
 */
export const getTimeLeft = (date) => {
  if (!date) return null

  const diff = new Date(date).getTime() - Date.now()
  if (diff <= 0) {
    return { d: 0, h: 0, m: 0, expired: true }
  }

  return {
    d: Math.floor(diff / 86400000),
    h: Math.floor((diff / 3600000) % 24),
    m: Math.floor((diff / 60000) % 60),
    expired: false,
  }
}

/**
 * Проверка: заканчивается ли акция сегодня
 */
export const isEndingToday = (date) => {
  if (!date) return false

  const today = new Date()
  const end = new Date(date)

  return (
    today.getFullYear() === end.getFullYear() &&
    today.getMonth() === end.getMonth() &&
    today.getDate() === end.getDate()
  )
}