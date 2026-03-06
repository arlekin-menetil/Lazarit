<script setup>
import { ref } from "vue"
import { MapPin, Phone } from "lucide-vue-next"
import FeedbackModal from "@/components/feedback/FeedbackModal.vue"

/* ================= UI STATE ================= */
const popupOpen = ref(false)
const togglePopup = () => (popupOpen.value = !popupOpen.value)

const showFeedback = ref(false)

/* ================= SUBSCRIBE ================= */
const subscribeEmail = ref("")

const subscribe = () => {
  if (!subscribeEmail.value) return

  const subject = encodeURIComponent("Подписка на рассылку Lazarit")
  const body = encodeURIComponent(
    `Здравствуйте!\n\nПрошу подписать меня на рассылку.\n\nEmail: ${subscribeEmail.value}`
  )

  window.location.href =
    `mailto:gofner696@gmail.com?subject=${subject}&body=${body}`

  subscribeEmail.value = ""
}

/* ================= SOCIAL ICONS ================= */
/* ❗ без width / height — размер контролируется CSS */
const icons = {
  telegram: `
    <svg viewBox="0 0 24 24" fill="currentColor">
      <path d="M21.6 3.2 2.6 9.1c-.9.3-.9 1.1-.2 1.4l4.3 1.7 1.8 5.6c.3.9 1.1.9 1.7.5l2.8-1.9 3 2.3c.7.6 1.6.2 1.8-.6l3.2-15.5c.2-.8-.5-1.4-1.2-1.1z"/>
    </svg>
  `,
  facebook: `
    <svg viewBox="0 0 24 24" fill="currentColor">
      <path d="M22 12a10 10 0 1 0-11.5 9.9v-7h-2v-3h2v-2.3c0-2 1.2-3.1 3-3.1.9 0 1.8.1 1.8.1v2h-1c-1 0-1.3.6-1.3 1.2V12h2.5l-.4 3h-2v7A10 10 0 0 0 22 12"/>
    </svg>
  `,
  instagram: `
    <svg viewBox="0 0 24 24" fill="currentColor">
      <path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm5 5.5a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM18.5 6.3a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/>
    </svg>
  `
}

/* ================= SOCIALS CONFIG ================= */
const socials = [
  {
    name: "Telegram",
    href: "https://t.me/your_channel",
    icon: icons.telegram,
    class: "telegram"
  },
  {
    name: "Facebook",
    href: "https://facebook.com/your_page",
    icon: icons.facebook,
    class: "facebook"
  },
  {
    name: "Instagram",
    href: "https://instagram.com/your_page",
    icon: icons.instagram,
    class: "instagram"
  }
]
</script>

<template>
  <footer class="footer-wrapper text-white select-none">

    <!-- Градиент -->
    <div class="footer-gradient"></div>

    <!-- Верхняя часть -->
    <div
      class="
        mx-auto w-full px-4 py-10
        flex items-start justify-between gap-6
        xl:max-w-[calc(100%-160px)]
      "
    >
      <!-- Левый блок с POPUP -->
      <div class="max-w-xl popup-anchor">
        <p class="text-gray-200 text-lg font-medium leading-relaxed">
          Интернет-магазин бытовой техники и электроники.
        </p>

        <p class="text-gray-400 mt-2 leading-relaxed">
          Мы предоставляем товары премиального качества и сервис мирового уровня.
        </p>

        <!-- КНОПКА -->
        <button @click="togglePopup" class="show-more-btn mt-5">
          <span>{{ popupOpen ? "Скрыть ▲" : "Показать полностью ▼" }}</span>
        </button>

        <!-- POPUP -->
        <transition name="popup">
          <div v-if="popupOpen" class="popup-panel">
            <button class="popup-close" @click="togglePopup">✕</button>

            <h3 class="popup-title">О компании</h3>

            <div class="popup-scroll">
              <p>
                Наша команда работает более 30 лет, предлагая лучшие решения,
                которые делают жизнь комфортнее и технологичнее.
              </p>
              <br />
              <p>
                Мы постоянно совершенствуем сервис, улучшаем качество товара
                и расширяем ассортимент, чтобы каждый клиент
                мог найти именно то, что ему нужно.
              </p>
            </div>
          </div>
        </transition>
      </div>

      <!-- Логотип -->
      <img src="/logo/logo.png" alt="logo" class="footer-logo" />
    </div>

    <!-- Футер-секции -->
    <div
      class="
        mx-auto w-full px-4 py-10
        grid footer-grid gap-14
        xl:max-w-[calc(100%-160px)]
      "
    >
      <!-- Контакты -->
      <div class="col">
        <h3 class="column-title">Контакты</h3>
