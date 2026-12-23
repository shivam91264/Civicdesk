<template>
  <div class="w-full max-w-[1200px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Header -->
    <header class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 min-w-0">
      <div class="min-w-0">
        <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-1.5 text-xs sm:text-[13px] font-medium text-slate-500 mb-2">
          <router-link
            to="/worker/dashboard"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Dashboard
          </router-link>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Notifications</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <Bell class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Notifications
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Stay updated on task assignments and status changes.
            </p>
          </div>
        </div>
      </div>

      <button
        v-if="unreadCount > 0"
        type="button"
        @click="markAllRead"
        class="w-full sm:w-auto min-h-[40px] px-4 py-2 bg-white hover:bg-blue-50/70 active:scale-[0.98] border border-slate-200/90 hover:border-blue-200 text-slate-700 hover:text-[#1E40AF] text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
      >
        <CheckCircle class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
        <span>Mark All Read</span>
      </button>
    </header>

    <!-- Summary Cards -->
    <section aria-label="Notification Summary" class="stats-grid grid grid-cols-2 sm:grid-cols-3 gap-3 sm:gap-4">
      <article class="group relative col-span-2 sm:col-span-1 bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center sm:flex-col sm:items-start justify-between gap-3 min-w-0 overflow-hidden hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
          aria-hidden="true"
        >
          <Bell class="w-5 h-5" />
        </div>
        <div class="min-w-0 flex-1 sm:flex-none text-right sm:text-left">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums">
            {{ notifications.length }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Total</p>
        </div>
      </article>

      <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-amber-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
          aria-hidden="true"
        >
          <Clock class="w-5 h-5" />
        </div>
        <div class="min-w-0">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
            {{ unreadCount }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Unread</p>
        </div>
      </article>

      <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-red-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-red-500 via-red-600 to-rose-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
          aria-hidden="true"
        >
          <AlertTriangle class="w-5 h-5" />
        </div>
        <div class="min-w-0">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
            {{ emergencyCount }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Emergency</p>
        </div>
      </article>
    </section>

    <!-- Tabs -->
    <div
      role="tablist"
      aria-label="Filter notifications"
      class="flex sm:inline-flex gap-1.5 bg-white p-1.5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05)] w-full sm:w-fit"
    >
      <button
        v-for="tab in tabs"
        :key="tab"
        type="button"
        role="tab"
        :aria-selected="activeTab === tab"
        @click="activeTab = tab"
        class="flex-1 sm:flex-none min-h-[38px] px-5 py-2 rounded-xl text-sm font-bold transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
        :class="activeTab === tab
          ? 'bg-[#2563EB] text-white shadow-sm'
          : 'text-slate-600 hover:text-slate-900 hover:bg-slate-50'"
      >
        {{ tab }}
      </button>
    </div>

    <!-- Loading State -->
    <div
      v-if="loading"
      role="status"
      aria-live="polite"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-16 flex flex-col items-center justify-center text-center"
    >
      <div class="w-12 h-12 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3">
        <Loader2 class="w-6 h-6 animate-spin motion-reduce:animate-none" aria-hidden="true" />
      </div>
      <p class="text-sm font-medium text-slate-500">Loading notifications…</p>
    </div>

    <!-- Error State -->
    <div
      v-else-if="loadError"
      role="alert"
      class="bg-red-50/90 border border-red-200/80 rounded-2xl p-6 sm:p-8 text-center shadow-sm flex flex-col items-center gap-3"
    >
      <div class="w-12 h-12 rounded-2xl bg-white text-red-500 ring-1 ring-inset ring-red-200 flex items-center justify-center shadow-sm">
        <AlertCircle class="w-6 h-6" aria-hidden="true" />
      </div>
      <p class="text-sm font-semibold text-red-700 max-w-md break-words">{{ loadError }}</p>
      <button
        type="button"
        @click="loadNotifications"
        class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Empty State -->
    <div
      v-else-if="filteredNotifications.length === 0"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-14 text-center"
    >
      <div class="w-14 h-14 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3.5">
        <Bell class="w-6 h-6 text-slate-300" aria-hidden="true" />
      </div>
      <p class="text-sm font-semibold text-slate-500">Nothing here.</p>
    </div>

    <!-- Notification Feed -->
    <section
      v-else
      aria-label="Notifications List"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] divide-y divide-slate-100 overflow-hidden"
    >
      <article
        v-for="note in filteredNotifications"
        :key="note.id"
        class="p-3.5 sm:p-5 flex items-start gap-3 sm:gap-4 border-l-[3px] transition-colors duration-150 min-w-0"
        :class="note.is_read
          ? 'border-l-transparent bg-white hover:bg-slate-50/80'
          : 'border-l-[#2563EB] bg-blue-50/40 hover:bg-blue-50/65'"
      >
        <!-- Type Icon Tile -->
        <div
          :class="[
            'w-9 h-9 sm:w-10 sm:h-10 rounded-xl ring-1 ring-inset flex items-center justify-center shrink-0 mt-0.5 shadow-[0_1px_2px_rgba(15,23,42,0.04)]',
            typeStyle(note.type).bg,
            typeStyle(note.type).color,
            typeStyle(note.type).ring
          ]"
          aria-hidden="true"
        >
          <component :is="typeStyle(note.type).icon" class="w-4 h-4 sm:w-5 sm:h-5" />
        </div>

        <!-- Body -->
        <div class="flex-1 min-w-0">
          <div class="flex items-start justify-between gap-2.5 min-w-0">
            <h2
              class="text-sm sm:text-[15px] leading-snug break-words"
              :class="note.is_read ? 'font-bold text-slate-800' : 'font-extrabold text-slate-900'"
            >
              {{ note.title }}
            </h2>
            <span
              v-if="!note.is_read"
              title="Unread"
              aria-label="Unread"
              class="w-2.5 h-2.5 rounded-full bg-[#2563EB] ring-4 ring-blue-100 shrink-0 mt-1.5"
            ></span>
          </div>

          <p class="text-xs sm:text-sm text-slate-600 mt-1 leading-relaxed break-words">
            {{ note.message }}
          </p>

          <!-- Meta & Actions Row -->
          <div class="flex flex-wrap items-center gap-x-3 gap-y-2 mt-3">
            <time
              :datetime="note.created_at"
              class="inline-flex items-center gap-1 text-[11px] sm:text-xs text-slate-400 font-medium tabular-nums"
            >
              <Clock class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
              <span>{{ formatDate(note.created_at) }}</span>
            </time>

            <router-link
              v-if="note.complaint_id"
              :to="`/worker/task/${note.complaint_id}`"
              class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-50/90 hover:bg-blue-100/90 text-[#2563EB] hover:text-[#1E40AF] ring-1 ring-inset ring-blue-600/15 text-[11px] sm:text-xs font-bold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span>View Task</span>
              <ChevronRight class="w-3 h-3 shrink-0" aria-hidden="true" />
            </router-link>

            <button
              v-if="!note.is_read"
              type="button"
              @click="markRead(note)"
              class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white hover:bg-slate-100 text-slate-600 hover:text-slate-900 border border-slate-200/90 text-[11px] sm:text-xs font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <Check class="w-3 h-3 shrink-0" aria-hidden="true" />
              <span>Mark Read</span>
            </button>
          </div>
        </div>
      </article>
    </section>

  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import {
  Bell, CheckCircle, AlertTriangle, Clock, Activity, MessageSquare,
  Info, ChevronRight, Loader2, AlertCircle, RefreshCw, Check
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const loading = ref(true)
const loadError = ref('')
const notifications = ref([])
const activeTab = ref('All')

const tabs = ['All', 'Unread']

const unreadCount = computed(() => notifications.value.filter(n => !n.is_read).length)
const emergencyCount = computed(() => notifications.value.filter(n => n.type === 'emergency' || n.title?.toLowerCase().includes('emergency')).length)

const filteredNotifications = computed(() => {
  if (activeTab.value === 'Unread') return notifications.value.filter(n => !n.is_read)
  return notifications.value
})

function typeStyle(type) {
  const map = {
    resolved: { icon: CheckCircle, bg: 'bg-emerald-50', color: 'text-emerald-600', ring: 'ring-emerald-600/15' },
    status_updated: { icon: Activity, bg: 'bg-purple-50', color: 'text-purple-600', ring: 'ring-purple-600/15' },
    assigned: { icon: Bell, bg: 'bg-blue-50', color: 'text-[#2563EB]', ring: 'ring-blue-600/15' },
    emergency: { icon: AlertTriangle, bg: 'bg-red-50', color: 'text-red-600', ring: 'ring-red-600/15' },
    system: { icon: Info, bg: 'bg-slate-100', color: 'text-slate-600', ring: 'ring-slate-500/15' },
  }
  return map[type] || { icon: MessageSquare, bg: 'bg-slate-100', color: 'text-slate-600', ring: 'ring-slate-500/15' }
}

function formatDate(iso) {
  if (!iso) return ''
  return new Date(iso).toLocaleString('en-IN', { day: '2-digit', month: 'short', hour: '2-digit', minute: '2-digit' })
}

async function loadNotifications() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/notifications`, { headers: authHeaders() })
    notifications.value = data.notifications || []
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load notifications.'
  } finally {
    loading.value = false
  }
}

async function markRead(note) {
  try {
    await axios.patch(`${API_BASE}/worker/notifications/${note.id}/read`, {}, { headers: authHeaders() })
    note.is_read = true
  } catch (err) {
    // Non-fatal — leave it unread in the UI if the request fails.
  }
}

async function markAllRead() {
  try {
    await axios.patch(`${API_BASE}/worker/notifications/read-all`, {}, { headers: authHeaders() })
    notifications.value.forEach(n => n.is_read = true)
  } catch (err) {
    // Non-fatal.
  }
}

onMounted(loadNotifications)
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Stack all 3 summary cards cleanly on very small phones (320px) */
@media (max-width: 349px) {
  .stats-grid {
    grid-template-columns: minmax(0, 1fr);
  }
  .stats-grid > :first-child {
    grid-column: span 1 / span 1;
  }
}

.animate-fade-in {
  animation: fadeIn 0.3s ease-out forwards;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(5px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
  }
}
</style>