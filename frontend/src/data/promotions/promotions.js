export const promotions = [
  {
    slug: "tv-discounts",
    title: "Скидки на телевизоры",
    type: "discount",

    discountPercent: 15,

    categories: ["tv"],      // 🔥 ВАЖНО
    products: null,          // или null
  },

  {
    slug: "health-cashback",
    title: "Кешбэк на товары для здоровья",
    type: "cashback",

    cashbackPercent: 10,

    categories: ["health"],
  },

  {
    slug: "gaming-deals",
    title: "Выгодные игровые предложения",
    type: "special",

    label: "Выгодно",

    categories: ["games"],
  },
]
