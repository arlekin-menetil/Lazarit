import { defineStore } from "pinia"

export const useFavoritesStore = defineStore("favorites", {
  // ======================
  // STATE
  // ======================
  state: () => ({
    favorites: [] // массив объектов товаров
  }),

  // ======================
  // GETTERS
  // ======================
  getters: {
    /** Проверка: в избранном ли товар */
    isFavorite: (state) => (id) =>
      state.favorites.some(item => item.id === id),

    /** Количество избранных */
    count: (state) => state.favorites.length,

    /** Отсортированные (новые сверху) */
    sortedFavorites: (state) =>
      [...state.favorites].sort((a, b) => b.addedAt - a.addedAt),
  },

  // ======================
  // ACTIONS
  // ======================
  actions: {
    /** Добавить / убрать из избранного */
    toggle(product) {
      const exists = this.favorites.some(p => p.id === product.id)

      if (exists) {
        this.favorites = this.favorites.filter(p => p.id !== product.id)
      } else {
        this.favorites.push({
          ...product,
          addedAt: Date.now(),
        })
      }

      this.save()
    },

    /** Принудительно добавить */
    add(product) {
      if (!this.isFavorite(product.id)) {
        this.favorites.push({
          ...product,
          addedAt: Date.now(),
        })
        this.save()
      }
    },

    /** Удалить один */
    remove(id) {
      this.favorites = this.favorites.filter(p => p.id !== id)
      this.save()
    },

    /** 🔥 Удалить ВСЁ избранное */
    clear() {
      if (!this.favorites.length) return
      this.favorites = []
      this.save()
    },

    // ======================
    // PERSISTENCE
    // ======================
    /** Сохранить в localStorage */
    save() {
      localStorage.setItem(
        "favorites",
        JSON.stringify(this.favorites)
      )
    },

    /** Загрузить при старте приложения */
    load() {
      const stored = localStorage.getItem("favorites")

      if (!stored) return

      try {
        const parsed = JSON.parse(stored)
        this.favorites = Array.isArray(parsed) ? parsed : []
      } catch (e) {
        console.warn("Ошибка чтения избранного", e)
        this.favorites = []
      }
    }
  }
})