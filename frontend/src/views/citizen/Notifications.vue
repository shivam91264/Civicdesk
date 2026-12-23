<template>
  <div class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Summary Cards -->
    <section aria-label="Notification summary" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
      <div
        v-for="card in summaryCards"
        :key="card.title"
        class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-4 transition-all duration-200 hover:shadow-md hover:border-blue-300/80 hover:-translate-y-0.5 min-w-0 group"
      >
        <div
          :class="[
            'w-12 h-12 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset group-hover:scale-105 transition-transform duration-200',
            card.iconBg
          ]"
        >
          <component :is="card.icon" :class="['w-6 h-6', card.iconColor]" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-xs sm:text-sm font-medium text-slate-500 truncate">{{ card.title }}</p>
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-tight leading-tight tabular-nums mt-0.5">
            {{ card.count }}
          </p>
        </div>
      </div>
    </section>

    <!-- Filter & Action Bar -->
    <section
      aria-label="Filter notifications"
      class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden"
    >
      <div class="h-1 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-4 sm:p-5 flex flex-col lg:flex-row gap-3.5 sm:gap-4 items-stretch lg:items-center justify-between">
        <div class="flex flex-wrap gap-2 w-full lg:w-auto min-w-0">
          <button
            v-for="filter in filters"
            :key="filter"
            type="button"
            :aria-pressed="activeFilter === filter"
            @click="activeFilter = filter"
            :class="[
              'min-h-[38px] px-3.5 sm:px-4 py-2 text-xs sm:text-sm font-semibold rounded-xl transition-all duration-200 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
              activeFilter === filter
                ? 'bg-[#2563EB] text-white shadow-sm'
                : 'bg-slate-50/80 text-slate-600 ring-1 ring-inset ring-slate-200/70 hover:bg-slate-100 hover:text-slate-900'
            ]"
          >
            {{ filter }}
          </button>
        </div>
        <div class="flex w-full lg:w-auto shrink-0">
          <button
            type="button"
            @click="markAllRead"
            class="w-full lg:w-auto min-h-[42px] inline-flex items-center justify-center gap-2 px-4 py-2.5 bg-slate-50 hover:bg-blue-50 text-slate-700 hover:text-[#2563EB] border border-slate-200/90 hover:border-blue-200 text-sm font-semibold rounded-xl transition-all duration-200 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <Check class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>Mark All Read</span>
          </button>
        </div>
      </div>
    </section>

    <!-- Loading Skeleton -->
    <div
      v-if="isLoading"
      role="status"
      aria-busy="true"
      class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 space-y-3.5"
    >
      <div class="flex items-center gap-2 text-xs font-semibold text-slate-500">
        <Loader2 class="w-4 h-4 animate-spin text-[#2563EB] shrink-0" aria-hidden="true" />
        <span>Loading notifications...</span>
      </div>
      <div v-for="n in 4" :key="n" class="flex items-start gap-4 p-4 rounded-xl bg-slate-50/80 animate-pulse">
        <div class="w-10 h-10 rounded-xl bg-slate-200/80 shrink-0"></div>
        <div class="flex-1 space-y-2 min-w-0">
          <div class="flex justify-between gap-4">
            <div class="h-4 w-48 max-w-full rounded bg-slate-200/80"></div>
            <div class="h-3 w-24 rounded bg-slate-200/60 hidden sm:block shrink-0"></div>
          </div>
          <div class="h-3.5 w-11/12 rounded bg-slate-200/60"></div>
          <div class="h-3.5 w-2/3 rounded bg-slate-200/50"></div>
        </div>
      </div>
    </div>

    <!-- Notification List -->
    <section v-else-if="filteredNotifications.length > 0" aria-label="Notifications list" class="space-y-3">
      <div
        v-for="note in filteredNotifications"
        :key="note.id"
        role="button"
        tabindex="0"
        @click="openDrawer(note)"
        @keydown.enter.prevent="openDrawer(note)"
        @keydown.space.prevent="openDrawer(note)"
        :class="[
          'group p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] flex items-start gap-3.5 sm:gap-4 cursor-pointer transition-all duration-200 hover:shadow-md min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
          note.isRead
            ? 'bg-white border border-slate-200/80 hover:border-slate-300'
            : 'bg-blue-50/25 border-y border-r border-blue-200/75 border-l-4 border-l-[#2563EB] hover:bg-blue-50/40 hover:border-blue-300/80'
        ]"
      >
        <div
          :class="[
            'w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset group-hover:scale-105 transition-transform duration-200 mt-0.5',
            note.iconBg
          ]"
        >
          <component :is="note.icon" :class="['w-5 h-5', note.iconColor]" aria-hidden="true" />
        </div>

        <div class="flex-1 min-w-0">
          <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-1 sm:gap-4">
            <div class="min-w-0">
              <div class="flex items-center gap-2 min-w-0">
                <h4
                  :class="[
                    'text-sm sm:text-[15px] leading-snug break-words group-hover:text-[#2563EB] transition-colors',
                    note.isRead ? 'font-semibold text-slate-900' : 'font-bold text-slate-900'
                  ]"
                >
                  {{ note.title }}
                </h4>
                <span
                  v-if="!note.isRead"
                  class="w-2 h-2 rounded-full bg-[#2563EB] shrink-0"
                  aria-hidden="true"
                ></span>
              </div>
              <p class="text-xs sm:text-sm text-slate-600 mt-1 leading-relaxed break-words">
                {{ note.message }}
              </p>
            </div>
            <span class="text-[11px] sm:text-xs text-slate-400 font-medium sm:whitespace-nowrap shrink-0 tabular-nums mt-0.5">
              {{ note.time }}
            </span>
          </div>

          <div
            v-if="note.complaintId !== 'SYS'"
            class="flex flex-wrap items-center justify-between gap-2 mt-3.5 pt-3 border-t border-slate-100/90"
          >
            <span class="text-[11px] font-bold uppercase tracking-wider text-slate-600 bg-slate-100 ring-1 ring-inset ring-slate-200/80 px-2.5 py-0.5 rounded-md font-mono tabular-nums">
              {{ note.complaintId }}
            </span>
            <button
              type="button"
              @click.stop="goToComplaint(note)"
              @keydown.enter.stop
              @keydown.space.stop
              class="inline-flex items-center gap-1 text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1.5 py-0.5"
            >
              <span>View Complaint</span>
              <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- Empty State -->
    <div
      v-else
      class="text-center py-16 sm:py-20 px-5 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)]"
    >
      <div class="w-16 h-16 bg-slate-50 ring-1 ring-inset ring-slate-200/90 rounded-2xl flex items-center justify-center mx-auto mb-4">
        <Bell class="w-8 h-8 text-slate-400" aria-hidden="true" />
      </div>
      <h3 class="text-lg font-bold text-slate-900 tracking-tight">No Notifications Yet</h3>
      <p class="text-sm text-slate-500 mt-1.5 max-w-sm mx-auto leading-relaxed">
        You will receive updates about your complaints here.
      </p>
    </div>
  </div>

  <!-- Details Drawer -->
  <transition name="drawer">
    <div
      v-if="selectedNotification"
      role="dialog"
      aria-modal="true"
      class="fixed inset-0 z-50 flex justify-end font-sans"
    >
      <div
        class="absolute inset-0 bg-slate-900/45 backdrop-blur-[2px]"
        @click="selectedNotification = null"
      ></div>
      <aside class="drawer-panel relative z-10 bg-white w-full max-w-md shadow-2xl h-full flex flex-col border-l border-slate-200/80">
        <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] shrink-0" aria-hidden="true"></div>

        <div class="p-5 sm:p-7 flex-1 overflow-y-auto min-h-0">
          <div class="flex items-center justify-between gap-3 mb-6">
            <div
              :class="[
                'w-11 h-11 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset',
                selectedNotification.iconBg
              ]"
            >
              <component :is="selectedNotification.icon" :class="['w-5 h-5', selectedNotification.iconColor]" aria-hidden="true" />
            </div>
            <button
              type="button"
              aria-label="Close"
              @click="selectedNotification = null"
              class="p-2 text-slate-500 hover:text-slate-900 hover:bg-slate-100 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight leading-snug break-words mb-2">
            {{ selectedNotification.title }}
          </h2>
          <p class="text-xs font-medium text-slate-400 tabular-nums mb-5">
            {{ selectedNotification.time }}
          </p>

          <div
            v-if="selectedNotification.complaintId !== 'SYS'"
            class="bg-blue-50/80 ring-1 ring-inset ring-blue-600/15 px-4 py-3 rounded-xl mb-5"
          >
            <p class="text-sm text-[#2563EB] font-semibold font-mono tabular-nums break-words">
              Complaint #{{ selectedNotification.complaintId }}
            </p>
          </div>

          <p class="text-sm sm:text-[15px] text-slate-600 leading-relaxed whitespace-pre-line break-words">
            {{ selectedNotification.message }}
          </p>
        </div>

        <div class="p-5 sm:p-6 border-t border-slate-100 bg-slate-50/60 flex flex-col sm:flex-row gap-2.5 sm:gap-3 shrink-0">
          <button
            v-if="selectedNotification.complaintId !== 'SYS'"
            type="button"
            @click="goToComplaint(selectedNotification)"
            class="flex-1 min-h-[44px] px-4 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow transition-all duration-200 inline-flex items-center justify-center gap-1.5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
          >
            <span>View Complaint</span>
            <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
          </button>
          <button
            type="button"
            @click="selectedNotification = null"
            class="min-h-[44px] px-5 py-2.5 bg-white hover:bg-slate-50 border border-slate-200 hover:border-slate-300 text-slate-700 rounded-xl text-sm font-semibold transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            :class="{ 'flex-1': selectedNotification.complaintId === 'SYS' }"
          >
            Close
          </button>
        </div>
      </aside>
    </div>
  </transition>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import {
  Bell, CheckCircle, AlertCircle, Clock,
  MessageSquare, User, Shield, SearchX, X,
  Check, Mail, Zap, ClipboardList, Star, UserPlus,
  ChevronRight, Loader2
} from 'lucide-vue-next'

