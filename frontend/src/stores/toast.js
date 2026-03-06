import { defineStore } from "pinia"

export const useToastStore = defineStore("toast", {
  state: () => ({
    message: "",
    visible: false
  }),

  actions: {
    show(msg) {
      this.message = msg
      this.visible = true

      setTimeout(() => {
        this.visible = false
      }, 1500)
    }
  }
})
