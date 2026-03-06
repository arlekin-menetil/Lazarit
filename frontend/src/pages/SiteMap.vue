<script setup>
import { ref } from "vue"

const openSection = ref(null)

const toggle = (key) => {
  openSection.value = openSection.value === key ? null : key
}

const sections = [
  {
    key: "innovation",
    title: "Центр инноваций",
    columns: [
      {
        title: "Направления",
        items: ["Центр инноваций", "Новинки", "Экосистемы"]
      }
    ]
  },
  {
    key: "phones",
    title: "Смартфоны и гаджеты",
    columns: [
      {
        title: "Смартфоны",
        items: ["iPhone", "Samsung Galaxy", "Huawei", "Аксессуары"]
      },
      {
        title: "Умные устройства",
        items: ["Смарт-часы", "Apple Watch", "Детские часы"]
      },
      {
        title: "Аудио",
        items: ["Наушники", "AirPods", "Marshall"]
      }
    ]
  },
  {
    key: "computers",
    title: "Компьютеры и ноутбуки",
    columns: [
      {
        title: "Компьютеры",
        items: ["Ноутбуки", "Игровые ПК", "Моноблоки"]
      },
      {
        title: "Периферия",
        items: ["Клавиатуры", "Мыши", "Мониторы"]
      }
    ]
  },
  {
    key: "tv",
    title: "Телевизоры и аудио",
    columns: [
      {
        title: "Телевизоры",
        items: ["OLED", "QLED", "Smart TV"]
      },
      {
        title: "Аудио",
        items: ["Саундбары", "Домашние кинотеатры"]
      }
    ]
  },
  {
    key: "home",
    title: "Бытовая техника",
    columns: [
      {
        title: "Крупная",
        items: ["Холодильники", "Стиральные машины", "Посудомоечные"]
      },
      {
        title: "Мелкая",
        items: ["Пылесосы", "Кофемашины", "Блендеры"]
      }
    ]
  },
  {
    key: "support",
    title: "Помощь и поддержка",
    columns: [
      {
        title: "Информация",
        items: [
          "Доставка",
          "Способы оплаты",
          "Обмен и возврат",
          "Гарантии",
          "Trade-In"
        ]
      },
      {
        title: "Документы",
        items: [
          "О персональных данных",
          "Конфиденциальность",
          "Публичный договор оферты"
        ]
      }
    ]
  }
]
</script>

<template>
  <section class="site-map">
    <h1 class="title">Карта сайта</h1>

    <div
      v-for="section in sections"
      :key="section.key"
      class="map-section"
      :class="{ open: openSection === section.key }"
    >
      <button class="section-head" @click="toggle(section.key)">
        <span class="section-title">{{ section.title }}</span>
        <span class="chevron" :class="{ open: openSection === section.key }"></span>
      </button>

      <div v-show="openSection === section.key" class="section-body">
        <div class="columns">
          <div v-for="col in section.columns" :key="col.title" class="column">
            <h4>{{ col.title }}</h4>
            <ul>
              <li v-for="item in col.items" :key="item">
                <a href="#" class="map-link">{{ item }}</a>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.site-map {
  max-width: 1280px;
  margin: 64px auto 100px;
  padding: 0 24px;
}

/* TITLE */
.title {
  font-size: 32px;
  font-weight: 700;
  margin-bottom: 40px;
  color: #0f172a;
}

/* SECTION CARD */
.map-section {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 22px;
  margin-bottom: 18px;
  overflow: hidden;
  transition: border-color .2s ease, box-shadow .2s ease;
}

.map-section.open {
  border-color: #3b82f6;
  box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
}

/* HEADER */
.section-head {
  width: 100%;
  padding: 22px 26px;
  background: transparent;
  border: none;
  color: #0f172a;
  font-size: 18px;
  font-weight: 600;
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: pointer;
}

/* CHEVRON */
.chevron {
  width: 10px;
  height: 10px;
  border-right: 2px solid #64748b;
  border-bottom: 2px solid #64748b;
  transform: rotate(45deg);
  transition: transform .25s ease, border-color .25s ease;
}

.chevron.open {
  transform: rotate(-135deg);
  border-color: #3b82f6;
}

/* BODY */
.section-body {
  padding: 28px 26px 30px;
  border-top: 1px solid #e2e8f0;
}

/* COLUMNS */
.columns {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 36px;
}

/* COLUMN */
.column h4 {
  font-size: 13px;
  font-weight: 600;
  color: #2563eb;
  margin-bottom: 14px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.column ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.column li {
  margin-bottom: 6px;
}

/* LINK + HOVER */
.map-link {
  display: inline-block;
  padding: 6px 8px;
  border-radius: 8px;
  color: #334155;
  font-size: 14px;
  text-decoration: none;
  transition: background .2s ease, color .2s ease, transform .2s ease;
}

.map-link:hover {
  background: rgba(37, 99, 235, 0.08);
  color: #2563eb;
  transform: translateX(4px);
}

/* DARK MODE */
:root.dark .title {
  color: #e5e7eb;
}

:root.dark .map-section {
  background: #0b1220;
  border-color: #1e293b;
}

:root.dark .section-head {
  color: #e5e7eb;
}

:root.dark .section-body {
  border-color: #1e293b;
}

:root.dark .map-link {
  color: #cbd5e1;
}

:root.dark .map-link:hover {
  background: rgba(96, 165, 250, 0.15);
  color: #60a5fa;
}

:root.dark .chevron {
  border-color: #94a3b8;
}

:root.dark .chevron.open {
  border-color: #60a5fa;
}
</style>