const router = useRouter()
const activeFilter = ref('All')
const selectedNotification = ref(null)
const isLoading = ref(true)

const summaryCards = ref([
  { title: 'All', count: 0, icon: Bell, iconBg: 'bg-blue-50 ring-blue-600/15', iconColor: 'text-[#2563EB]' },
  { title: 'Unread', count: 0, icon: Mail, iconBg: 'bg-amber-50 ring-amber-600/15', iconColor: 'text-amber-600' },
  { title: 'Read', count: 0, icon: CheckCircle, iconBg: 'bg-emerald-50 ring-emerald-600/15', iconColor: 'text-[#22C55E]' },
  { title: 'System', count: 0, icon: Shield, iconBg: 'bg-red-50 ring-red-600/15', iconColor: 'text-red-600' },
])

const filters = ['All', 'Unread', 'Complaint Updates', 'System Messages']

const NOTIF_META = {
  submitted: { icon: ClipboardList, bg: 'bg-blue-50 ring-blue-600/15',       color: 'text-[#2563EB]' },
  verified:  { icon: CheckCircle,   bg: 'bg-teal-50 ring-teal-600/15',       color: 'text-teal-600' },
  assigned:  { icon: UserPlus,      bg: 'bg-purple-50 ring-purple-600/15',   color: 'text-purple-600' },
  resolved:  { icon: Star,          bg: 'bg-emerald-50 ring-emerald-600/15', color: 'text-emerald-600' },
  system:    { icon: Shield,        bg: 'bg-red-50 ring-red-600/15',         color: 'text-red-600' },
  default:   { icon: Bell,          bg: 'bg-slate-100 ring-slate-500/15',    color: 'text-slate-500' },
}

