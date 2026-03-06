<script setup>
import { computed, ref, onMounted } from "vue"
import { bundles } from "@/data/home/bundles"
import { allProducts } from "@/data/categories/products"
import { useCartStore } from "@/stores/cart"

/* ================= STORE ================= */
const cartStore = useCartStore()

onMounted(() => {
  cartStore.load()
})

/* ================= TOAST ================= */
const toastMessage = ref("")
let toastTimer = null

const showToast = (msg) => {
  toastMessage.value = msg
  clearTimeout(toastTimer)
  toastTimer = setTimeout(() => {
    toastMessage.value = ""
  }, 1500)
}

/* ================= IMAGE ================= */
const getImage = (product) => {
  if (product?.details?.images?.length) {
    return product.details.images[0]
  }
  return product?.image || "/img/placeholder-product.png"
}

/* ================= SETS ================= */
const allSets = computed(() => {
  return bundles
    .map(bundle => {
      const products = bundle.products
        .map(id => allProducts.find(p => p.id === id))
        .filter(Boolean)

      if (!products.length) return null

      const totalPrice = products.reduce(
        (sum, p) => sum + Number(p.price || 0),
        0
      )

      return {
        id: bundle.id,
        title: bundle.title,
        badge: bundle.badge,
        products,
        images: products.slice(0, 2).map(p => getImage(p)),
        items: products.map(p => p.title),
        price: totalPrice.toLocaleString("ru-RU"),
      }
    })
    .filter(Boolean)
})

/* ================= SHOW MORE LOGIC ================= */
const visibleCount = ref(3)

const visibleSets = computed(() =>
  allSets.value.slice(0, visibleCount.value)
)

const showMore = () => {
  visibleCount.value += 3
}

/* ================= ACTION ================= */
const addSetToCart = (set) => {
  set.products.forEach(product => {
    cartStore.add(product)
  })
  showToast(`Добавлено товаров: ${set.products.length}`)
}
</script>

<template>
  <section class="max-w-7xl mx-auto mt-16 select-none">

    <!-- HEADER -->
    <div class="flex items-center justify-center mb-8">
      <h2 class="text-xl font-semibold text-slate-900 dark:text-slate-100">
        Идеальные сочетания
      </h2>
    </div>

    <!-- GRID -->
    <div class="sets-wrapper">
      <div
        v-for="set in visibleSets"
        :key="set.id"
        class="set-card"
      >
        <!-- BADGE -->
        <span v-if="set.badge" class="badge">
          {{ set.badge }}
        </span>

        <!-- IMAGES -->
        <div class="image-box">
          <img
            v-for="(img, i) in set.images"
            :key="img"
            :src="img"
            class="img"
            :class="i === 0 ? 'img-front' : 'img-back'"
          />
        </div>

        <!-- TITLE -->
        <p class="set-title">
          {{ set.title }}
        </p>

        <!-- LIST -->
        <ul class="set-list">
          <li
            v-for="line in set.items"
            :key="line"
            class="set-item"
          >
            ✔ {{ line }}
          </li>
        </ul>

        <!-- PRICE -->
        <p class="set-price">
          {{ set.price }} сум
        </p>

        <!-- ACTION -->
        <button
          class="add-btn"
          @click="addSetToCart(set)"
        >
          В корзину комплектом
        </button>
      </div>
    </div>

    <!-- SHOW MORE -->
    <div
      v-if="allSets.length > 3"
      class="show-more-wrapper"
    >
      <button
        v-if="visibleCount < allSets.length"
        class="show-more-btn"
        @click="showMore"
      >
        Показать ещё
      </button>

      <button
        v-else
        class="show-less-btn"
        @click="visibleCount = 3"
      >
        Свернуть
      </button>
    </div>

    <!-- TOAST -->
    <transition name="fade">
      <div v-if="toastMessage" class="toast">
        {{ toastMessage }}
      </div>
    </transition>

  </section>
</template>


<style scoped>

/* ================= GRID ================= */
.sets-wrapper {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px;
  transition: all .35s ease;
}

/* ================= CARD ================= */
.set-card {
  position: relative;
  background: #ffffff;
  border-radius: 20px;
  padding: 22px;
  border: 1px solid #e5e7eb;

  display: flex;
  flex-direction: column;
  min-height: 450px;

  transition:
    transform .35s cubic-bezier(.4,0,.2,1),
    box-shadow .35s ease,
    border-color .35s ease;
}

.set-card:hover {
  transform: translateY(-10px);
  border-color: rgba(37,99,235,.45);
  box-shadow:
    0 22px 50px rgba(0,0,0,.18),
    0 0 0 1px rgba(37,99,235,.18);
}

:root.dark .set-card {
  background: #111827;
  border-color: #1f2937;
}

