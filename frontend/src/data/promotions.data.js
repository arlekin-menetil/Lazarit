/* =========================
   PROMOTIONS DATA
========================= */

export const promotions = [
  /* =====================
     HOT / ВЫГОДНЫЕ
  ===================== */
  {
    id: 1,
    slug: "mega-winter-sale",
    type: "hot",

    title: "Мега зимняя распродажа",
    subtitle: "Лучшие цены сезона",
    text: "Скидки до 50% на хиты продаж",
    description:
      "Ограниченное предложение на самые популярные модели техники.",

    badge: "HOT",
    discount: 50,

    endsAt: "2026-12-31T23:59:59",
    image: "/promotions/hot-winter.webp",

    conditions: [
      "Скидка применяется автоматически",
      "Количество товаров ограничено",
      "Не суммируется с другими акциями",
    ],

    products: [
      "samsung-qled-55-q80c",
      "lg-oled-c3-55",
      "sony-bravia-xr-x90l",
    ],

    active: true,
  },

  /* =====================
     DISCOUNT / СКИДКИ
  ===================== */
  {
    id: 2,
    slug: "winter-sale",
    type: "discount",

    title: "Зимняя распродажа",
    subtitle: "Скидки до 30%",
    text: "Снижение цен на популярную технику",
    description:
      "Телевизоры и аудиосистемы по сниженным ценам.",

    badge: "-30%",
    discount: 30,

    endsAt: "2026-09-30T23:59:59",
    image: "/promotions/discount.jpg",

    conditions: [
      "Скидка применяется автоматически",
      "Действует на выбранные товары",
    ],

    products: [
      "hisense-u7kq-55",
      "philips-ambilight-50",
      "kivi-android-tv-43",
    ],

    active: true,
  },

  {
    id: 3,
    slug: "tv-price-drop",
    type: "discount",

    title: "Падение цен на ТВ",
    subtitle: "Обнови телевизор выгодно",
    text: "Скидки на модели прошлых лет",
    description:
      "Снижение цен на телевизоры прошлых коллекций.",

    badge: "-25%",
    discount: 25,

    endsAt: "2026-06-30T23:59:59",
    image: "/promotions/tv-sale.jpg",

    conditions: [
      "Ограниченное количество",
      "Только выбранные модели",
    ],

    products: [
      "sharp-aquos-50",
      "panasonic-tx-55lx800",
    ],

    active: true,
  },

  /* =====================
     CASHBACK / КЕШБЭК
  ===================== */
  {
    id: 4,
    slug: "double-cashback",
    type: "cashback",

    title: "Двойной кешбэк",
    subtitle: "Больше бонусов за покупку",
    text: "Получайте двойной кешбэк бонусами",
    description:
      "Кешбэк начисляется бонусами и доступен для следующих покупок.",

    badge: "2× CB",

    endsAt: "2026-08-31T23:59:59",
    image: "/promotions/cashback.jpg",

    conditions: [
      "Кешбэк начисляется бонусами",
      "Срок действия бонусов — 30 дней",
      "Не суммируется с другими акциями",
    ],

    products: [
      "denon-avr-x1700h",
      "jbl-bar-500",
    ],

    active: true,
  },

  {
    id: 5,
    slug: "new-year-cashback",
    type: "cashback",

    title: "Новогодний кешбэк",
    subtitle: "Праздничные бонусы",
    text: "До 15% кешбэка на технику",
    description:
      "Получайте бонусы за покупки в новогодний период.",

    badge: "15% CB",

    endsAt: "2027-01-31T23:59:59",
    image: "/promotions/newyear-cashback.jpg",

    conditions: [
      "Кешбэк начисляется в течение 24 часов",
      "Максимальный кешбэк ограничен",
    ],

    products: [
      "samsung-galaxy-s24",
      "iphone-15-pro",
    ],

    active: true,
  },

  {
    id: 6,
    slug: "weekend-cashback",
    type: "cashback",

    title: "Кешбэк выходного дня",
    subtitle: "Покупай в выходные выгоднее",
    text: "Дополнительный кешбэк 10%",
    description:
      "Специальный кешбэк на покупки в выходные.",

    badge: "10% CB",

    endsAt: "2026-12-31T23:59:59",
    image: "/promotions/weekend-cashback.jpg",

    conditions: [
      "Только в субботу и воскресенье",
      "Кешбэк начисляется бонусами",
    ],

    products: [
      "lg-sn5-soundbar",
      "hisense-soundbar-hs214",
    ],

    active: true,
  },

  {
    id: 7,
    slug: "mobile-app-cashback",
    type: "cashback",

    title: "Кешбэк в приложении",
    subtitle: "Покупай через приложение",
    text: "До 20% кешбэка при заказе с телефона",
    description:
      "Повышенный кешбэк при оформлении заказа через мобильное приложение.",

    badge: "20% CB",

    endsAt: "2026-11-30T23:59:59",
    image: "/promotions/app-cashback.webp",

    conditions: [
      "Только заказы через приложение",
      "Кешбэк начисляется бонусами",
    ],

    products: [
      "iphone-15-pro",
      "samsung-galaxy-watch-6",
    ],

    active: true,
  },
]
