<script setup>
import { UserCheck, Lock, FileText } from "lucide-vue-next"
</script>

<template>
  <section class="legal-page">

    <!-- PERSONAL DATA -->
    <article class="legal-block">
      <div class="legal-head">
        <div class="legal-icon">
          <UserCheck />
        </div>
        <h2>Персональные данные</h2>
      </div>

      <p>
        Настоящая политика обработки персональных данных разработана в
        соответствии с Законом Республики Узбекистан
        «О персональных данных» и регулирует порядок сбора, хранения,
        обработки и защиты персональных данных пользователей сайта.
      </p>

      <h3>Состав персональных данных</h3>
      <ul>
        <li>Фамилия, имя, отчество</li>
        <li>Контактный номер телефона</li>
        <li>Адрес электронной почты</li>
        <li>Адрес доставки товаров</li>
        <li>IP-адрес, cookie и данные браузера</li>
      </ul>

      <h3>Цели обработки данных</h3>
      <ul>
        <li>Оформление и выполнение заказов</li>
        <li>Обратная связь с пользователем</li>
        <li>Улучшение качества сервиса</li>
        <li>Соблюдение требований законодательства</li>
      </ul>
    </article>

    <!-- CONFIDENTIALITY -->
    <article class="legal-block">
      <div class="legal-head">
        <div class="legal-icon">
          <Lock />
        </div>
        <h2>Конфиденциальность</h2>
      </div>

      <p>
        Компания принимает все необходимые организационные и технические
        меры для защиты персональных данных пользователей от
        неправомерного доступа, утраты, изменения или распространения.
      </p>

      <h3>Меры защиты информации</h3>
      <ul>
        <li>Ограничение доступа к персональным данным</li>
        <li>Использование защищённых каналов передачи данных</li>
        <li>Регулярное обновление систем безопасности</li>
        <li>Контроль действий сотрудников</li>
      </ul>

      <p>
        Передача персональных данных третьим лицам допускается только в
        случаях, предусмотренных законодательством Республики Узбекистан
        или с согласия пользователя.
      </p>
    </article>

    <!-- PUBLIC OFFER -->
    <article class="legal-block">
      <div class="legal-head">
        <div class="legal-icon">
          <FileText />
        </div>
        <h2>Публичный договор оферты</h2>
      </div>

      <p>
        Настоящий документ является публичной офертой в соответствии с
        гражданским законодательством Республики Узбекистан и определяет
        условия продажи товаров и оказания услуг через сайт.
      </p>

      <h3>Основные положения</h3>
      <ul>
        <li>Размещение заказа означает согласие с условиями оферты</li>
        <li>Цены и условия могут изменяться без предварительного уведомления</li>
        <li>Права и обязанности сторон регулируются законодательством РУз</li>
      </ul>

      <p>
        Компания оставляет за собой право вносить изменения в условия
        оферты. Актуальная версия всегда доступна на сайте.
      </p>
    </article>

  </section>
</template>

<style scoped>
/* ======================
   PAGE GRID
====================== */
.legal-page {
  max-width: 1280px;
  margin: 64px auto;
  padding: 0 24px;

  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 32px;
}

/* ======================
   BLOCK
====================== */
.legal-block {
  padding: 32px;
  border-radius: 24px;
  background: transparent;
  border: 1px solid #e2e8f0;
  box-shadow: 0 1px 2px rgba(15,23,42,.04);

  display: flex;
  flex-direction: column;
}

:root.dark .legal-block {
  border-color: #1f2937;
  box-shadow: 0 1px 2px rgba(0,0,0,.45);
}

/* ======================
   HEADER
====================== */
.legal-head {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 18px;
}

.legal-icon {
  width: 44px;
  height: 44px;
  border-radius: 14px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: #ffffff;

  display: flex;
  align-items: center;
  justify-content: center;

  box-shadow: 0 10px 26px rgba(37,99,235,.45);
}

.legal-icon svg {
  width: 22px;
  height: 22px;
}

.legal-head h2 {
  font-size: 22px;
  font-weight: 700;
  color: #020617;
}

:root.dark .legal-head h2 {
  color: #ffffff;
}

/* ======================
   TEXT
====================== */
.legal-block p {
  font-size: 14px;
  line-height: 1.7;
  color: #334155;
  margin-bottom: 14px;
}

:root.dark .legal-block p {
  color: #cbd5e1;
}

.legal-block h3 {
  margin: 18px 0 10px;
  font-size: 16px;
  font-weight: 600;
  color: #020617;
}

:root.dark .legal-block h3 {
  color: #ffffff;
}

.legal-block ul {
  padding-left: 18px;
  margin-bottom: 14px;
}

.legal-block li {
  font-size: 14px;
  margin-bottom: 6px;
  color: #475569;
}

:root.dark .legal-block li {
  color: #94a3b8;
}

/* ======================
   RESPONSIVE
====================== */
@media (max-width: 1024px) {
  .legal-page {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .legal-page {
    grid-template-columns: 1fr;
  }
}
</style>
