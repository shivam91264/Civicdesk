<template>
  <!-- Mobile backdrop: only rendered when the sidebar is open on small screens -->
  <transition name="backdrop-fade">
    <div
      v-if="isOpen"
      class="fixed inset-0 bg-slate-950/60 backdrop-blur-[2px] z-30 lg:hidden"
      aria-hidden="true"
      @click="$emit('close-sidebar')"
    ></div>
  </transition>

  <aside
    aria-label="Sidebar"
    class="sidebar-shell relative w-64 xl:w-[272px] max-w-[85vw] lg:max-w-none shrink-0 bg-[#0F172A] text-white flex flex-col overflow-hidden border-r border-slate-800/90 fixed inset-y-0 left-0 z-40 transform transition-[transform,visibility] duration-300 ease-[cubic-bezier(0.22,1,0.36,1)] motion-reduce:transition-none lg:static lg:translate-x-0 font-sans"
    :class="isOpen
      ? 'translate-x-0 visible pointer-events-auto shadow-2xl shadow-slate-950/60 lg:shadow-none'
      : '-translate-x-full invisible lg:visible pointer-events-none lg:pointer-events-auto'"
  >
    <!-- Top Brand Accent Hairline -->
    <div
      class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#3B82F6] to-transparent pointer-events-none z-10"
      aria-hidden="true"
    ></div>

    <!-- Logo Header (aligned to DashboardNavbar height on desktop) -->
    <div class="relative z-10 shrink-0 min-h-[64px] sm:min-h-[72px] lg:min-h-[76px] px-4 sm:px-5 border-b border-slate-800/80 flex items-center justify-between gap-2">
      <div class="flex items-center gap-3 min-w-0">
        <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-[#2563EB] to-[#1D4ED8] ring-1 ring-inset ring-white/20 shadow-lg shadow-blue-950/50 flex items-center justify-center shrink-0">
          <Shield class="w-[18px] h-[18px] text-white" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <h2 class="font-extrabold text-[17px] leading-tight tracking-tight text-white truncate">
            CivicDesk
          </h2>
          <p class="text-[10px] font-semibold text-blue-300/80 tracking-[0.22em] uppercase mt-0.5 truncate">
            Management
          </p>
        </div>
      </div>

      <!-- Mobile / Tablet Close Button -->
      <button
        type="button"
        @click="$emit('close-sidebar')"
        aria-label="Close sidebar"
        class="lg:hidden w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-white hover:bg-slate-800/90 ring-1 ring-inset ring-transparent hover:ring-slate-700/80 transition-all duration-150 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3B82F6]"
      >
        <X class="w-4 h-4" aria-hidden="true" />
      </button>
    </div>

    <!-- Navigation Menu -->
    <nav
      aria-label="Sidebar Navigation"
      class="relative z-10 flex-1 min-h-0 px-3 sm:px-3.5 py-3.5 space-y-1 custom-scrollbar overflow-y-auto overflow-x-hidden"
    >
      <router-link
        v-for="item in menuItems"
        :key="item.name"
        :to="item.route"
        :aria-current="isActiveRoute(item.route) ? 'page' : undefined"
        class="group relative flex items-center gap-3 min-h-[40px] px-3 py-2 rounded-xl text-[13.5px] font-medium transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3B82F6] focus-visible:ring-offset-1 focus-visible:ring-offset-[#0F172A]"
        :class="[
          isActiveRoute(item.route)
            ? 'bg-gradient-to-r from-[#2563EB] to-[#1D4ED8] text-white font-semibold shadow-[0_6px_16px_-6px_rgba(37,99,235,0.75)] ring-1 ring-inset ring-white/15'
            : 'text-slate-300/90 ring-1 ring-inset ring-transparent hover:bg-slate-800/75 hover:ring-slate-700/60 hover:text-white'
        ]"
        @click="$emit('close-sidebar')"
      >
        <!-- Active Left Indicator -->
        <span
          v-if="isActiveRoute(item.route)"
          class="absolute left-0 top-1/2 -translate-y-1/2 w-[3px] h-5 rounded-r-full bg-white/90"
          aria-hidden="true"
        ></span>

        <component
          :is="item.icon"
          :class="[
            'w-[18px] h-[18px] shrink-0 transition-colors duration-200',
            isActiveRoute(item.route)
              ? 'text-white'
              : 'text-slate-400 group-hover:text-blue-400'
          ]"
          aria-hidden="true"
        />
        <span class="min-w-0 leading-snug break-words">{{ item.name }}</span>
      </router-link>
    </nav>

    <!-- Bottom Actions (Profile & Logout Only - Settings Removed) -->
    <div class="relative z-10 shrink-0 px-3 sm:px-3.5 pt-3 pb-safe border-t border-slate-800/80 space-y-1 bg-[#0B1222]/85 backdrop-blur-sm">
      <router-link
        :to="`/${rolePrefix}/profile`"
        :aria-current="route.path.includes('/profile') ? 'page' : undefined"
        class="group relative flex items-center gap-3 min-h-[40px] px-3 py-2 rounded-xl text-[13.5px] font-medium transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#3B82F6] focus-visible:ring-offset-1 focus-visible:ring-offset-[#0B1222]"
        :class="[
          route.path.includes('/profile')
            ? 'bg-gradient-to-r from-[#2563EB] to-[#1D4ED8] text-white font-semibold shadow-[0_6px_16px_-6px_rgba(37,99,235,0.75)] ring-1 ring-inset ring-white/15'
            : 'text-slate-300/90 ring-1 ring-inset ring-transparent hover:bg-slate-800/75 hover:ring-slate-700/60 hover:text-white'
        ]"
        @click="$emit('close-sidebar')"
      >
        <span
          v-if="route.path.includes('/profile')"
          class="absolute left-0 top-1/2 -translate-y-1/2 w-[3px] h-5 rounded-r-full bg-white/90"
          aria-hidden="true"
        ></span>
        <User
          :class="[
            'w-[18px] h-[18px] shrink-0 transition-colors duration-200',
            route.path.includes('/profile')
              ? 'text-white'
              : 'text-slate-400 group-hover:text-blue-400'
          ]"
          aria-hidden="true"
        />
        <span class="min-w-0 leading-snug">Profile</span>
      </router-link>

      <button
        type="button"
        @click="handleLogout"
        class="group w-full flex items-center gap-3 min-h-[40px] px-3 py-2 rounded-xl text-[13.5px] font-medium text-slate-300/90 ring-1 ring-inset ring-transparent hover:bg-red-500/12 hover:ring-red-500/25 hover:text-red-300 active:scale-[0.99] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/60 focus-visible:ring-offset-1 focus-visible:ring-offset-[#0B1222]"
      >
        <LogOut class="w-[18px] h-[18px] shrink-0 text-slate-400 group-hover:text-red-400 transition-colors duration-200" aria-hidden="true" />
        <span class="min-w-0 leading-snug">Logout</span>
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'
import {
  LayoutDashboard, PlusCircle, FolderOpen,
  MapPin, Bell, MessageSquare, User, UserSearch,
  LogOut, Shield, Building2,
  Users, BarChart3, Megaphone,
  Activity, ClipboardList, FileText, UserPlus,
  HardHat, Briefcase, ListTodo, Wrench,
  CheckSquare, PieChart, Mail, X
} from 'lucide-vue-next'

