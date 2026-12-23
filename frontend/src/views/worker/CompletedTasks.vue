<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Header & Breadcrumbs -->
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
          <span class="text-slate-900 font-semibold" aria-current="page">Completed Tasks</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <CheckCircle class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Completed Tasks
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Review completed work and citizen feedback.
            </p>
          </div>
        </div>
      </div>
    </header>

    <!-- Summary Cards -->
    <section aria-label="Completed Tasks Summary" class="stats-grid grid grid-cols-2 sm:grid-cols-3 gap-3 sm:gap-4">
      <article class="group relative col-span-2 sm:col-span-1 bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center sm:flex-col sm:items-start justify-between gap-3 min-w-0 overflow-hidden hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
          aria-hidden="true"
        >
          <CheckCircle class="w-5 h-5" />
        </div>
        <div class="min-w-0 flex-1 sm:flex-none text-right sm:text-left">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums">
            {{ tasks.length }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Total Completed</p>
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
            {{ avgTimeTaken }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 leading-tight break-words">Avg Completion Time</p>
        </div>
      </article>

      <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-yellow-300/90 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-yellow-400 via-amber-400 to-amber-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-yellow-50 text-yellow-600 ring-1 ring-inset ring-yellow-500/20 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
          aria-hidden="true"
        >
          <Star class="w-5 h-5" />
        </div>
        <div class="min-w-0">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
            {{ avgRating }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 leading-tight break-words">Avg Citizen Rating</p>
        </div>
      </article>
    </section>

    <!-- Toolbar -->
    <section
      aria-label="Search and Sort"
      class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] flex flex-col sm:flex-row gap-3 justify-between sm:items-center"
    >
      <div class="relative w-full sm:flex-1 sm:max-w-sm min-w-0">
        <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        <input
          v-model="filters.search"
          type="text"
          placeholder="Search ID, title, or area..."
          aria-label="Search completed tasks"
          class="w-full h-10 pl-10 pr-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
        />
      </div>

      <div class="relative w-full sm:w-48 shrink-0">
        <select
          v-model="filters.sort"
          aria-label="Sort completed tasks"
          class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 font-medium text-sm rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
        >
          <option value="Newest">Newest First</option>
          <option value="Rating">Highest Rated</option>
        </select>
        <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
      </div>
    </section>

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
      <p class="text-sm font-medium text-slate-500">Loading completed tasks…</p>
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
        @click="loadCompletedTasks"
        class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Empty State -->
    <div
      v-else-if="filteredTasks.length === 0"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-14 text-center"
    >
      <div class="w-14 h-14 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3.5">
        <CheckCircle class="w-6 h-6 text-slate-300" aria-hidden="true" />
      </div>
      <p class="text-sm font-semibold text-slate-500">No completed tasks found.</p>
    </div>

    <!-- Completed Tasks Grid -->
    <section v-else aria-label="Completed Tasks List" class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4 sm:gap-5">
      <article
        v-for="task in filteredTasks"
        :key="task.id"
        class="group relative flex flex-col h-full min-w-0 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden hover:border-blue-300/70 hover:shadow-[0_12px_28px_-14px_rgba(15,23,42,0.16)] hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200"
      >
        <!-- Top Accent Hairline on Hover -->
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          :class="task.status === 'Closed' ? 'from-slate-300 via-slate-400 to-slate-500' : 'from-emerald-400 via-emerald-500 to-teal-500'"
          aria-hidden="true"
        ></div>

        <!-- Card Body -->
        <div class="p-4 sm:p-5 flex-1 flex flex-col min-w-0">
          <!-- Badges Row -->
          <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
            <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 text-slate-700 ring-1 ring-inset ring-slate-200/80 font-mono text-[10px] font-bold uppercase tracking-wider tabular-nums">
              {{ task.id }}
            </span>
            <span
              class="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset"
              :class="task.status === 'Closed'
                ? 'bg-slate-100 text-slate-700 ring-slate-500/20'
                : 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'"
            >
              {{ task.status }}
            </span>
          </div>

          <!-- Title -->
          <h3 class="font-extrabold text-[15px] sm:text-base text-slate-900 leading-snug group-hover:text-[#2563EB] transition-colors break-words mb-3.5">
            {{ task.title }}
          </h3>

          <!-- Metadata Panel -->
          <div class="p-3 rounded-xl bg-slate-50/75 border border-slate-100 space-y-2 text-xs text-slate-600 mb-4">
            <p class="flex items-start gap-1.5 min-w-0">
              <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="leading-snug break-words">{{ task.area }}</span>
            </p>
            <div class="flex flex-wrap items-center justify-between gap-x-3 gap-y-1.5 pt-2 border-t border-slate-200/60">
              <span class="flex items-center gap-1.5 min-w-0">
                <Building class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ task.category }}</span>
              </span>
              <span class="flex items-center gap-1.5 shrink-0 tabular-nums text-slate-500 font-medium">
                <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span>{{ formatDate(task.updated_at) }}</span>
              </span>
            </div>
          </div>

          <!-- Citizen Feedback Section -->
          <div class="mt-auto">
            <template v-if="task.rating">
              <div
                class="flex items-center gap-0.5 mb-2"
                role="img"
                :aria-label="`Rated ${task.rating} out of 5 stars`"
              >
                <Star
                  v-for="i in 5"
                  :key="i"
                  class="w-4 h-4 shrink-0"
                  :class="i <= task.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-200 fill-slate-200'"
                  aria-hidden="true"
                />
              </div>
              <p
                v-if="task.feedback_comment"
                class="text-xs text-slate-600 italic leading-relaxed bg-amber-50/45 border border-amber-100/80 border-l-2 border-l-amber-400 rounded-r-xl px-3 py-2 line-clamp-2 break-words"
              >
                "{{ task.feedback_comment }}"
              </p>
              <p v-else class="text-xs text-slate-400 italic">No written comments.</p>
            </template>
            <p
              v-else
              class="text-xs text-slate-400 font-medium bg-slate-50/70 border border-dashed border-slate-200 rounded-xl px-3 py-2 text-center"
            >
              Feedback is yet to submit
            </p>
          </div>
        </div>

        <!-- Card Footer -->
        <div class="bg-slate-50/80 border-t border-slate-100 px-4 sm:px-5 py-3 flex items-center justify-end">
          <router-link
            :to="`/worker/task/${task.raw_id}`"
            class="w-full min-[360px]:w-auto min-h-[38px] px-4 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl hover:bg-blue-50 hover:text-[#2563EB] hover:border-blue-200 active:scale-[0.98] transition-all inline-flex items-center justify-center gap-1.5 shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span>Details</span>
            <ChevronRight class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
          </router-link>
        </div>
      </article>
    </section>

  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import axios from 'axios'
