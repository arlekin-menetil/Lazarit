<script setup>
import { Phone, Mail, ArrowRight } from "lucide-vue-next"
</script>

<template>
  <section class="business-cta">
    <div class="cta-card">

      <!-- LEFT -->
      <div class="cta-content">
        <h2 class="cta-title">
          Готовы начать сотрудничество?
        </h2>

        <p class="cta-text">
          Оставьте заявку — мы подберём оптимальное решение,
          рассчитаем стоимость и закрепим за вами персонального менеджера.
        </p>

        <div class="cta-actions">
          <RouterLink to="/support" class="cta-btn primary">
            Оставить заявку
            <ArrowRight class="cta-btn-icon" />
          </RouterLink>

          <RouterLink to="/about?tab=contacts" class="cta-btn secondary">
            Контакты
          </RouterLink>
        </div>
      </div>

      <!-- RIGHT -->
      <div class="cta-contacts">
        <div class="cta-contact">
          <div class="cta-contact-icon">
            <Phone />
          </div>
          <div>
            <span>Для бизнеса</span>
            <a href="tel:+99871234567">+998 (71) 123-45-67</a>
          </div>
        </div>

        <div class="cta-contact">
          <div class="cta-contact-icon">
            <Mail />
          </div>
          <div>
            <span>Email</span>
            <a href="mailto:b2b@lazarit.ru">b2b@lazarit.ru</a>
          </div>
        </div>
      </div>

    </div>
  </section>
</template>

<style scoped>
/* ======================
   WRAPPER
====================== */
.business-cta {
  padding: 96px 24px;
}

/* ======================
   CARD
====================== */
.cta-card {
  max-width: 1280px;
  margin: 0 auto;

  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 48px;

  padding: 48px 52px;
  border-radius: 28px;

  background: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: 0 20px 40px rgba(15,23,42,.08);
}

/* DARK */
:root.dark .cta-card {
  background:
    radial-gradient(
      1000px 400px at 10% -20%,
      rgba(59,130,246,.18),
      transparent
    ),
    #020617;

  border-color: #1f2937;
  box-shadow: 0 30px 70px rgba(0,0,0,.6);
}

/* ======================
   LEFT
====================== */
.cta-title {
  font-size: 32px;
  font-weight: 800;
  margin-bottom: 16px;
  color: #020617;
}

:root.dark .cta-title {
  color: #ffffff;
}

.cta-text {
  max-width: 520px;
  font-size: 15px;
  line-height: 1.6;
  margin-bottom: 32px;
  color: #475569;
}

:root.dark .cta-text {
  color: #cbd5e1;
}

/* ======================
   ACTIONS
====================== */
.cta-actions {
  display: flex;
  gap: 14px;
}

.cta-btn {
  display: inline-flex;
  align-items: center;
  gap: 10px;

  padding: 14px 22px;
  border-radius: 14px;
  font-weight: 600;
  text-decoration: none;

  transition: all .25s ease;
}

.cta-btn.primary {
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: #ffffff;
}

.cta-btn.primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(37,99,235,.45);
}

.cta-btn.secondary {
  background: #f1f5f9;
  color: #020617;
}

.cta-btn.secondary:hover {
  background: #e2e8f0;
}

/* DARK secondary */
:root.dark .cta-btn.secondary {
  background: rgba(255,255,255,.08);
  color: #e5e7eb;
}

:root.dark .cta-btn.secondary:hover {
  background: rgba(255,255,255,.14);
}

.cta-btn-icon {
  width: 18px;
  height: 18px;
}

/* ======================
   RIGHT
====================== */
.cta-contacts {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 22px;
}

.cta-contact {
  display: flex;
  align-items: center;
  gap: 14px;
}

.cta-contact-icon {
  width: 40px;
  height: 40px;
  border-radius: 12px;

  background: rgba(37,99,235,.12);
  color: #2563eb;

  display: flex;
  align-items: center;
  justify-content: center;
}

:root.dark .cta-contact-icon {
  background: rgba(59,130,246,.18);
  color: #60a5fa;
}

.cta-contact-icon svg {
  width: 20px;
  height: 20px;
}

.cta-contact span {
  display: block;
  font-size: 13px;
  color: #64748b;
}

:root.dark .cta-contact span {
  color: #94a3b8;
}

.cta-contact a {
  font-size: 15px;
  font-weight: 600;
  color: #020617;
  text-decoration: none;
}

:root.dark .cta-contact a {
  color: #e5e7eb;
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 900px) {
  .cta-card {
    grid-template-columns: 1fr;
    padding: 36px 32px;
  }

  .cta-title {
    font-size: 26px;
  }
}

@media (max-width: 640px) {
  .cta-actions {
    flex-direction: column;
  }
}
</style>
