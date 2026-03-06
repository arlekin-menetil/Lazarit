import { createRouter, createWebHistory } from "vue-router"

/* ================= BASE ================= */
import HomeView from "@/views/HomeView.vue"

/* ================= CATALOG ================= */
import CatalogLayout from "@/pages/CatalogLayout.vue"

/* ================= PRODUCT ================= */
import ProductPage from "@/views/product/ProductPage.vue"

/* ================= AUTH ================= */
import Login from "@/components/auth/LoginForm.vue"
import Register from "@/components/auth/RegisterForm.vue"

/* ================= DASHBOARDS ================= */
import ClientDashboard from "@/views/client/ClientDashboard.vue"
import CourierDashboard from "@/views/courier/CourierDashboard.vue"

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),

  /* ================= SCROLL FIX ================= */
  scrollBehavior(to, from, savedPosition) {
    if (to.path === from.path) {
      return false
    }
    return savedPosition || { top: 0 }
  },

  routes: [
    /* ================= HOME ================= */
    {
      path: "/",
      name: "home",
      component: HomeView,
    },

    /* ================= CATALOG ================= */
    {
      path: "/catalog/:category",
      component: CatalogLayout,
      children: [
        {
          path: "",
          name: "catalog-root",
          component: () => import("@/pages/CatalogRoot.vue"),
        },
        {
          path: "items",
          name: "catalog-items",
          component: () => import("@/pages/Catalog.vue"),
        },
      ],
    },

    /* ================= LEGACY REDIRECT ================= */
    {
      path: "/catalog/:category/:sub",
      redirect: (to) => ({
        name: "catalog-items",
        params: { category: to.params.category },
        query: {
          sub: to.params.sub,
          ...(to.query.brand ? { brand: to.query.brand } : {}),
        },
      }),
    },

    /* ================= PRODUCT ================= */
    {
      path: "/product/:slug",
      name: "product",
      component: ProductPage,
    },

    /* ================= PROMOTIONS ================= */
    {
      path: "/promotions",
      name: "promotions",
      component: () => import("@/views/promotions/PromotionsPage.vue"),
    },
    {
      path: "/promotions/:slug",
      name: "promotion",
      component: () => import("@/views/promotions/PromotionView.vue"),
    },

    /* ================= CART ================= */
    {
      path: "/cart",
      name: "cart",
      component: () => import("@/pages/CartPage.vue"),
    },

    /* ================= FAVORITES ================= */
    {
      path: "/favorites",
      name: "favorites",
      component: () => import("@/views/favorites/FavoritesPage.vue"),
    },

    /* ================= CHECKOUT ================= */
    {
      path: "/checkout",
      name: "checkout",
      component: () => import("@/components/checkout/CheckoutPage.vue"),
      meta: { requiresAuth: true },
    },

    /* ================= STATIC ================= */
    { path: "/stores", name: "stores", component: () => import("@/pages/Stores.vue") },
    { path: "/delivery", name: "delivery", component: () => import("@/pages/Delivery.vue") },
    { path: "/support", name: "support", component: () => import("@/pages/Support.vue") },
    { path: "/about", name: "about", component: () => import("@/pages/About.vue") },
    { path: "/business", name: "business", component: () => import("@/pages/Business.vue") },
    { path: "/payment", name: "payment", component: () => import("@/pages/Payments.vue") },
    { path: "/returns", name: "returns", component: () => import("@/pages/Returns.vue") },
    { path: "/garantee", name: "garantee", component: () => import("@/pages/Guarantee.vue") },
    { path: "/tradein", name: "tradein", component: () => import("@/pages/TradeIn.vue") },
    { path: "/privacy", name: "privacy", component: () => import("@/pages/Privacy.vue") },
    { path: "/bonuses", name: "bonuses", component: () => import("@/pages/Bonuses.vue") },
    { path: "/vipservice", name: "vipservice", component: () => import("@/pages/VipService.vue") },
    { path: "/giftcard", name: "giftcard", component: () => import("@/pages/GiftCards.vue") },
    { path: "/giftideas", name: "giftideas", component: () => import("@/pages/GiftIdeas.vue") },
    { path: "/personaldata", name: "personaldata", component: () => import("@/pages/PersonalData.vue") },
    { path: "/publicoffer", name: "publicoffer", component: () => import("@/pages/PublicOffer.vue") },
    { path: "/sitemap", name: "sitemap", component: () => import("@/pages/SiteMap.vue") },
    { path: "/deals", name: "deals", component: () => import("@/pages/DealsPage.vue") },
    { path: "/credit", name: "credit", component: () => import("@/pages/CreditPage.vue") },

    /* ================= AUTH ================= */
    {
      path: "/login",
      name: "login",
      component: Login,
    },
    {
      path: "/register",
      name: "register",
      component: Register,
    },

    /* ================= DASHBOARDS ================= */
    {
      path: "/client",
      name: "client-dashboard",
      component: ClientDashboard,
      meta: { role: "client" },
    },
    {
      path: "/courier",
      name: "courier-dashboard",
      component: CourierDashboard,
      meta: { role: "courier" },
    },
  ],
})

/* ================= GLOBAL AUTH GUARD ================= */
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem("token")
  const role = localStorage.getItem("role")

  /* === role-based protection === */
  if (to.meta.role && (!token || role !== to.meta.role)) {
    return next({ name: "login" })
  }

  /* === checkout protection === */
  if (to.meta.requiresAuth && !token) {
    return next({ name: "login" })
  }

  next()
})

export default router