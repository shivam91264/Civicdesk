<template>
  <div class="max-w-5xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Summary Cards -->
    <section
      aria-label="Activity summary"
      class="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4 lg:gap-5"
    >
      <div
        v-for="card in summaryCards"
        :key="card.title"
        class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col items-start gap-3 sm:flex-row sm:items-center sm:gap-3.5 group hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 min-w-0"
      >
        <div
          :class="[
            'w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200',
            card.iconBg
          ]"
        >
          <component :is="card.icon" :class="['w-5 h-5', card.iconColor]" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-xs sm:text-[13px] font-semibold text-slate-500 leading-snug break-words">
            {{ card.title }}
          </p>
          <p class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight leading-tight tabular-nums mt-0.5">
            {{ card.count }}
          </p>
        </div>
      </div>
    </section>

    <!-- Filter Bar -->
    <section
      aria-label="Filter activity"
      class="bg-white p-2 sm:p-2.5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80"
    >
      <div role="group" aria-label="Activity filters" class="grid grid-cols-2 sm:flex sm:flex-wrap gap-1.5 sm:gap-2">
        <button
          v-for="filter in filters"
          :key="filter.label"
          type="button"
          :aria-pressed="activeFilter === filter.label"
          @click="activeFilter = filter.label"
          :class="[
            'inline-flex items-center justify-center gap-2 px-3.5 sm:px-4 py-2.5 sm:py-2 min-h-[40px] text-xs sm:text-sm font-semibold rounded-xl transition-all duration-200 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-1',
            activeFilter === filter.label
              ? 'bg-[#2563EB] text-white shadow-sm'
              : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100/80'
          ]"
        >
          <component
            :is="filter.icon"
            :class="['w-3.5 h-3.5 shrink-0', activeFilter === filter.label ? 'text-blue-100' : 'text-slate-400']"
            aria-hidden="true"
          />
          <span>{{ filter.label }}</span>
        </button>
      </div>
    </section>

    <!-- Loading Skeleton -->
    <section
      v-if="isLoading"
      role="status"
      aria-busy="true"
      aria-label="Loading"
      class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden px-4 py-5 sm:px-6 sm:py-6"
    >
      <div v-for="n in 4" :key="n" class="flex items-stretch gap-3.5 sm:gap-4 group animate-pulse">
        <div class="flex flex-col items-center shrink-0 w-9 sm:w-10">
          <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-full bg-slate-200/80 shrink-0"></div>
          <span v-if="n < 4" class="w-px flex-1 bg-slate-200/70 my-1.5"></span>
        </div>
        <div class="flex-1 min-w-0 pb-4 sm:pb-5 group-last:pb-0">
          <div class="rounded-xl px-3.5 py-3 border border-slate-100 bg-slate-50/60 space-y-2">
            <div class="h-3.5 w-3/4 sm:w-1/2 rounded-md bg-slate-200/80"></div>
            <div class="h-3 w-1/2 sm:w-1/3 rounded-md bg-slate-200/60"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- Activity List -->
    <section
      v-else-if="filteredActivity.length > 0"
      aria-label="Activity timeline"
      class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden"
    >
      <div class="px-4 py-5 sm:px-6 sm:py-6">
        <div
          v-for="(event, idx) in filteredActivity"
          :key="event.id"
          class="relative flex items-stretch gap-3.5 sm:gap-4 group"
        >
          <!-- Timeline Icon & Self-Aligning Connector -->
          <div class="relative flex flex-col items-center shrink-0 w-9 sm:w-10">
            <div
              :class="[
                'relative z-10 flex h-9 w-9 sm:h-10 sm:w-10 shrink-0 items-center justify-center rounded-full shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-transform duration-200 group-hover:scale-105',
                event.iconBg,
                event.iconColor
              ]"
            >
              <component :is="event.icon" class="w-[18px] h-[18px] sm:w-5 sm:h-5" aria-hidden="true" />
            </div>
            <span
              v-if="idx < filteredActivity.length - 1"
              class="w-px flex-1 bg-slate-200/90 my-1.5 rounded-full"
              aria-hidden="true"
            ></span>
          </div>

          <!-- Event Details -->
          <div class="flex-1 min-w-0 pb-4 sm:pb-5 group-last:pb-0">
            <div class="rounded-xl px-3 py-2.5 sm:px-4 sm:py-3 border border-slate-100 bg-slate-50/45 group-hover:bg-slate-50/90 group-hover:border-slate-200/80 transition-colors min-w-0">
              <p class="text-sm font-semibold text-slate-900 leading-snug break-words">
                {{ event.description }}
              </p>
              <p class="text-xs text-slate-500 font-medium mt-1.5 flex items-center flex-wrap gap-1.5 tabular-nums">
                <Clock class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span>{{ event.date }}<span v-if="event.time"> • {{ event.time }}</span></span>
              </p>
              <button
                v-if="event.complaintId"
                type="button"
                @click="goToComplaint(event.complaintId)"
                class="mt-2.5 inline-flex items-center gap-1 px-2.5 py-1 min-h-[28px] rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 hover:bg-[#2563EB] hover:text-white text-xs font-mono font-semibold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <span>{{ event.complaintId }}</span>
                <ChevronRight class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Empty State -->
    <section
      v-else
      class="text-center py-14 sm:py-20 px-5 sm:px-6 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80"
    >
      <div class="w-16 h-16 bg-slate-50 ring-1 ring-inset ring-slate-200/80 rounded-2xl flex items-center justify-center mx-auto mb-4">
        <Activity class="w-7 h-7 text-slate-400" aria-hidden="true" />
      </div>
      <h3 class="text-lg font-bold text-slate-900 tracking-tight">No Activity Yet</h3>
      <p class="text-sm sm:text-[15px] text-slate-500 mt-1.5 max-w-md mx-auto leading-relaxed">
        Your account activity — logins, complaints, profile changes — will show up here.
      </p>
    </section>

  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import {
  Activity, ClipboardList, Star, UserCog, UserPlus,
  LogIn, LogOut, KeyRound, Camera, Mail, Clock, ChevronRight
} from 'lucide-vue-next'