import {
  CheckCircle, Star, Clock, MapPin, Search,
  ChevronRight, ChevronDown, AlertCircle, Loader2,
  RefreshCw, Building, Calendar
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const loading = ref(true)
const loadError = ref('')
const tasks = ref([])

const filters = reactive({ search: '', sort: 'Newest' })

const filteredTasks = computed(() => {
  let result = tasks.value
  if (filters.search) {
    const q = filters.search.toLowerCase()
    result = result.filter(t =>
      t.id.toLowerCase().includes(q) ||
      t.title.toLowerCase().includes(q) ||
      (t.area || '').toLowerCase().includes(q)
    )
  }
  result = [...result]
  if (filters.sort === 'Rating') {
    result.sort((a, b) => (b.rating || 0) - (a.rating || 0))
  } else {
    result.sort((a, b) => new Date(b.updated_at || 0) - new Date(a.updated_at || 0))
  }
  return result
})

const avgRating = computed(() => {
  const rated = tasks.value.filter(t => t.rating)
  if (!rated.length) return '—'
  return (rated.reduce((sum, t) => sum + t.rating, 0) / rated.length).toFixed(1)
})

const avgTimeTaken = computed(() => {
  const withDuration = tasks.value.filter(t => t.created_at && t.updated_at)
  if (!withDuration.length) return '—'
  const totalHours = withDuration.reduce((sum, t) => {
    return sum + (new Date(t.updated_at) - new Date(t.created_at)) / 3600000
  }, 0)
  return `${(totalHours / withDuration.length).toFixed(1)}h`
})

function formatDate(iso) {
  if (!iso) return '—'
  return new Date(iso).toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' })
}

async function loadCompletedTasks() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/tasks`, {
      headers: authHeaders(),
      params: { status: 'completed' }
    })
    tasks.value = data.tasks || []
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load completed tasks.'
  } finally {
    loading.value = false
  }
}

onMounted(loadCompletedTasks)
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

.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>