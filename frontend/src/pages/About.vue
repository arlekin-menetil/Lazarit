<script setup>
import { ref, onMounted, watch } from "vue"
import { useRoute } from "vue-router"
import { getAboutPage } from "@/api/about.api"
import { aboutMock } from "@/mocks/about.mock"

import AboutHero from "@/components/about/AboutHero.vue"
import AboutTabs from "@/components/about/AboutTabs.vue"

import TabAbout from "@/components/about/tabs/TabAbout.vue"
import TabApproach from "@/components/about/tabs/TabApproach.vue"
import TabPartners from "@/components/about/tabs/TabPartners.vue"
import TabTeam from "@/components/about/tabs/TabTeam.vue"
import TabContacts from "@/components/about/tabs/TabContacts.vue"

const route = useRoute()

const about = ref(null)
const activeTab = ref("about")

const tabs = [
  { key: "about", label: "О компании" },
  { key: "approach", label: "Подход" },
  { key: "partners", label: "Партнёры" },
  { key: "team", label: "Команда" },
  { key: "contacts", label: "Контакты" },
]

onMounted(async () => {
  try {
    about.value = await getAboutPage()
  } catch {
    about.value = aboutMock
  }

  if (route.query.tab) {
    activeTab.value = route.query.tab
  }
})

watch(
  () => route.query.tab,
  (tab) => {
    if (tab) activeTab.value = tab
  }
)
</script>

<template>
  <section v-if="about" class="about-page">

    <AboutHero :hero="about.hero" />

    <AboutTabs
      :tabs="tabs"
      v-model="activeTab"
    />

    <div class="container about-content">
      <TabAbout
        v-if="activeTab === 'about'"
        :about="about.tabs.about"
      />

      <TabApproach
        v-if="activeTab === 'approach'"
        :approach="about.tabs.approach"
      />

      <TabPartners
        v-if="activeTab === 'partners'"
        :partners="about.tabs.partners"
      />

      <TabTeam
        v-if="activeTab === 'team'"
        :team="about.tabs.team"
      />

      <TabContacts
        v-if="activeTab === 'contacts'"
        :contacts="about.tabs.contacts"
      />
    </div>

  </section>
</template>
