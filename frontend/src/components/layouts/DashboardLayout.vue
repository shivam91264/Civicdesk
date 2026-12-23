<template>
  <div class="dashboard-shell flex w-full bg-[#F8FAFC] font-sans antialiased overflow-hidden text-slate-800">

    <!-- Sidebar -->
    <Sidebar
      :isOpen="isSidebarOpen"
      :userRole="currentUserRole"
      @close-sidebar="isSidebarOpen = false"
    />

    <!-- Main Content Wrapper -->
    <div class="flex-1 flex flex-col min-w-0 min-h-0 h-full overflow-hidden">

      <!-- Top Navbar Wrapper (adds subtle elevation once content scrolls underneath) -->
      <div
        :class="[
          'relative z-20 shrink-0 transition-shadow duration-200',
          isContentScrolled ? 'shadow-[0_6px_20px_-12px_rgba(15,23,42,0.14)]' : 'shadow-none'
        ]"
      >
        <DashboardNavbar
          :userRole="currentUserRole"
          :user="currentUser"
          :pageTitle="currentPageTitle"
          :breadcrumb="currentBreadcrumb"
          @toggle-sidebar="isSidebarOpen = !isSidebarOpen"
        />
      </div>

      <!-- Page Content (Router View) -->
      <main
        ref="mainRef"
        @scroll.passive="handleMainScroll"
        class="main-canvas flex-1 min-w-0 min-h-0 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-7 xl:p-8"
      >
        <div class="w-full max-w-[1600px] mx-auto min-w-0 pb-safe">
          <router-view v-slot="{ Component }">
            <transition
              name="page-fade"
              mode="out-in"
              @after-leave="resetMainScroll"
            >
              <div
                v-if="Component"
                :key="route.path"
                class="w-full min-w-0"
              >
                <component :is="Component" />
              </div>
            </transition>
          </router-view>
        </div>
      </main>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import Sidebar from '../dashboard/Sidebar.vue'
import DashboardNavbar from '../dashboard/DashboardNavbar.vue'

const route = useRoute()

const isSidebarOpen = ref(false)
const isContentScrolled = ref(false)
const mainRef = ref(null)

const currentUser = ref(readUser())

function readUser() {
  const stored = localStorage.getItem('user')
  if (!stored) return null
  try {
    return JSON.parse(stored)
  } catch (err) {
    return null
  }
}

function syncUser() {
  currentUser.value = readUser()
}

function handleMainScroll(event) {
  isContentScrolled.value = event.target.scrollTop > 4
}

function resetMainScroll() {
  if (mainRef.value) {
    mainRef.value.scrollTop = 0
  }
  isContentScrolled.value = false
}

function handleKeydown(event) {
  if (event.key === 'Escape' && isSidebarOpen.value) {
    isSidebarOpen.value = false
  }
}

onMounted(() => {
  window.addEventListener('user-updated', syncUser)
  window.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  window.removeEventListener('user-updated', syncUser)
  window.removeEventListener('keydown', handleKeydown)
})

watch(() => route.fullPath, () => {
  isSidebarOpen.value = false
})

const currentUserRole = computed(() => currentUser.value?.role || 'Citizen')

const currentPageTitle = computed(() => route.meta?.pageTitle || 'Dashboard')
const currentBreadcrumb = computed(() => route.meta?.breadcrumb || '')
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}
</style>

<style scoped>
/* Dynamic viewport height avoids clipping behind mobile browser chrome */
.dashboard-shell {
  height: 100vh;
  height: 100dvh;
}

/* Subtle CivicDesk ambient surface wash over the slate canvas */
.main-canvas {
  background-color: #F8FAFC;
  background-image:
    radial-gradient(640px 260px at 0% 0%, rgba(37, 99, 235, 0.04), transparent 70%),
    radial-gradient(560px 220px at 100% 0%, rgba(59, 130, 246, 0.03), transparent 70%);
  background-attachment: local;
  scrollbar-width: thin;
  scrollbar-color: rgba(148, 163, 184, 0.55) transparent;
}

.main-canvas::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

.main-canvas::-webkit-scrollbar-track {
  background: transparent;
}

.main-canvas::-webkit-scrollbar-thumb {
  background-color: rgba(148, 163, 184, 0.45);
  border-radius: 9999px;
  border: 2px solid transparent;
  background-clip: content-box;
}

.main-canvas::-webkit-scrollbar-thumb:hover {
  background-color: rgba(100, 116, 139, 0.65);
}

/* Respect mobile bottom safe-area insets (iOS/Android gesture bars) */
.pb-safe {
  padding-bottom: env(safe-area-inset-bottom, 0px);
}

/* Subtle SaaS route transitions */
.page-fade-enter-active {
  transition: opacity 0.18s ease-out, transform 0.18s cubic-bezier(0.22, 1, 0.36, 1);
}

.page-fade-leave-active {
  transition: opacity 0.12s ease-in;
}

.page-fade-enter-from {
  opacity: 0;
  transform: translateY(6px);
}

.page-fade-leave-to {
  opacity: 0;
}

@media (prefers-reduced-motion: reduce) {
  .page-fade-enter-active,
  .page-fade-leave-active {
    transition: none;
  }

  .page-fade-enter-from {
    opacity: 1;
    transform: none;
  }
}
</style>