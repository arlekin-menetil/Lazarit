import { defineStore } from 'pinia'

export const useUIStore = defineStore('ui', {
  state: () => ({
    isCatalogOpen: false,
  }),

  actions: {
    toggleCatalog() {
      this.isCatalogOpen = !this.isCatalogOpen
    },
    closeCatalog() {
      this.isCatalogOpen = false
    }
  }
})