<div class="contact-item">
  <MapPin class="contact-icon" />
  <div class="contact-text">
    <span>г. Ташкент, Юнусабадский район</span>
    <span>ул. Амира Темура, д. 45</span>
    <span class="contact-muted">офис 12</span>
  </div>
</div>

<div class="contact-item mt-2">
  <Phone class="contact-icon" />
  <a href="tel:+998777091933" class="phone-link">
    +998 77 709 19 33
  </a>
</div>

        <button
  class="feedback-btn mt-3"
  @click="showFeedback = true"
>
  Обратная связь
</button>

<FeedbackModal v-model:open="showFeedback" />
      </div>

      <!-- Остальные блоки -->
      <div class="col">
        <h3 class="column-title">Компания</h3>
        <ul class="column-list">
          <li><router-link to="/about">О нас</router-link></li>
          <li><router-link :to="{ path: '/about', query: { tab: 'contacts' } }">Контакты </router-link></li>
          <li><router-link to="/stores">Магазины</router-link></li>
          <li><router-link to="/business">Для бизнеса</router-link></li>
        </ul>
      </div>

      <div class="col">
        <h3 class="column-title">Помощь и поддержка</h3>
        <ul class="column-list">
          <li><router-link to="/delivery">Доставка</router-link></li>
          <li><router-link to="/payment">Оплата</router-link></li>
          <li><router-link to="/returns">Обмен и возврат</router-link></li>
          <li><router-link to="/garantee">Гарантии</router-link></li>
          <li><router-link to="/tradein">Trade-in</router-link></li>
          <li><router-link to="/privacy">Конфиденциальность</router-link></li>
        </ul>
      </div>

      <div class="col">
        <h3 class="column-title">Ваши привилегии</h3>
        <ul class="column-list">
          <li><router-link to="/promotions">Акции</router-link></li>
          <li><router-link to="/bonuses">Бонусная программа</router-link></li>
          <li><router-link to="/vipservice">VIP сервис</router-link></li>
          <li><router-link to="/giftcard">Подарочные карты</router-link></li>
        </ul>
      </div>

      <div class="col">
        <h3 class="column-title">Информация</h3>
        <ul class="column-list">
          <li><router-link to="/stores">Самовывоз</router-link></li>
          <li><router-link to="/credit">Рассрочка и кредит</router-link></li>
          <li><router-link to="/personaldata">О персональных данных</router-link></li>
          <li><router-link to="/publicoffer">Договор оферты</router-link></li>
          <li><router-link to="/sitemap">Карта сайта</router-link></li>
        </ul>
      </div>
    </div>

    <!-- Подписка -->
 <div
  class="
    mx-auto w-full px-4 mb-10
    xl:max-w-[calc(100%-160px)]
  "
>
  <div class="subscribe-box subscribe-vertical">
    <!-- ТЕКСТ -->
    <div class="subscribe-head">
      <p class="text-white text-lg font-medium">
        Подпишитесь на рассылку
      </p>
      <p class="text-gray-400 text-sm">
        И будьте в курсе лучших предложений
      </p>
    </div>

    <!-- СОЦСЕТИ -->
    <div class="social-row subscribe-socials">
      <a
        v-for="item in socials"
        :key="item.name"
        :href="item.href"
        target="_blank"
        rel="noopener noreferrer"
        class="social-btn"
        :class="item.class"
        v-html="item.icon"
        :aria-label="item.name"
      />
    </div>

    <!-- EMAIL -->
    <form
      class="subscribe-fields"
      @submit.prevent="subscribe"
    >
      <input
        v-model="subscribeEmail"
        type="email"
        placeholder="Ваш email"
        class="subscribe-input"
        required
      />
      <button type="submit" class="subscribe-btn">
        Подписаться
      </button>
    </form>
  </div>
</div>

    <!-- Нижняя строка -->
    <div class="footer-bottom">
      <p>© 2025 Lazarit</p>
    </div>

  </footer>
