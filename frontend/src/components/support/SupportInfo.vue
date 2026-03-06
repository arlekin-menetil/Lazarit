<script setup>
import { RouterLink } from "vue-router"
import {
  Clock,
  MapPin,
  Phone,
  Mail,
  Send
} from "lucide-vue-next"
</script>

<template>
  <section>
    <h2 class="text-2xl font-semibold text-slate-900 dark:text-white mb-8">
      Контактная информация
    </h2>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <!-- WORK TIME -->
      <div class="info-card">
        <div class="info-header">
          <Clock :size="20" />
          <h3>Время работы</h3>
        </div>
        <p>Ежедневно с 10:00 до 22:00</p>
      </div>

      <!-- ADDRESS -->
      <div class="info-card">
        <div class="info-header">
          <MapPin :size="20" />
          <h3>Адрес магазина</h3>
        </div>

        <!-- КЛИКАБЕЛЬНЫЙ АДРЕС -->
        <RouterLink
          to="/stores"
          class="address-link"
        >
          г. Ташкент, ул. Примерная, 12
        </RouterLink>
      </div>

      <!-- CONTACTS -->
      <div class="info-card">
        <div class="info-header">
          <Phone :size="20" />
          <h3>Контакты</h3>
        </div>

        <div class="space-y-3 mt-1">
          <!-- PHONE -->
          <a href="tel:+998901234567" class="contact-link">
            <Phone :size="18" />
            <span>+998 90 123-45-67</span>
          </a>

          <!-- EMAIL -->
          <a href="mailto:support@lazarit.uz" class="contact-link">
            <Mail :size="18" />
            <span>support@lazarit.uz</span>
          </a>

          <!-- TELEGRAM -->
          <a
            href="https://t.me/lazarit_support"
            target="_blank"
            class="contact-link"
          >
            <Send :size="18" />
            <span>Написать в Telegram</span>
          </a>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* ================= CARD ================= */
.info-card {
  padding: 26px;
  border-radius: 18px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  transition: all 0.25s ease;
}

.info-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.08);
}

/* ================= DARK MODE ================= */
:global(.dark) .info-card {
  background: #0b1220;
  border-color: #1f2a3a;
}

:global(.dark) .info-card:hover {
  box-shadow:
    0 0 0 1px rgba(59, 130, 246, 0.25),
    0 0 30px rgba(59, 130, 246, 0.35);
}

/* ================= HEADER ================= */
.info-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
  color: #0f172a;
}

.info-header h3 {
  font-weight: 600;
}

/* Dark header */
:global(.dark) .info-header {
  color: #ffffff;
}

/* ================= TEXT ================= */
.info-card p {
  color: #64748b;
  font-size: 15px;
  line-height: 1.6;
}

:global(.dark) .info-card p {
  color: #cbd5f5;
}

/* ================= ADDRESS LINK ================= */
.address-link {
  display: inline-block;
  font-weight: 500;
  color: #0f172a;
  transition: color 0.2s, transform 0.2s;
}

.address-link:hover {
  text-decoration: underline;
  transform: translateX(2px);
}

/* Dark address */
:global(.dark) .address-link {
  color: #e5edff;
}

/* ================= LINKS ================= */
.contact-link {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 500;
  color: #0f172a;
  transition: color 0.2s;
}

.contact-link:hover {
  text-decoration: underline;
}

:global(.dark) .contact-link {
  color: #e5edff;
}
</style>
