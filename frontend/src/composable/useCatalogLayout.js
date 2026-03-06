import { ref, watch } from "vue"
import { useRoute } from "vue-router"
import { catalogLayoutMock } from "@/mocks/catalogLayout.mock"
import { brandsByCategory } from "@/data/brands/brands" // 👈 ВАЖНО

export function useCatalogLayout() {
  const route = useRoute()

  const category = ref(null)
  const loading = ref(false)
  const error = ref(null)

  const loadCategory = () => {
    loading.value = true
    error.value = null

    try {
      const slug = route.params.category

      if (!slug) {
        category.value = null
        error.value = "Категория не указана"
        return
      }

      const baseCategory = catalogLayoutMock[slug]

      if (!baseCategory) {
        category.value = null
        error.value = "Категория не найдена"
        return
      }

      // 🔥 ГЛАВНОЕ МЕСТО
      category.value = {
        ...baseCategory,
        brands: brandsByCategory[slug] || []
      }

    } catch (e) {
      console.error(e)
      error.value = "Ошибка загрузки данных"
    } finally {
      loading.value = false
    }
  }

  watch(
    () => route.params.category,
    loadCategory,
    { immediate: true }
  )

  return {
    category,
    loading,
    error
  }
}