</template>

<style scoped>
/* ================= ОСНОВА ================= */
.footer-wrapper {
  background: #ffffff;
  color: #0f172a;
}

:root.dark .footer-wrapper {
  background: #0b1620;
  color: #e6eef9;
}

.footer-gradient {
  height: 4px;
  width: 100%;
  background: linear-gradient(90deg, #0ea5e9, #00e0ff 40%, #0ea5e9);
}

/* ================= ЛОГОТИП ================= */
.footer-logo {
  height: 200px;
  object-fit: contain;
}

@media (max-width: 1024px) {
  .footer-logo {
    height: 150px;
  }
}

@media (max-width: 640px) {
  .footer-logo {
    height: 100px;
    margin-top: 20px;
  }
}

/* ================= ТЕКСТ (ФИКС СВЕТЛОЙ ТЕМЫ) ================= */
.footer-wrapper p {
  color: #334155;
}

:root.dark .footer-wrapper p {
  color: #cbd5e1;
}

/* ================= КНОПКА "ПОКАЗАТЬ ПОЛНОСТЬЮ" ================= */
.show-more-btn {
  background: linear-gradient(180deg,#2563eb,#1e40af);
  padding: 12px 18px;
  border-radius: 10px;
  font-weight: 700;
  border: none;
  cursor: pointer;
  color: white;
  transition: all .38s cubic-bezier(.16,.84,.36,1);
}

.show-more-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 25px rgba(37,99,235,.28);
}

/* ================= POPUP ================= */
.popup-anchor {
  position: relative;
  max-width: 100%;
}

.popup-panel {
  position: absolute;
  top: 115%;
  left: 0;
  width: 560px;
  max-width: 95vw;
  background: #f8fafc;
  color: #0f172a;
  border-radius: 14px;
  padding: 22px 26px;
  box-shadow: 0 20px 50px rgba(0,0,0,0.15);
  border: 1px solid #e5e7eb;
  z-index: 50;
}

:root.dark .popup-panel {
  background: #0f2430;
  color: #e6eef9;
  border: 1px solid rgba(255,255,255,0.05);
}

.popup-close {
  position: absolute;
  right: 12px;
  top: 10px;
  background: transparent;
  color: inherit;
  border: none;
  cursor: pointer;
  font-size: 18px;
}

.popup-title {
  font-size: 18px;
  font-weight: 800;
  margin-bottom: 10px;
}

.popup-scroll {
  max-height: 220px;
  overflow-y: auto;
}

/* ================= GRID ================= */
.footer-grid {
  display: grid;
  grid-template-columns: 1.2fr 0.95fr 1.05fr 1fr 1fr;
}

@media (max-width: 1024px) {
  .footer-grid {
    grid-template-columns: 1fr 1fr 1fr;
    gap: 40px;
  }
}

@media (max-width: 640px) {
  .footer-grid {
    grid-template-columns: 1fr;
    gap: 32px;
  }
}

/* ================= СПИСКИ + ССЫЛКИ (ГЛАВНЫЙ ФИКС) ================= */
.column-title {
  font-weight: 700;
  font-size: 15px;
  margin-bottom: 10px;
}

.column-list li {
  color: #475569;
  margin-bottom: 8px;
  cursor: pointer;
  transition: color .25s;
}

/* router-link наследует цвет li */
.column-list a {
  color: inherit;
  text-decoration: none;
  transition: color .25s;
}

.column-list li:hover,
.column-list a:hover {
  color: #2563eb;
}

:root.dark .column-list li {
  color: #cbd5e1;
}

:root.dark .column-list li:hover,
:root.dark .column-list a:hover {
  color: #60a5fa;
}

/* ================= КОНТАКТЫ ================= */
.phone-link {
  display: inline-block;
  margin-top: 6px;
  font-weight: 700;
  color: #2563eb;
  transition: color .25s;
}

.phone-link:hover {
  color: #1e40af;
}

:root.dark .phone-link {
  color: #60a5fa;
}

:root.dark .phone-link:hover {
  color: #8cc7ff;
}

/* ================= ОБРАТНАЯ СВЯЗЬ ================= */
.feedback-btn {
  background: #06b6d4;
  padding: 8px 14px;
  border-radius: 10px;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: all .3s ease;
  color: white;
}

.feedback-btn:hover {
  background: #0ed4f1;
  transform: translateY(-2px);
}

/* ================= СОЦСЕТИ ================= */
.social-row {
  display: flex;
  gap: 12px;
}

.social-btn {
  width: 46px;
  height: 46px;
  border-radius: 50%;
  background: #e5e7eb;
  color: #0f172a;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all .3s ease;
}
.social-btn svg {
  width: 26px;
  height: 26px;
}

/* SVG внутри v-html */
.social-btn :deep(svg) {
  width: 24px;
  height: 24px;
}

:root.dark .social-btn {
  background: #0f1720;
  color: #e6eef9;
}

/* ================= ПОДПИСКА ================= */
.subscribe-box {
  background: #f1f5f9;
  padding: 20px;
  border-radius: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
}

:root.dark .subscribe-box {
  background: #0f1720;
}

.subscribe-box p {
  color: #020617;
}

.subscribe-box p.text-sm {
  color: #475569;
}

:root.dark .subscribe-box p {
  color: #e6eef9;
}

:root.dark .subscribe-box p.text-sm {
  color: #94a3b8;
}

.subscribe-fields {
  display: flex;
  gap: 10px;
}

.subscribe-input {
  background: white;
  padding: 10px 14px;
  border-radius: 10px;
  border: 1px solid #cbd5e1;
  color: #0f172a;
  width: 260px;
}

.subscribe-input:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37,99,235,.15);
}

