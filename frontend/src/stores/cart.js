import { defineStore } from "pinia"

export const useCartStore = defineStore("cart", {
  // ======================
  // STATE
  // ======================
  state: () => ({
    items: [] // теперь храним полный объект товара + qty
  }),

  // ======================
  // GETTERS
  // ======================
  getters: {
    /** 🔥 Общее количество товаров (по qty) */
    count: (state) =>
      state.items.reduce((sum, item) => sum + item.qty, 0),

    /** Общая сумма */
    totalAmount: (state) =>
      state.items.reduce(
        (sum, item) => sum + Number(item.price || 0) * item.qty,
        0
      ),

    /** Проверка — есть ли товар в корзине */
    inCart: (state) => (id) =>
      state.items.some(item => item.id === id),
  },

  // ======================
  // ACTIONS
  // ======================
  actions: {

    /** Добавить товар */
    add(product) {
      if (!product?.id) return

      const existing = this.items.find(p => p.id === product.id)

      if (existing) {
        existing.qty += 1
      } else {
        this.items.push({
          ...product,                         // 🔥 сохраняем весь объект
          name: product.title ?? product.name ?? "Без названия",
          price: Number(product.price || 0),
          qty: 1,
        })
      }

      this.save()
    },

    /** Уменьшить количество */
    decrement(id) {
      const item = this.items.find(p => p.id === id)
      if (!item) return

      if (item.qty > 1) {
        item.qty -= 1
      } else {
        this.remove(id)
      }

      this.save()
    },

    /** Удалить товар */
    remove(id) {
      this.items = this.items.filter(p => p.id !== id)
      this.save()
    },

    /** Очистить корзину */
    clear() {
      this.items = []
      this.save()
    },

    /** Сохранить в localStorage */
    save() {
      localStorage.setItem("cart", JSON.stringify(this.items))
    },

    /** Загрузить при старте */
    load() {
      const stored = localStorage.getItem("cart")
      if (!stored) return

      try {
        this.items = JSON.parse(stored)
      } catch (e) {
        console.warn("Ошибка загрузки корзины", e)
        this.items = []
      }
    }
  }
})
