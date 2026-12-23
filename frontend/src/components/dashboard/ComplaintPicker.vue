<template>
  <section class="w-full min-w-0 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_12px_32px_-20px_rgba(15,23,42,0.12)] overflow-hidden font-sans">
    <!-- Top Brand Accent Hairline -->
    <div
      class="h-1 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]"
      aria-hidden="true"
    ></div>

    <!-- Header -->
    <header class="px-4 py-4 sm:px-6 sm:py-5 border-b border-slate-100 bg-gradient-to-b from-slate-50/70 to-white">
      <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
        <div
          class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 mt-0.5"
          aria-hidden="true"
        >
          <ClipboardList class="w-5 h-5" />
        </div>
        <div class="min-w-0 flex-1">
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight leading-snug break-words">
            {{ title }}
          </h2>
          <p
            v-if="subtitle"
            class="text-xs sm:text-sm text-slate-500 mt-0.5 leading-relaxed break-words"
          >
            {{ subtitle }}
          </p>
        </div>
      </div>
    </header>

    <!-- Loading -->
    <div
      v-if="isLoading"
      role="status"
      aria-live="polite"
      class="px-4 py-10 sm:px-6 sm:py-12"
    >
      <div class="flex flex-col items-center justify-center text-center mb-8">
        <div class="w-12 h-12 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3.5">
          <Loader2 class="w-6 h-6 animate-spin motion-reduce:animate-none" aria-hidden="true" />
        </div>
        <p class="text-sm font-medium text-slate-500">Loading your complaints...</p>
      </div>

      <!-- Subtle Skeleton Placeholder Rows -->
      <div class="space-y-3" aria-hidden="true">
        <div
          v-for="n in 3"
          :key="n"
          class="flex items-center justify-between gap-4 p-3.5 sm:px-4 rounded-xl bg-slate-50/80 border border-slate-100 animate-pulse motion-reduce:animate-none"
        >
          <div class="flex items-center gap-3 sm:gap-4 min-w-0 flex-1">
            <div class="hidden sm:block h-6 w-20 rounded-lg bg-slate-200/80 shrink-0"></div>
            <div class="space-y-2 min-w-0 flex-1">
              <div class="h-3.5 w-3/4 max-w-[220px] rounded bg-slate-200/80"></div>
              <div class="sm:hidden h-2.5 w-1/2 max-w-[140px] rounded bg-slate-200/60"></div>
            </div>
          </div>
          <div class="h-6 w-16 sm:w-20 rounded-full bg-slate-200/80 shrink-0"></div>
          <div class="hidden md:block h-8 w-20 rounded-lg bg-slate-200/70 shrink-0"></div>
        </div>
      </div>
    </div>

    <!-- Error -->
    <div
      v-else-if="hasError"
      role="alert"
      class="px-4 py-12 sm:px-6 sm:py-16 text-center"
    >
      <div class="w-14 h-14 rounded-2xl bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center mx-auto mb-4">
        <AlertCircle class="w-7 h-7" aria-hidden="true" />
      </div>
      <p class="text-sm sm:text-base text-slate-700 font-medium max-w-md mx-auto leading-relaxed break-words">
        Something went wrong loading your complaints.
      </p>
      <button
        type="button"
        @click="fetchComplaints"
        class="mt-5 w-full sm:w-auto max-w-xs min-h-[42px] inline-flex items-center justify-center gap-2 px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow-md hover:shadow-blue-600/20 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
      >
        <RefreshCw class="w-4 h-4 shrink-0" aria-hidden="true" />
        <span>Try Again</span>
      </button>
    </div>

    <!-- Empty -->
    <div
      v-else-if="filteredComplaints.length === 0"
      class="px-4 py-12 sm:px-6 sm:py-16 text-center"
    >
      <div class="w-16 h-16 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 shadow-sm flex items-center justify-center mx-auto mb-4">
        <Inbox class="w-7 h-7 text-slate-400" aria-hidden="true" />
      </div>
      <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight max-w-md mx-auto leading-snug break-words">
        {{ emptyMessage }}
      </h3>
      <button
        v-if="showSubmitCta"
        type="button"
        @click="router.push('/citizen/submit')"
        class="mt-6 w-full sm:w-auto max-w-xs min-h-[44px] inline-flex items-center justify-center gap-2 px-6 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow-md hover:shadow-blue-600/20 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
      >
        <Plus class="w-4 h-4 shrink-0" aria-hidden="true" />
        <span>Submit a Complaint</span>
      </button>
    </div>

    <!-- List -->
    <template v-else>
      <!-- Desktop & Tablet Table -->
      <div class="hidden md:block table-scroll overflow-x-auto">
        <table class="w-full min-w-[600px] text-left text-sm text-slate-600 border-collapse">
          <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold uppercase text-[11px] tracking-[0.06em]">
            <tr>
              <th scope="col" class="px-4 lg:px-5 xl:px-6 py-3.5 whitespace-nowrap">Complaint ID</th>
              <th scope="col" class="px-4 lg:px-5 xl:px-6 py-3.5">Title</th>
              <th scope="col" class="px-4 lg:px-5 xl:px-6 py-3.5 whitespace-nowrap">Category</th>
              <th scope="col" class="px-4 lg:px-5 xl:px-6 py-3.5 whitespace-nowrap">Status</th>
              <th scope="col" class="px-4 lg:px-5 xl:px-6 py-3.5 text-right whitespace-nowrap">Action</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100 bg-white">
            <tr
              v-for="c in filteredComplaints"
              :key="c.id"
              class="group hover:bg-blue-50/35 transition-colors duration-150"
            >
              <td class="px-4 lg:px-5 xl:px-6 py-4 whitespace-nowrap align-middle">
                <span class="inline-flex items-center px-2.5 py-1 rounded-lg bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums">
                  {{ c.id }}
                </span>
              </td>
              <td class="px-4 lg:px-5 xl:px-6 py-4 align-middle min-w-[160px] max-w-[280px] xl:max-w-md">
                <span class="font-semibold text-slate-900 group-hover:text-[#1E40AF] transition-colors duration-150 leading-snug break-words block">
                  {{ c.title }}
                </span>
              </td>
              <td class="px-4 lg:px-5 xl:px-6 py-4 whitespace-nowrap align-middle">
                <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-slate-50 ring-1 ring-inset ring-slate-200/75 text-xs font-medium text-slate-600">
                  <Tag class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
                  <span>{{ c.category }}</span>
                </span>
              </td>
              <td class="px-4 lg:px-5 xl:px-6 py-4 whitespace-nowrap align-middle">
                <span
                  :class="[
                    'inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[11px] font-bold uppercase tracking-wide ring-1 ring-inset',
                    statusColors(c.status)
                  ]"
                >
                  <span
                    :class="['w-1.5 h-1.5 rounded-full shrink-0', statusDotColor(c.status)]"
                    aria-hidden="true"
                  ></span>
                  <span>{{ c.status }}</span>
                </span>
              </td>
              <td class="px-4 lg:px-5 xl:px-6 py-4 text-right whitespace-nowrap align-middle">
                <button
                  type="button"
                  @click="$emit('select', c.rawId)"
                  :class="[
                    'group/btn inline-flex items-center justify-center gap-1.5 min-h-[34px] px-3.5 py-1.5 rounded-lg text-xs lg:text-[13px] font-semibold ring-1 ring-inset active:scale-[0.98] transition-all duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-1',
                    isViewed(c)
                      ? 'bg-slate-50 text-slate-700 ring-slate-200/90 hover:bg-slate-800 hover:text-white hover:ring-slate-800 focus-visible:ring-slate-400/50'
                      : 'bg-blue-50/75 text-[#2563EB] ring-blue-600/15 hover:bg-[#2563EB] hover:text-white hover:ring-[#2563EB] focus-visible:ring-[#2563EB]/50'
                  ]"
                >
                  <span>{{ rowLabel(c) }}</span>
                  <ArrowRight
                    class="w-3.5 h-3.5 shrink-0 transition-transform duration-150 group-hover/btn:translate-x-0.5"
                    aria-hidden="true"
                  />
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Mobile Cards -->
      <div class="md:hidden divide-y divide-slate-100">
        <article
          v-for="c in filteredComplaints"
          :key="c.id"
          class="p-3.5 sm:p-5 space-y-3 hover:bg-slate-50/70 transition-colors duration-150 min-w-0"
        >
          <div class="flex justify-between items-start gap-2.5 min-w-0">
            <h3 class="text-sm sm:text-[15px] font-bold text-slate-900 leading-snug break-words min-w-0 flex-1">
              {{ c.title }}
            </h3>
            <span
              :class="[
                'inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wide ring-1 ring-inset whitespace-nowrap shrink-0',
                statusColors(c.status)
              ]"
            >
              <span
                :class="['w-1.5 h-1.5 rounded-full shrink-0', statusDotColor(c.status)]"
                aria-hidden="true"
              ></span>
              <span>{{ c.status }}</span>
            </span>
          </div>

          <div class="min-w-0">
            <p class="inline-flex items-center gap-1.5 max-w-full px-2.5 py-1 rounded-lg bg-slate-50/90 ring-1 ring-inset ring-slate-200/70 text-xs text-slate-600 font-medium min-w-0">
              <Tag class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
              <span class="min-w-0 break-words tabular-nums">ID: {{ c.id }} | {{ c.category }}</span>
            </p>
          </div>

          <button
            type="button"
            @click="$emit('select', c.rawId)"
            :class="[
              'group/btn w-full min-h-[42px] inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl text-sm font-semibold ring-1 ring-inset active:scale-[0.99] transition-all duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-1',
              isViewed(c)
                ? 'bg-slate-50 text-slate-700 ring-slate-200/90 hover:bg-slate-800 hover:text-white hover:ring-slate-800 focus-visible:ring-slate-400/50'
                : 'bg-blue-50/80 text-[#2563EB] ring-blue-600/15 hover:bg-[#2563EB] hover:text-white hover:ring-[#2563EB] focus-visible:ring-[#2563EB]/50'
            ]"
          >
            <span>{{ rowLabel(c) }}</span>
            <ArrowRight
              class="w-4 h-4 shrink-0 transition-transform duration-150 group-hover/btn:translate-x-0.5"
              aria-hidden="true"
            />
          </button>
        </article>
      </div>
    </template>
  </section>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import {
  Inbox, ClipboardList, AlertCircle, RefreshCw,
  Plus, Loader2, Tag, ArrowRight
} from 'lucide-vue-next'

