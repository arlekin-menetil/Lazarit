export const CURRENCY = {
  code: "UZS",
  locale: "uz-UZ",
}

export function formatCurrency(value) {
  const number = Number(value || 0)

  return new Intl.NumberFormat(CURRENCY.locale, {
    style: "currency",
    currency: CURRENCY.code,
    minimumFractionDigits: 0,
  }).format(number)
}
