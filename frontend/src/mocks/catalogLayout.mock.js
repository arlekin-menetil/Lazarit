// src/data/catalog/catalogLayoutMock.js
export const catalogLayoutMock = {
  smartfony: {
    slug: "smartfony",
    title: "Смартфоны и гаджеты",
    description: "Выберите направление",
    components: [
      { title: "Смартфоны", slug: "smartfony" },
      { title: "Смарт-часы", slug: "smart-watch" },
      { title: "Аудио", slug: "audio" },
      { title: "Защитные аксессуары", slug: "protective" },
      { title: "Зарядка и питание", slug: "charging" },
      { title: "Power Bank", slug: "power-banks" },
      { title: "Автомобильные аксессуары", slug: "car" },
      { title: "Носители памяти", slug: "storage" },
      { title: "Фото и видео", slug: "photo-video" },
      { title: "Полезные мелочи", slug: "useful" }
    ]
  },

  laptops: {
    slug: "laptops",
    title: "Ноутбуки и компьютеры",
    description: "Для работы, учёбы и игр",
    components: [
      { title: "Ноутбуки", slug: "laptops" },
      { title: "Настольные ПК", slug: "desktop-pc" },
      { title: "Мониторы", slug: "monitors" },
      { title: "Периферия", slug: "peripherals" },
      { title: "Аудио и видео", slug: "audio-video" },
      { title: "Хранение данных", slug: "storage" },
      { title: "Питание и кабели", slug: "power-cables" },
      { title: "Сеть и подключение", slug: "network" },
      { title: "Игры и аксессуары", slug: "gaming-accessories" },
      { title: "Комфорт и рабочее место", slug: "workspace" },
      { title: "Уход и защита", slug: "care-protection" }
    ]
  },

  tv: {
    slug: "tv",
    title: "Телевизоры и Hi-Fi",
    description: "Изображение, звук и развлечения",
    components: [
      { title: "Телевизоры Smart TV", slug: "tv" },
      { title: "Проекторы", slug: "projectors" },
      { title: "Крепления для ТВ", slug: "tv-mounts" },
      { title: "Аксессуары для ТВ", slug: "tv-accessories" },
      { title: "Антенны и приёмники", slug: "tv-receivers" },
      { title: "Саундбары", slug: "soundbars" },
      { title: "Домашние кинотеатры", slug: "home-theater" },
      { title: "Акустика Hi-Fi", slug: "speakers-hifi" },
      { title: "AV-ресиверы", slug: "av-receivers" },
      { title: "Сабвуферы", slug: "subwoofers" },
      { title: "Аудио-видео кабели", slug: "audio-video-cables" },
      { title: "Медиаплееры", slug: "media-players" },
      { title: "Портативная акустика", slug: "portable-audio" },
      { title: "Hi-Fi компоненты", slug: "hifi-components" }
    ]
  },

  games: {
    slug: "games",
    title: "Игры и приставки",
    description: "Консоли, аксессуары и игры",
    components: [
      { title: "Игровые приставки", slug: "consoles" },
      { title: "Ретро-приставки", slug: "retro-consoles" },
      { title: "Игры и подписки", slug: "games-subscriptions" },
      { title: "Геймпады и контроллеры", slug: "controllers" },
      { title: "Зарядки и док-станции", slug: "controller-chargers" },
      { title: "Аксессуары для приставок", slug: "console-accessories" },
      { title: "Кабели и подключение", slug: "gaming-cables" },
      { title: "VR и виртуальная реальность", slug: "vr" },
      { title: "Игровые гарнитуры", slug: "gaming-headsets" },
      { title: "Игровые рули", slug: "racing-wheels" },
      { title: "Игровые кресла", slug: "gaming-furniture" }
    ]
  },

  headphones: {
    slug: "headphones",
    title: "Наушники",
    description: "Для музыки, работы и игр",
    components: [
      { title: "Вкладыши (In-Ear)", slug: "in-ear" },
      { title: "Накладные (On-Ear)", slug: "on-ear" },
      { title: "Полноразмерные (Over-Ear)", slug: "over-ear" },
      { title: "Проводные", slug: "wired" },
      { title: "Bluetooth", slug: "bluetooth" },
      { title: "TWS", slug: "tws" },
      { title: "Игровые", slug: "gaming" },
      { title: "С микрофоном", slug: "with-mic" },
      { title: "Спортивные", slug: "sport" },
      { title: "ANC", slug: "anc" },
      { title: "Студийные", slug: "studio" }
    ]
  },

  appliances: {
    slug: "appliances",
    title: "Бытовая техника",
    description: "Для дома и кухни",
    components: [
      { title: "Холодильники", slug: "fridges" },
      { title: "Стиральные машины", slug: "washers" },
      { title: "Посудомоечные машины", slug: "dishwashers" },
      { title: "Плиты и духовки", slug: "cookers-ovens" },
      { title: "Микроволновки", slug: "microwaves" },
      { title: "Кофемашины", slug: "coffee" },
      { title: "Электрочайники", slug: "kettles" },
      { title: "Пылесосы", slug: "vacuum" },
      { title: "Утюги и отпариватели", slug: "irons-steamers" },
      { title: "Кондиционеры", slug: "air-conditioners" }
    ]
  },

  health: {
    slug: "health",
    title: "Красота и здоровье",
    description: "Уход за собой",
    components: [
      { title: "Фены и стайлеры", slug: "hair-styling" },
      { title: "Триммеры и машинки", slug: "haircut-tools" },
      { title: "Электробритвы", slug: "shavers" },
      { title: "Эпиляторы", slug: "epilators" },
      { title: "Уход за лицом", slug: "skin-care-devices" },
      { title: "Массажёры", slug: "body-massagers" },
      { title: "Электронные весы", slug: "scales" }
    ]
  },

  home: {
    slug: "home",
    title: "Умный дом",
    description: "Комфорт и автоматизация",
    components: [
      { title: "IP-камеры", slug: "cameras" },
      { title: "Сигнализация", slug: "alarms" },
      { title: "Датчики безопасности", slug: "security-sensors" },
      { title: "Умное освещение", slug: "smart-lighting" },
      { title: "Умные розетки", slug: "smart-power" },
      { title: "Климат-контроль", slug: "thermostats" },
      { title: "Хабы умного дома", slug: "smart-hubs" }
    ]
  }
}
