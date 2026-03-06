import { computed } from "vue"

export function useProductLogic(product) {

  const hasDiscount = computed(() =>
    !!product.promotions?.discount?.percent
  )

  const discountPercent = computed(() =>
    product.promotions?.discount?.percent || 0
  )

  const finalPrice = computed(() => {
    if (!hasDiscount.value) return product.price
    return Math.round(
      product.price - (product.price * discountPercent.value) / 100
    )
  })

  const hasCashback = computed(() =>
    !!product.promotions?.cashback?.percent
  )

  const cashbackPercent = computed(() =>
    product.promotions?.cashback?.percent || 0
  )

  const hasInstallment = computed(() =>
    !!product.promotions?.deal
  )

  const installmentMonths = computed(() =>
    product.promotions?.deal?.months || 0
  )

  return {
    hasDiscount,
    discountPercent,
    finalPrice,
    hasCashback,
    cashbackPercent,
    hasInstallment,
    installmentMonths
  }
}