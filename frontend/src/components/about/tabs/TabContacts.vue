<script setup>
defineProps({
  contacts: {
    type: Object,
    required: false,
    default: () => ({
      company: "Lazarit",
      mainOffice: { address: "—" },
      legalAddress: "—",
      workTime: "—",
      ordersPhone: "",
      supportPhone: "",
      supportText: "",
      supportLink: null,
      mapUrl: "",
    }),
  },
})
</script>

<template>
  <section class="about-section contacts-page">
    <h2 class="contacts-title">Контактная информация</h2>

    <div class="contacts-grid">
      <!-- LEFT -->
      <div class="contacts-card">
        <h3 class="contacts-subtitle">{{ contacts.company }}</h3>

        <div class="contacts-block">
          <span class="contacts-label">Главный офис</span>
          <p>{{ contacts.mainOffice?.address }}</p>
        </div>

        <div class="contacts-block">
          <span class="contacts-label">Юридический адрес</span>
          <p>{{ contacts.legalAddress }}</p>
        </div>

        <div class="contacts-block">
          <span class="contacts-label">Режим работы</span>
          <p>{{ contacts.workTime }}</p>
        </div>
      </div>

      <!-- RIGHT -->
      <div class="contacts-card contacts-support">
        <div v-if="contacts.ordersPhone" class="support-row">
          <span>Оформление заказов</span>
          <a :href="`tel:${contacts.ordersPhone}`">
            {{ contacts.ordersPhone }}
          </a>
        </div>

        <div v-if="contacts.supportPhone" class="support-row">
          <span>Служба поддержки</span>
          <a :href="`tel:${contacts.supportPhone}`">
            {{ contacts.supportPhone }}
          </a>
        </div>

        <p v-if="contacts.supportText" class="support-time">
          {{ contacts.supportText }}
        </p>

        <router-link
          v-if="contacts.supportLink"
          :to="contacts.supportLink"
          class="support-btn"
        >
          Перейти в поддержку →
        </router-link>
      </div>
    </div>

    <!-- MAP -->
    <div v-if="contacts.mapUrl" class="contacts-map">
      <iframe :src="contacts.mapUrl" allowfullscreen />
    </div>
  </section>
</template>

<style scoped>
/* ======================
   TITLE
====================== */
.contacts-title {
  margin-top: 30px;
  margin-bottom: 36px;
  font-size: 26px;
  letter-spacing: -0.01em;
}

/* ======================
   GRID
====================== */
.contacts-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
  margin-bottom: 40px;
}

/* ======================
   CARD — ОСНОВА
====================== */
.contacts-card {
  padding: 28px 30px;
  border-radius: 20px;
  background: rgba(255,255,255,.02);

  /* ✅ ПОСТОЯННОЕ ОЧЕРТАНИЕ */
  border: 1px solid rgba(96,165,250,.25);

  /* ✅ ПОСТОЯННАЯ ТЕНЬ */
  box-shadow: 0 12px 32px rgba(0,0,0,.35);

  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

/* ✨ HOVER — ТОЛЬКО УСИЛЕНИЕ */
.contacts-card:hover {
  border-color: rgba(96,165,250,.45);
  box-shadow:
    0 0 0 1px rgba(96,165,250,.25),
    0 16px 40px rgba(0,0,0,.45);
}

/* ======================
   LEFT BLOCK
====================== */
.contacts-subtitle {
  margin-bottom: 20px;
  font-size: 17px;
  font-weight: 600;
}

.contacts-block {
  margin-bottom: 16px;
}

.contacts-label {
  display: block;
  font-size: 12px;
  color: #94a3b8;
  margin-bottom: 4px;
}

/* ======================
   RIGHT BLOCK
====================== */
.contacts-support {
  display: flex;
  flex-direction: column;
}

.support-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 14px;
}

/* 📞 ТЕЛЕФОНЫ */
.support-row a {
  color: #60a5fa;
  font-weight: 600;
  transition: color .25s ease, text-shadow .25s ease;
}

.support-row a:hover {
  color: #93c5fd;
  text-shadow: 0 0 10px rgba(96,165,250,.6);
}

/* ======================
   SUPPORT TEXT
====================== */
.support-time {
  margin: 14px 0 22px;
  font-size: 13px;
  color: #94a3b8;
}

/* ======================
   BUTTON
====================== */
.support-btn {
  padding: 11px 18px;
  border-radius: 12px;
  background: linear-gradient(180deg,#2563eb,#1e40af);
  color: white;
  font-weight: 600;
  width: fit-content;
  transition: box-shadow .25s ease;
}

.support-btn:hover {
  box-shadow:
    0 0 0 1px rgba(96,165,250,.35),
    0 12px 32px rgba(37,99,235,.45);
}

/* ======================
   MAP
====================== */
.contacts-map {
  height: 420px;
  border-radius: 20px;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,.08);
}

.contacts-map iframe {
  width: 100%;
  height: 100%;
  border: none;
}

/* ======================
   ADAPTIVE
====================== */
@media (max-width: 1024px) {
  .contacts-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .contacts-map {
    height: 300px;
  }
}
</style>