const allNotifications = ref([])

const filteredNotifications = computed(() => {
  if (activeFilter.value === 'All') return allNotifications.value
  if (activeFilter.value === 'Unread') return allNotifications.value.filter(n => !n.isRead)
  if (activeFilter.value === 'Complaint Updates') return allNotifications.value.filter(n => n.complaintId !== 'SYS')
  if (activeFilter.value === 'System Messages') return allNotifications.value.filter(n => n.complaintId === 'SYS')
  return allNotifications.value
})

const fetchNotifications = async () => {
  isLoading.value = true
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/notifications', {
      headers: { Authorization: `Bearer ${token}` }
    })
    allNotifications.value = data.notifications.map(n => {
      const isSystem = !n.complaint_id
      const meta = NOTIF_META[n.type] || (isSystem ? NOTIF_META.system : NOTIF_META.default)
      return {
        id: n.id,
        title: n.title,
        message: n.message,
        complaintId: n.complaint_id || 'SYS',
        time: new Date(n.created_at).toLocaleString(),
        isRead: n.is_read,
        icon: meta.icon,
        iconBg: meta.bg,
        iconColor: meta.color,
      }
    })

    summaryCards.value[0].count = data.summary.all
    summaryCards.value[1].count = data.summary.unread
    summaryCards.value[2].count = data.summary.read
    summaryCards.value[3].count = allNotifications.value.filter(n => n.complaintId === 'SYS').length
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
  } finally { isLoading.value = false }
}

const openDrawer = async (note) => {
  selectedNotification.value = note
  if (!note.isRead) {
    try {
      const token = localStorage.getItem('token')
      await axios.patch(
        `http://127.0.0.1:5000/api/citizen/notifications/${note.id}/read`,
        {},
        { headers: { Authorization: `Bearer ${token}` } }
      )
      note.isRead = true
      summaryCards.value[1].count = Math.max(0, summaryCards.value[1].count - 1)
      summaryCards.value[2].count += 1
    } catch (err) { console.error(err) }
  }
}

const markAllRead = async () => {
  try {
    const token = localStorage.getItem('token')
    await axios.patch(
      'http://127.0.0.1:5000/api/citizen/notifications/read-all',
      {},
      { headers: { Authorization: `Bearer ${token}` } }
    )
    allNotifications.value.forEach(n => n.isRead = true)
    summaryCards.value[1].count = 0
    summaryCards.value[2].count = summaryCards.value[0].count
  } catch (err) { console.error(err) }
}

const goToComplaint = (note) => {
  if (note.complaintId === 'SYS') return
  const rawId = parseInt(note.complaintId.replace('CMP-', ''), 10)
  router.push(`/citizen/complaintdetails/${rawId}`)
}

onMounted(fetchNotifications)
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.animate-fade-in {
  animation: fadeIn 0.3s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.drawer-enter-active,
.drawer-leave-active {
  transition: opacity 0.25s ease;
}

.drawer-enter-active .drawer-panel,
.drawer-leave-active .drawer-panel {
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

.drawer-enter-from,
.drawer-leave-to {
  opacity: 0;
}

.drawer-enter-from .drawer-panel,
.drawer-leave-to .drawer-panel {
  transform: translateX(100%);
}
</style>