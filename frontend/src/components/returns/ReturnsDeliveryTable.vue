<script setup>
const rows = [
{ distance: "До 3 км", small: "250 000 сум", large: "390 000 сум" },
{ distance: "5–10 км", small: "450 000 сум", large: "590 000 сум" },
{ distance: "10–30 км", small: "750 000 сум", large: "890 000 сум" },
{ distance: "30–50 км", small: "1 050 000 сум", large: "1 190 000 сум" }
]
</script>

<template>
  <section class="returns-delivery">
    <h2 class="delivery-title">Стоимость обратной доставки</h2>

    <div class="delivery-grid">
      <div
        v-for="row in rows"
        :key="row.distance"
        class="delivery-tariff"
      >
        <div class="tariff-distance">
          {{ row.distance }}
        </div>

        <div class="tariff-prices">
          <div class="price">
            <span>Малогабарит</span>
            <strong>{{ row.small }}</strong>
          </div>

          <div class="price">
            <span>Крупногабарит</span>
            <strong>{{ row.large }}</strong>
          </div>
        </div>
      </div>
    </div>

    <p class="delivery-note">
      Стоимость рассчитывается исходя из расстояния от центра города Ташкента и типа техники.
    </p>
  </section>
</template>

<style scoped>
/* ================= BASE ================= */
.returns-delivery {
  max-width: 1280px;
  margin: 72px auto 0;
  padding: 0 24px;
}

.delivery-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 32px;
  color: #0f172a;
}

:root.dark .delivery-title {
  color: #e5e7eb;
}

/* ================= GRID ================= */
.delivery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 24px;
}

/* ================= CARD ================= */
.delivery-tariff {
  background: #ffffff;
  border: 1px solid #dbe2ea;
  border-radius: 20px;
  padding: 22px 24px;
  box-shadow: 0 8px 22px rgba(0,0,0,0.06);
  transition: transform .25s ease, box-shadow .25s ease;
}

.delivery-tariff:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 32px rgba(0,0,0,0.12);
}

/* 🌙 DARK */
:root.dark .delivery-tariff {
  background: #0f172a;
  border-color: #1e293b;
  box-shadow: 0 14px 34px rgba(0,0,0,0.45);
}

/* ================= DISTANCE ================= */
.tariff-distance {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 16px;
  color: #0f172a;
}

:root.dark .tariff-distance {
  color: #e5e7eb;
}

/* ================= PRICES ================= */
.tariff-prices {
  display: flex;
  justify-content: space-between;
  gap: 16px;
}

.price span {
  display: block;
  font-size: 12px;
  color: #64748b;
  margin-bottom: 4px;
}

.price strong {
  font-size: 14px;
  font-weight: 600;
  color: #2563eb;
}

:root.dark .price strong {
  color: #3b82f6;
}

/* ================= NOTE ================= */
.delivery-note {
  margin-top: 20px;
  font-size: 13px;
  color: #64748b;
}

:root.dark .delivery-note {
  color: #94a3b8;
}

/* ================= MOBILE ================= */
@media (max-width: 640px) {
  .delivery-title {
    font-size: 22px;
  }
}
</style>