defineProps({
  isOpen: {
    type: Boolean,
    default: false
  },
  userRole: {
    type: String,
    default: ''
  }
})

defineEmits(['close-sidebar'])

const router = useRouter()
const route = useRoute()

const isActiveRoute = (itemRoute) => route.path === itemRoute || route.path.startsWith(`${itemRoute}/`)

// SMART DETECTION: Automatically determine the role based on the current URL path
const currentRole = computed(() => {
  const path = route.path.toLowerCase();
  if (path.startsWith('/admin')) return 'Administrator';
  if (path.startsWith('/officer')) return 'Officer';
  if (path.startsWith('/worker')) return 'Worker';
  return 'Citizen'; // Default fallback
})

// Utility to get the URL prefix for Profile routing
const rolePrefix = computed(() => {
  switch (currentRole.value) {
    case 'Administrator': return 'admin';
    case 'Officer': return 'officer';
    case 'Worker': return 'worker';
    default: return 'citizen';
  }
})

// Centralized routing logic based on the auto-detected role
const menuItems = computed(() => {
  switch (currentRole.value) {
    case 'Administrator':
      return [
        { name: 'Dashboard', icon: LayoutDashboard, route: '/admin/dashboard' },
        { name: 'Department Management', icon: Building2, route: '/admin/departmentmanagement' },
        { name: 'Department Applications', icon: UserPlus, route: '/admin/departmentapplications' },
        { name: 'Complaint Management', icon: ClipboardList, route: '/admin/complaints' },
        { name: 'Officer Management', icon: Users, route: '/admin/officermanagement' },
        { name: 'Officer Details', icon: UserSearch, route: '/admin/officerdetails' },
        { name: 'System Analytics', icon: BarChart3, route: '/admin/systemanalytics' },
        { name: 'Announcements', icon: Megaphone, route: '/admin/announcements' },
        { name: 'Contact Messages', icon: Mail, route: '/admin/contactmessages' },
        { name: 'Activity Logs', icon: Activity, route: '/admin/activitylogs' },
        { name: 'Notifications', icon: Bell, route: '/admin/notifications' },
      ]

    case 'Officer':
      return [
        { name: 'Dashboard', icon: LayoutDashboard, route: '/officer/dashboard' },
        { name: 'Department Complaints', icon: ClipboardList, route: '/officer/complaints' },
        { name: 'Complaint Details', icon: FileText, route: '/officer/complaintdetails' },
        { name: 'Assign Worker', icon: UserPlus, route: '/officer/assign' },
        { name: 'Worker Management', icon: HardHat, route: '/officer/workers' },
        { name: 'Analytics & Reports', icon: PieChart, route: '/officer/analytics' },
        { name: 'Notifications', icon: Bell, route: '/officer/notifications' }
      ]

    case 'Worker':
      return [
        { name: 'Dashboard', icon: LayoutDashboard, route: '/worker/dashboard' },
        { name: 'Department Applications', icon: Briefcase, route: '/worker/departmentapplications' },
        { name: 'Assigned Tasks', icon: ListTodo, route: '/worker/tasks' },
        { name: 'Task Details', icon: FileText, route: '/worker/task' },
        { name: 'Update Complaint', icon: Wrench, route: '/worker/update' },
        { name: 'Completed Tasks', icon: CheckSquare, route: '/worker/completed' },
        { name: 'Notifications', icon: Bell, route: '/worker/notifications' }
      ]

    case 'Citizen':
    default:
      return [
        { name: 'Dashboard', icon: LayoutDashboard, route: '/citizen/dashboard' },
        { name: 'Submit Complaint', icon: PlusCircle, route: '/citizen/submit' },
        { name: 'My Complaints', icon: FolderOpen, route: '/citizen/complaints' },
        { name: 'Complaint Details', icon: FileText, route: '/citizen/complaintdetails' },
        { name: 'Complaint Tracking', icon: MapPin, route: '/citizen/track' },
        { name: 'Notifications', icon: Bell, route: '/citizen/notifications' },
        { name: 'Feedback', icon: MessageSquare, route: '/citizen/feedback' },
        { name: 'Activity', icon: Activity, route: '/citizen/activity' }
      ]
  }
})

