export function useGiftIdeas() {
  /* ======================
     HERO
  ====================== */
  const hero = {
    title: "Идеи для подарков",
    description:
      "Подборка техники и электроники для близких, друзей и коллег — легко выбрать и приятно подарить.",
    stats: [
      { value: "500+", label: "идей подарков" },
      { value: "8", label: "категорий" },
      { value: "Любой бюджет", label: "от 50 000 сум" },
    ],
  }

  /* ======================
     GIFT CARD PROMO
  ====================== */
  const giftCardPromo = {
    title: "Подарочные карты Lazarit",
    description:
      "Лучший подарок — свобода выбора. Электроника и техника на любой вкус и бюджет.",
    buttonText: "Купить подарочную карту",
  }

  /* ======================
     CATEGORIES
  ====================== */
  const giftCategories = [
    { title: "Геймерам", image: "/images/giftideals/gamers.jpg" },
    { title: "Семье и друзьям", image: "/images/giftideals/family.avif" },
    { title: "Партнёрам и коллегам", image: "/images/giftideals/office.jpg" },
    { title: "Путешественникам", image: "/images/giftideals/travel.jpg" },
    { title: "Эстетам", image: "/images/giftideals/design.jpg" },
    { title: "Спортсменам", image: "/images/giftideals/sport.jpg" },
    { title: "Гурманам", image: "/images/giftideals/food.webp" },
    { title: "Фанатам бьюти", image: "/images/giftideals/beauty.jpg" },
  ]

  /* ======================
     BUDGET
  ====================== */
  const budgetOptions = [
    { label: "Все", value: "all" },
    { label: "До 1 000 000 сум", value: "1m" },
    { label: "До 3 000 000 сум", value: "3m" },
    { label: "До 5 000 000 сум", value: "5m" },
    { label: "До 10 000 000 сум", value: "10m" },
  ]

  /* ======================
     PRODUCTS
  ====================== */
  const giftProducts = [
    {
      title: "Sony WH-1000XM5",
      image: "/images/products/sony-xm5.png",
      price: 3499000,
      oldPrice: 3999000,
      badge: "sale",
    },
    {
      title: "Apple Watch Series 9",
      image: "/images/products/apple-watch.png",
      price: 4299000,
      badge: "new",
    },
    {
      title: "PlayStation 5",
      image: "/images/products/ps5.png",
      price: 5499000,
      badge: "hit",
    },
    {
      title: "Dyson Supersonic",
      image: "/images/products/dyson.png",
      price: 4599000,
    },
  ]

  /* ======================
     APP PROMO
  ====================== */
  const appPromo = {
    title: "Lazarit — всегда под рукой",
    description:
      "Скачайте приложение и выбирайте подарки быстрее. Удобный заказ и эксклюзивные предложения.",
    qr: "/images/app/qr.png",
    appstore: "https://apple.com",
    googleplay: "https://play.google.com",
    phonesImage: "/images/app/phones.png",
  }

  return {
    hero,
    giftCardPromo,
    giftCategories,
    budgetOptions,
    giftProducts,
    appPromo,
  }
}