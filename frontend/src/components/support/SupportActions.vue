<script setup>
import { ref, onMounted, onBeforeUnmount, watch } from "vue"
import { useRouter } from "vue-router"
import {
  MessageCircle,
  Users,
  Phone,
  Send
} from "lucide-vue-next"

import { useAuthModalStore } from "@/stores/authModal"

const router = useRouter()
const authModal = useAuthModalStore()

/* ================= STATE ================= */
const active = ref(null) // "tech" | "user" | null
const isAuth = ref(false)

onMounted(() => {
  isAuth.value = !!localStorage.getItem("token")
})

/* ================= ACTIONS ================= */
const goTech = () => {
  active.value = null

  if (isAuth.value) {
    router.push("/support/chat")
  } else {
    authModal.show("register") // ✅ вместо /register
  }
}

/* ================= ESC ================= */
const onKey = (e) => {
  if (e.key === "Escape") active.value = null
}

onMounted(() => window.addEventListener("keydown", onKey))
onBeforeUnmount(() => {
  window.removeEventListener("keydown", onKey)
  document.body.style.overflow = ""
})

/* 🔒 BLOCK BODY SCROLL */
watch(active, (v) => {
  document.body.style.overflow = v ? "hidden" : ""
})
</script>

<template>
  <section>
    <h2 class="text-2xl font-semibold text-slate-900 dark:text-white mb-8">
      Помощь
    </h2>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- TECH -->
      <button class="action-card" @click="active = 'tech'">
        <MessageCircle class="icon" />
        <div class="content">
          <h3>Техническая поддержка</h3>
          <p>Помощь по заказам, оплате и работе сайта</p>
        </div>
      </button>

      <!-- USER -->
      <button class="action-card" @click="active = 'user'">
        <Users class="icon" />
        <div class="content">
          <h3>Помощь пользователям</h3>
          <p>Связь с поддержкой и консультации</p>
        </div>
      </button>
    </div>

    <!-- ================= MODAL ================= -->
    <transition name="modal">
      <div
        v-if="active"
        class="fixed inset-0 z-50 flex items-center justify-center"
      >
        <!-- OVERLAY -->
        <div
          class="absolute inset-0 bg-black/60 backdrop-blur-sm"
          @click="active = null"
        />

        <!-- CARD -->
        <div class="modal-card" @click.stop>
          <button class="modal-close" @click="active = null">
            ✕
          </button>

          <!-- TECH CONTENT -->
          <template v-if="active === 'tech'">
            <h3 class="modal-title">Техническая поддержка</h3>
            <p class="modal-text">
              Для обращения в техническую поддержку требуется аккаунт.
              Это ускоряет решение вопросов по заказам и обращениям.
            </p>

            <button class="primary-btn" @click="goTech">
              {{ isAuth ? "Перейти в чат поддержки" : "Зарегистрироваться" }}
            </button>
          </template>

          <!-- USER CONTENT -->
          <template v-else>
            <h3 class="modal-title">Помощь пользователям</h3>
            <p class="modal-text">
              Вы можете связаться с нами любым удобным способом:
            </p>

            <div class="links">
              <a href="tel:+998901234567" class="link-row">
                <Phone :size="18" />
                <span>+998 90 123-45-67</span>
              </a>

              <a
                href="https://t.me/lazarit_support"
                target="_blank"
                class="link-row"
              >
                <Send :size="18" />
                <span>Написать в Telegram</span>
              </a>
            </div>
          </template>
        </div>
      </div>
    </transition>
  </section>
</template>

<style scoped>
/* ================= ACTION CARD ================= */
.action-card {
  display: flex;
  gap: 16px;
  padding: 28px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  text-align: left;
  transition: transform .25s ease, box-shadow .25s ease;
  color: #020617;
}

.action-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(0,0,0,0.12);
}

/* ================= CONTENT ================= */
.icon {
  width: 28px;
  height: 28px;
  color: #020617;
}

.content h3 {
  font-size: 17px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #020617;
}

.content p {
  font-size: 14px;
  color: #334155;
}

/* ================= MODAL ================= */
.modal-card {
  position: relative;
  width: 100%;
  max-width: 420px;
  padding: 26px;
  border-radius: 20px;
  background: #ffffff;
  border: 1px solid #dbe2ea;
  box-shadow: 0 20px 50px rgba(0,0,0,.25);
  color: #020617;
}

.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 10px;
}

.modal-text {
  font-size: 14px;
  line-height: 1.6;
  color: #334155;
  margin-bottom: 20px;
}

/* ================= CLOSE ================= */
.modal-close {
  position: absolute;
  top: 14px;
  right: 14px;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  color: #020617;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform .25s ease, background .2s ease;
}

.modal-close:hover {
  background: #e5e7eb;
  transform: rotate(90deg);
}

/* ================= BUTTON ================= */
.primary-btn {
  width: 100%;
  padding: 14px;
  border-radius: 999px;
  background: #0f172a;
  color: #ffffff;
  font-weight: 600;
}

/* ================= LINKS ================= */
.link-row {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 500;
  margin-bottom: 12px;
  color: #020617;
  transition: color .2s ease, transform .2s ease;
}

.link-row:hover {
  transform: translateX(2px);
  color: #2563eb;
  text-decoration: underline;
  text-underline-offset: 3px;
}

/* ================= ANIMATION ================= */
.modal-enter-active {
  animation: modal-in .25s ease-out;
}
.modal-leave-active {
  animation: modal-out .2s ease-in forwards;
}

@keyframes modal-in {
  from { opacity: 0; transform: scale(.96); }
  to { opacity: 1; transform: scale(1); }
}
@keyframes modal-out {
  from { opacity: 1; transform: scale(1); }
  to { opacity: 0; transform: scale(.96); }
}
</style>