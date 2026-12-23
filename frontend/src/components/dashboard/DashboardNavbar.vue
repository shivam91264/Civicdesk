<template>
  <header class="sticky top-0 z-30 w-full h-16 sm:h-[72px] lg:h-[76px] px-3 sm:px-5 lg:px-6 xl:px-8 bg-white/95 backdrop-blur-md border-b border-slate-200/80 flex items-center justify-between gap-2 sm:gap-4 font-sans">
    <!-- Left: Sidebar Toggle, Page Title & Breadcrumb -->
    <div class="flex items-center gap-2 sm:gap-3.5 min-w-0 flex-1">
      <button
        type="button"
        @click="$emit('toggle-sidebar')"
        aria-label="Toggle sidebar"
        class="lg:hidden w-9 h-9 sm:w-10 sm:h-10 inline-flex items-center justify-center rounded-xl border border-slate-200/80 bg-white text-slate-600 hover:text-[#2563EB] hover:bg-blue-50/70 hover:border-blue-200 active:scale-[0.97] transition-all duration-150 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
      >
        <Menu class="w-5 h-5" aria-hidden="true" />
      </button>

      <div class="min-w-0 flex-1">
        <h2 class="text-[15px] sm:text-lg lg:text-xl font-extrabold text-slate-900 tracking-tight leading-tight truncate">
          {{ pageTitle }}
        </h2>
        <p
          v-if="breadcrumb"
          class="hidden sm:block text-[11px] sm:text-xs font-medium text-slate-500 leading-tight mt-0.5 truncate"
        >
          {{ breadcrumb }}
        </p>
      </div>
    </div>

    <!-- Right: Search, Notifications & Profile -->
    <div class="flex items-center gap-1 sm:gap-2.5 lg:gap-3.5 shrink-0">
      <!-- Search -->
      <div class="hidden md:flex relative items-center">
        <span
          class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none"
          aria-hidden="true"
        >
          <Search class="w-4 h-4 text-slate-400" />
        </span>
        <input
          type="text"
          placeholder="Search complaints..."
          aria-label="Search complaints..."
          class="h-10 pl-10 pr-4 w-44 lg:w-52 xl:w-72 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 shadow-[0_1px_2px_rgba(15,23,42,0.03)] focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all duration-200"
        />
      </div>

      <!-- Notifications -->
      <button
        type="button"
        @click="router.push(`/${rolePrefix}/notifications`)"
        aria-label="Notifications"
        class="relative w-9 h-9 sm:w-10 sm:h-10 inline-flex items-center justify-center rounded-xl text-slate-500 hover:text-[#2563EB] hover:bg-blue-50/80 ring-1 ring-inset ring-transparent hover:ring-blue-600/15 active:scale-[0.97] transition-all duration-150 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
      >
        <Bell class="w-[18px] h-[18px] sm:w-5 sm:h-5" aria-hidden="true" />
        <span
          class="absolute top-2 right-2 w-2 h-2 bg-red-500 rounded-full ring-2 ring-white"
          aria-hidden="true"
        ></span>
      </button>

      <div class="hidden sm:block w-px h-7 bg-slate-200/90 shrink-0" aria-hidden="true"></div>

      <!-- Profile Button -->
      <button
        type="button"
        @click="router.push(`/${rolePrefix}/profile`)"
        class="group inline-flex items-center gap-2.5 p-0.5 sm:py-1 sm:pl-1.5 sm:pr-2.5 rounded-xl border border-transparent hover:border-slate-200/90 hover:bg-slate-50/90 active:scale-[0.98] transition-all duration-150 text-left shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
      >
        <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-full bg-gradient-to-br from-blue-50 to-indigo-50 border border-slate-200/90 ring-1 ring-inset ring-blue-600/15 group-hover:ring-[#2563EB]/40 flex items-center justify-center text-[#1E40AF] font-bold text-xs sm:text-[13px] tracking-tight shrink-0 overflow-hidden shadow-sm transition-all duration-150">
          <img
            v-if="user?.profilePhoto"
            :src="photoUrl"
            alt=""
            class="w-full h-full object-cover"
          />
          <span v-else>{{ initials }}</span>
        </div>

        <div class="hidden sm:block min-w-0 max-w-[120px] lg:max-w-[130px] xl:max-w-[180px]">
          <p class="text-sm font-bold text-slate-900 group-hover:text-[#1E40AF] leading-tight truncate transition-colors">
            {{ user?.name || 'User' }}
          </p>
          <p class="text-[11px] font-semibold text-[#2563EB] leading-tight mt-0.5 truncate">
            {{ userRole }}
          </p>
        </div>

        <ChevronDown
          class="hidden sm:block w-4 h-4 text-slate-400 group-hover:text-[#2563EB] group-hover:translate-y-0.5 transition-all duration-150 shrink-0"
          aria-hidden="true"
        />
      </button>
    </div>
  </header>
</template>

<script setup>
import { API_ORIGIN } from '@/config/api'
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { Menu, Bell, Search, ChevronDown } from 'lucide-vue-next'

const router = useRouter()

defineEmits(['toggle-sidebar'])

const props = defineProps({
  userRole: {
    type: String,
    default: 'Citizen'
  },
  user: {
    type: Object,
    default: null
  },
  pageTitle: {
    type: String,
    default: 'Dashboard'
  },
  breadcrumb: {
    type: String,
    default: ''
  }
})

const rolePrefix = computed(() => {
  switch (props.userRole) {
    case 'Administrator':
    case 'Admin': return 'admin'
    case 'Officer': return 'officer'
    case 'Worker': return 'worker'
    default: return 'citizen'
  }
})

const initials = computed(() => {
  const name = props.user?.name
  if (!name) return '?'
  return name.trim().split(/\s+/).slice(0, 2).map(n => n[0]?.toUpperCase()).join('')
})

const photoUrl = computed(() => props.user?.profilePhoto ? `${API_ORIGIN}${props.user.profilePhoto}` : '')
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

header {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}
</style>