:root.dark .subscribe-input {
  background: #07111a;
  color: #e6eef9;
  border: 1px solid rgba(255,255,255,0.08);
}

.subscribe-btn {
  background: linear-gradient(180deg,#2563eb,#1e40af);
  padding: 10px 18px;
  border-radius: 10px;
  border: none;
  cursor: pointer;
  color: white;
  transition: all .3s ease;
}

.subscribe-btn:hover {
  transform: translateY(-2px);
}

/* ================= SOCIAL COLORS ================= */
.social-btn.telegram:hover {
  background: #229ED9;
}

.social-btn.facebook:hover {
  background: #1877F2;
}

/* ================= INSTAGRAM FIX ================= */
.social-btn {
  position: relative;
  overflow: hidden;
  transition: transform .3s ease, color .3s ease;
}

/* псевдо-слой для Instagram */
.social-btn.instagram::before {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(
    circle at 30% 110%,
    #fdf497 0%,
    #fd5949 45%,
    #d6249f 60%,
    #285AEB 90%
  );
  opacity: 0;
  transition: opacity .35s ease;
  z-index: 0;
}

/* SVG поверх градиента */
.social-btn :deep(svg) {
  position: relative;
  z-index: 1;
}

/* hover */
.social-btn.instagram:hover::before {
  opacity: 1;
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .feedback-btn {
    width: 46px;
    height: 46px;
    padding: 0;
    border-radius: 50%;
    font-size: 0;
  }

  .feedback-btn::before {
    content: "✉";
    font-size: 18px;
    color: white;
  }

  .social-row {
    gap: 16px;
  }

  .social-btn {
    width: 56px;
    height: 56px;
  }

  .subscribe-box {
    flex-direction: column;
    align-items: stretch;
  }

  .subscribe-fields {
    flex-direction: column;
  }

  .subscribe-input {
    width: 100%;
  }
}

/* ================= CONTACT ITEMS ================= */
.contact-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.contact-icon {
  width: 18px;
  height: 18px;
  color: #2563eb;
  margin-top: 10px;
  flex-shrink: 0;
}

.contact-text {
  display: flex;
  flex-direction: column;
  font-size: 14px;
  line-height: 1.35;
  color: #475569;
  gap: 2px;
}

.contact-muted {
  font-size: 13px;
  color: #94a3b8;
}

:root.dark .contact-text {
  color: #cbd5e1;
}

:root.dark .contact-muted {
  color: #94a3b8;
}

:root.dark .contact-icon {
  color: #60a5fa;
}

/* ================= НИЗ ================= */
.footer-bottom {
  border-top: 1px solid #e5e7eb;
  padding: 18px;
  text-align: center;
  color: #475569;
}

:root.dark .footer-bottom {
  border-top: 1px solid rgba(255,255,255,0.05);
  color: #94a3b8;
}
</style>