const props = defineProps({
  title: { type: String, default: 'Select a Complaint' },
  subtitle: { type: String, default: '' },
  actionLabel: { type: String, default: 'Select' },
  viewedLabel: { type: String, default: null },
  emptyMessage: { type: String, default: 'No complaints available.' },
  statusFilter: { type: String, default: null },
  excludeWithFeedback: { type: Boolean, default: false },
  fetchUrl: { type: String, default: '/citizen/complaints' },
  dataKey: { type: String, default: 'complaints' },
  showSubmitCta: { type: Boolean, default: true },
})

defineEmits(['select'])

const API_BASE = 'http://127.0.0.1:5000/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const router = useRouter()
const isLoading = ref(true)
const hasError = ref(false)
const complaints = ref([])

const filteredComplaints = computed(() => complaints.value.filter(c => {
  if (props.statusFilter && c.status !== props.statusFilter) return false
  if (props.excludeWithFeedback && c.has_feedback) return false
  return true
}))

const fetchComplaints = async () => {
  isLoading.value = true
  hasError.value = false
  try {
    const { data } = await axios.get(`${API_BASE}${props.fetchUrl}`, {
      headers: authHeaders()
    })
    complaints.value = (data[props.dataKey] || []).map(c => ({
      id: c.id,
      rawId: c.raw_id,
      title: c.title,
      category: c.category,
      status: c.status,
      has_feedback: !!c.has_feedback,
    }))
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    hasError.value = true
  } finally {
    isLoading.value = false
  }
}