:root.dark .set-card:hover {
  border-color: rgba(59,130,246,.55);
  box-shadow:
    0 22px 50px rgba(0,0,0,.5),
    0 0 0 1px rgba(59,130,246,.25);
}

/* ================= BADGE ================= */
.badge {
  position: absolute;
  top: 16px;
  left: 16px;

  background: linear-gradient(135deg,#2563eb,#1d4ed8);
  color: #fff;

  font-size: 12px;
  font-weight: 600;
  padding: 6px 14px;
  border-radius: 999px;

  box-shadow:
    0 8px 22px rgba(37,99,235,.35),
    inset 0 0 0 1px rgba(255,255,255,.25);
}

/* ================= IMAGES ================= */
.image-box {
  position: relative;
  height: 200px;
  margin-bottom: 22px;

  display: flex;
  align-items: center;
  justify-content: center;
}

.img {
  position: absolute;
  width: 65%;
  max-height: 190px;
  object-fit: contain;

  transition:
    transform .45s cubic-bezier(.4,0,.2,1),
    z-index .45s,
    opacity .45s,
    box-shadow .45s;

  box-shadow: 0 18px 40px rgba(0,0,0,.25);
}

.img-front {
  z-index: 2;
  transform: translateX(28px) scale(1);
}

.img-back {
  z-index: 1;
  transform: translateX(-28px) scale(.9);
  opacity: .9;
}

.set-card:hover .img-front {
  z-index: 1;
  transform: translateX(-28px) scale(.9);
  opacity: .85;
}

.set-card:hover .img-back {
  z-index: 2;
  transform: translateX(28px) scale(1);
  opacity: 1;
}

/* ================= TEXT ================= */
.set-title {
  font-size: 17px;
  font-weight: 600;
  margin-bottom: 12px;
}

.set-list {
  font-size: 14px;
  opacity: .85;
  margin-bottom: 18px;
  line-height: 1.6;
}

.set-price {
  font-size: 24px;
  font-weight: 700;
  color: #2563eb;
  margin-bottom: 18px;
}

:root.dark .set-price {
  color: #3b82f6;
}

/* ================= ADD BUTTON ================= */
.add-btn {
  margin-top: auto;
  padding: 14px 18px;

  background: linear-gradient(135deg,#2563eb,#1d4ed8);
  color: #fff;

  border-radius: 14px;
  font-weight: 600;

  transition:
    transform .25s ease,
    box-shadow .25s ease;
}

.add-btn:hover {
  transform: translateY(-3px);
  box-shadow:
    0 14px 30px rgba(37,99,235,.4);
}

.add-btn:active {
  transform: scale(.96);
}

/* ================= SHOW MORE ================= */
.show-more-wrapper {
  margin-top: 42px;
  display: flex;
  justify-content: center;
}

/* 🔥 премиальная кнопка */
.show-more-btn,
.show-less-btn {
  padding: 14px 30px;
  border-radius: 999px;
  font-weight: 600;
  font-size: 15px;

  background: linear-gradient(135deg,#f8fafc,#e2e8f0);
  color: #0f172a;

  transition:
    transform .25s ease,
    box-shadow .25s ease,
    background .25s ease;
}

.show-more-btn:hover,
.show-less-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 14px 30px rgba(0,0,0,.15);
}

.show-more-btn:active,
.show-less-btn:active {
  transform: scale(.96);
}

:root.dark .show-more-btn,
:root.dark .show-less-btn {
  background: linear-gradient(135deg,#1e293b,#0f172a);
  color: #ffffff;
  box-shadow: 0 0 0 1px rgba(255,255,255,.08);
}

/* ================= TOAST ================= */
.toast {
  position: fixed;
  top: 20px;
  right: 20px;

  background: #ffffff;
  color: #0f172a;

  padding: 14px 20px;
  border-radius: 16px;
  font-size: 14px;

  z-index: 9999;
  box-shadow: 0 18px 45px rgba(0,0,0,0.2);
}

:root.dark .toast {
  background: #1e293b;
  color: #ffffff;
}

/* ================= FADE ================= */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.25s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* ================= RESPONSIVE ================= */
@media (max-width: 1024px) {
  .sets-wrapper {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .sets-wrapper {
    display: flex;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    padding: 0 calc((100% - 290px) / 2);
  }

  .set-card {
    min-width: 290px;
    scroll-snap-align: center;
    margin: 0 12px;
  }

  .show-more-wrapper {
    display: none;
  }
}

/* ================= TOUCH FIX ================= */
@media (hover: none) {
  .set-card:hover {
    transform: none;
    box-shadow: none;
  }

  .set-card:hover .img-front,
  .set-card:hover .img-back {
    transform: none;
  }
}

</style>