const handleLogout = async () => {
  const token = localStorage.getItem('token')
  const refreshToken = localStorage.getItem('refresh_token')

  if (token) {
    try {
      await axios.post(
        'http://127.0.0.1:5000/api/logout',
        { refresh_token: refreshToken },
        { headers: { Authorization: `Bearer ${token}` } }
      )
    } catch (err) {
      // Ignore — clear local state regardless so the user isn't stuck.
    }
  }

  localStorage.removeItem('token')
  localStorage.removeItem('refresh_token')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

aside {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  background-image: radial-gradient(280px 180px at 0% 0%, rgba(37, 99, 235, 0.14), transparent 75%);
}

/* Dynamic viewport height matches DashboardLayout.vue on mobile browsers */
.sidebar-shell {
  height: 100vh;
  height: 100dvh;
}

/* Safe-area spacing above iOS/Android gesture bars */
.pb-safe {
  padding-bottom: max(0.75rem, env(safe-area-inset-bottom, 0px));
}

.custom-scrollbar {
  scrollbar-width: thin;
  scrollbar-color: rgba(71, 85, 105, 0.7) transparent;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}

.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}

.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #334155;
  border-radius: 9999px;
}

.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: #475569;
}

.backdrop-fade-enter-active,
.backdrop-fade-leave-active {
  transition: opacity 0.24s ease;
}

.backdrop-fade-enter-from,
.backdrop-fade-leave-to {
  opacity: 0;
}

@media (prefers-reduced-motion: reduce) {
  .backdrop-fade-enter-active,
  .backdrop-fade-leave-active {
    transition: none;
  }
}
</style>