onMounted(fetchComplaints)

const isViewed = (c) => Boolean(c.has_feedback && props.viewedLabel)

const rowLabel = (c) => isViewed(c) ? props.viewedLabel : props.actionLabel

const statusColors = (status) => {
  switch (status) {
    case 'Resolved':    return 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
    case 'In Progress': return 'bg-blue-50 text-blue-700 ring-blue-600/20'
    case 'Pending':     return 'bg-amber-50 text-amber-700 ring-amber-600/25'
    default:            return 'bg-slate-100 text-slate-700 ring-slate-500/20'
  }
}

const statusDotColor = (status) => {
  switch (status) {
    case 'Resolved':    return 'bg-emerald-500'
    case 'In Progress': return 'bg-blue-500'
    case 'Pending':     return 'bg-amber-500'
    default:            return 'bg-slate-400'
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.table-scroll {
  scrollbar-width: thin;
  scrollbar-color: rgba(148, 163, 184, 0.5) transparent;
}

.table-scroll::-webkit-scrollbar {
  height: 7px;
}

.table-scroll::-webkit-scrollbar-track {
  background: transparent;
}

.table-scroll::-webkit-scrollbar-thumb {
  background-color: rgba(148, 163, 184, 0.45);
  border-radius: 9999px;
}

.table-scroll::-webkit-scrollbar-thumb:hover {
  background-color: rgba(100, 116, 139, 0.65);
}
</style>