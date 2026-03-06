<script setup>
import { ref, onMounted } from "vue"
import { RouterView } from "vue-router"

// ================== LAYOUT ==================
import Header from "@/components/layout/Header.vue"
import CatalogMenu from "@/components/layout/CatalogDrawer.vue"
import TopNavLinks from "@/components/layout/TopNavLinks.vue"
import ServicesMenu from "@/components/layout/ServicesMenu.vue"
import Footer from "@/components/layout/Footer.vue"

// ================== MODALS ==================
import FeedbackModal from "@/components/feedback/FeedbackModal.vue"
import SmartphoneSetupModal from "@/components/modals/SmartphoneSetupModal.vue"
import AuthModal from "@/components/auth/AuthModal.vue"

// ================== STORES ==================
import { useThemeStore } from "@/stores/theme"
import { useAuthModalStore } from "@/stores/authModal"

const themeStore = useThemeStore()
const authModal = useAuthModalStore()

onMounted(() => {
  themeStore.init()
})

// ================== MENUS ==================
const catalogOpen = ref(false)
const servicesOpen = ref(false)

// ================== MODALS STATE ==================
const feedbackOpen = ref(false)
const smartphoneSetupOpen = ref(false)

// ================== MENU LOGIC ==================
const toggleCatalog = () => {
  catalogOpen.value = !catalogOpen.value
  if (catalogOpen.value) servicesOpen.value = false
}

const toggleServices = () => {
  servicesOpen.value = !servicesOpen.value
  if (servicesOpen.value) catalogOpen.value = false
}

const closeAllMenus = () => {
  catalogOpen.value = false
  servicesOpen.value = false
}

// ================== OPEN MODALS ==================
const openFeedback = () => {
  feedbackOpen.value = true
  servicesOpen.value = false
}

const openSmartphoneSetup = () => {
  smartphoneSetupOpen.value = true
  servicesOpen.value = false
}
</script>

<template>
  <div
    class="
      min-h-screen
      flex flex-col
      bg-white text-gray-900
      dark:bg-[#0d1520] dark:text-white
      transition-colors duration-300
    "
  >
    <!-- ================= HEADER ================= -->
    <Header
      :open="catalogOpen"
      @toggleCatalog="toggleCatalog"
      @open-auth="authModal.show('login')"
    />

    <!-- ================= TOP NAV ================= -->
    <TopNavLinks
      :servicesOpen="servicesOpen"
      @toggleServices="toggleServices"
    />

    <!-- ================= DRAWERS ================= -->
    <CatalogMenu
      :open="catalogOpen"
      @close="closeAllMenus"
    />

    <ServicesMenu
      :open="servicesOpen"
      @close="closeAllMenus"
      @open-feedback="openFeedback"
      @open-smartphone-setup="openSmartphoneSetup"
    />

    <!-- ================= GLOBAL MODALS ================= -->
    <FeedbackModal v-model:open="feedbackOpen" />
    <SmartphoneSetupModal v-model:open="smartphoneSetupOpen" />

    <!-- 🔐 AUTH MODAL (ГЛОБАЛЬНО, 1 РАЗ) -->
    <AuthModal />

    <!-- ================= CONTENT ================= -->
    <main
      class="
        flex-grow
        mx-auto
        w-full
        px-4 py-6
        max-w-full
        xl:max-w-[calc(100%-80px)]
      "
    >
      <RouterView />
    </main>

    <!-- ================= FOOTER ================= -->
    <Footer />
  </div>
</template>