const router = useRouter()
const isLoading = ref(true)
const activeFilter = ref('All')

// Same mapping used on Dashboard.vue — kept in sync with the backend's
// ACTIVITY_TYPES set in api_auth_utils.py.
const ACTIVITY_META = {
  register:                 { icon: UserPlus,      bg: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       color: 'text-[#2563EB]', group: 'Account' },
  login:                    { icon: LogIn,         bg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', color: 'text-emerald-600', group: 'Account' },
  logout:                   { icon: LogOut,        bg: 'bg-slate-100 ring-1 ring-inset ring-slate-500/15',    color: 'text-slate-500',   group: 'Account' },
  password_changed:         { icon: KeyRound,      bg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     color: 'text-amber-600',   group: 'Account' },
  password_reset_requested: { icon: Mail,          bg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     color: 'text-amber-600',   group: 'Account' },
  password_reset_completed: { icon: KeyRound,      bg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', color: 'text-emerald-600', group: 'Account' },
  profile_updated:          { icon: UserCog,       bg: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   color: 'text-purple-600',  group: 'Profile' },
  profile_photo_updated:    { icon: Camera,        bg: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   color: 'text-purple-600',  group: 'Profile' },
  profile_photo_removed:    { icon: Camera,        bg: 'bg-slate-100 ring-1 ring-inset ring-slate-500/15',    color: 'text-slate-500',   group: 'Profile' },
  complaint_submitted:      { icon: ClipboardList, bg: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       color: 'text-[#2563EB]', group: 'Complaints' },
  feedback_submitted:       { icon: Star,          bg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     color: 'text-amber-600',   group: 'Complaints' },
  default:                  { icon: Clock,         bg: 'bg-slate-100 ring-1 ring-inset ring-slate-500/15',    color: 'text-slate-500',   group: 'Account' },
}

const filters = [
  { label: 'All',        icon: Activity },
  { label: 'Complaints', icon: ClipboardList },
  { label: 'Profile',    icon: UserCog },
  { label: 'Account',    icon: KeyRound },
]

const summaryCards = ref([
  { title: 'All Activity', count: 0, icon: Activity,      iconBg: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       iconColor: 'text-[#2563EB]' },
  { title: 'Complaints',   count: 0, icon: ClipboardList, iconBg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', iconColor: 'text-[#22C55E]' },
  { title: 'Profile',      count: 0, icon: UserCog,       iconBg: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   iconColor: 'text-purple-600' },
  { title: 'Account',      count: 0, icon: KeyRound,      iconBg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     iconColor: 'text-amber-600' },
])

const allActivity = ref([])

// The backend doesn't support server-side group filtering (only a single
// ?type=), so — same approach as Notifications.vue — filtering happens
// client-side across the fetched batch.
const filteredActivity = computed(() => {
  if (activeFilter.value === 'All') return allActivity.value
  return allActivity.value.filter(a => a.group === activeFilter.value)
})

const fetchActivity = async () => {
  isLoading.value = true
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/activity?limit=100', {
      headers: { Authorization: `Bearer ${token}` }
    })

    allActivity.value = (data.activity || []).map(a => {
      const meta = ACTIVITY_META[a.type] || ACTIVITY_META.default
      const dt = a.created_at ? new Date(a.created_at) : null
      return {
        id: a.id,
        description: a.description,
        complaintId: a.complaint_id,
        date: dt ? dt.toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' }) : '',
        time: dt ? dt.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' }) : '',
        icon: meta.icon,
        iconBg: meta.bg,
        iconColor: meta.color,
        group: meta.group,
      }
    })

    summaryCards.value[0].count = allActivity.value.length
    summaryCards.value[1].count = allActivity.value.filter(a => a.group === 'Complaints').length
    summaryCards.value[2].count = allActivity.value.filter(a => a.group === 'Profile').length
    summaryCards.value[3].count = allActivity.value.filter(a => a.group === 'Account').length
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    console.error('Activity fetch error:', err)
  } finally {
    isLoading.value = false
  }
}

const goToComplaint = (complaintId) => {
  const rawId = parseInt(complaintId.replace('CMP-', ''), 10)
  router.push(`/citizen/complaintdetails/${rawId}`)
}

onMounted(fetchActivity)
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}
</style>