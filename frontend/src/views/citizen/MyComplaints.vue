<template>
  <div class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Statistics Section -->
    <section aria-label="Complaints summary" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5">
      <div
        v-for="stat in stats"
        :key="stat.title"
        class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-4 transition-all duration-200 hover:shadow-md hover:border-blue-300/80 hover:-translate-y-0.5 min-w-0 group"
      >
        <div
          :class="[
            'w-12 h-12 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset group-hover:scale-105 transition-transform duration-200',
            stat.bgClass
          ]"
        >
          <component :is="stat.icon" :class="['w-6 h-6', stat.textClass]" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-xs sm:text-sm font-medium text-slate-500 truncate">{{ stat.title }}</p>
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-tight leading-tight tabular-nums mt-0.5">
            {{ stat.count }}
          </p>
        </div>
      </div>
    </section>

    <!-- Filters Section -->
    <section
      aria-label="Filter complaints"
      class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden"
    >
      <div class="h-1 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-4 sm:p-5 flex flex-col lg:flex-row gap-3.5 sm:gap-4 justify-between items-stretch lg:items-center">
        <div class="relative w-full lg:w-96 min-w-0">
          <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search complaints..."
            class="w-full min-h-[42px] pl-10 pr-4 py-2.5 bg-slate-50/80 hover:bg-slate-50 border border-slate-200 rounded-xl text-sm text-slate-900 placeholder:text-slate-400 transition-all focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#2563EB]/20 focus:border-[#2563EB]"
          />
        </div>
        <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5 sm:gap-3 w-full lg:w-auto shrink-0">
          <div class="relative w-full sm:w-auto">
            <select
              v-model="filterStatus"
              aria-label="Filter by status"
              class="w-full sm:w-auto min-h-[42px] appearance-none pl-3.5 pr-9 py-2.5 bg-slate-50/80 hover:bg-slate-50 border border-slate-200 rounded-xl text-sm font-medium text-slate-700 transition-all focus:bg-white focus:outline-none focus:ring-2 focus:ring-[#2563EB]/20 focus:border-[#2563EB] cursor-pointer"
            >
              <option value="All">All Statuses</option>
              <option value="Pending">Pending</option>
              <option value="Under Review">Under Review</option>
              <option value="Assigned">Assigned</option>
              <option value="In Progress">In Progress</option>
              <option value="Resolved">Resolved</option>
              <option value="Closed">Closed</option>
            </select>
            <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          </div>
          <button
            type="button"
            @click="$router.push('/citizen/submit')"
            class="w-full sm:w-auto min-h-[42px] flex items-center justify-center gap-2 px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white text-sm font-semibold rounded-xl shadow-sm hover:shadow transition-all duration-200 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
          >
            <Plus class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>Submit Complaint</span>
          </button>
        </div>
      </div>
    </section>

    <!-- Complaints Table / List -->
    <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0">

      <!-- Loading Skeleton -->
      <div v-if="isLoading" role="status" aria-busy="true" class="p-5 sm:p-6 space-y-3.5 animate-pulse">
        <div class="flex items-center gap-2 text-xs font-semibold text-slate-500 mb-2">
          <Loader2 class="w-4 h-4 animate-spin text-[#2563EB]" aria-hidden="true" />
          <span>Loading complaints...</span>
        </div>
        <div v-for="n in 4" :key="n" class="h-14 rounded-xl bg-slate-100/90"></div>
      </div>

      <template v-else>
        <!-- Desktop Table -->
        <div v-if="filteredComplaints.length > 0" class="hidden md:block overflow-x-auto">
          <table class="w-full text-left text-sm text-slate-600 border-collapse">
            <thead class="bg-slate-50/80 text-slate-600 font-bold uppercase text-[11px] tracking-wider border-b border-slate-200/80">
              <tr>
                <th class="px-6 py-4 whitespace-nowrap">Complaint ID</th>
                <th class="px-6 py-4">Title</th>
                <th class="px-6 py-4 whitespace-nowrap">Category</th>
                <th class="px-6 py-4 whitespace-nowrap">Priority</th>
                <th class="px-6 py-4 whitespace-nowrap">Status</th>
                <th class="px-6 py-4 text-right whitespace-nowrap">Action</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr
                v-for="c in filteredComplaints"
                :key="c.id"
                class="hover:bg-slate-50/80 transition-colors group"
              >
                <td class="px-6 py-4 font-mono text-xs font-bold text-slate-700 whitespace-nowrap tabular-nums">
                  <span class="px-2 py-1 rounded-md bg-slate-100 ring-1 ring-inset ring-slate-200/80">{{ c.id }}</span>
                </td>
                <td class="px-6 py-4 font-semibold text-slate-900 group-hover:text-[#2563EB] transition-colors max-w-md break-words">
                  {{ c.title }}
                </td>
                <td class="px-6 py-4 text-slate-600 whitespace-nowrap">{{ c.category }}</td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <span :class="['inline-flex items-center px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wide ring-1 ring-inset', priorityColors(c.priority)]">
                    {{ c.priority }}
                  </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <span :class="['inline-flex items-center px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wide ring-1 ring-inset', statusColors(c.status)]">
                    {{ c.status }}
                  </span>
                </td>
                <td class="px-6 py-4 text-right whitespace-nowrap">
                  <button
                    type="button"
                    @click="$router.push(`/citizen/complaintdetails/${c.rawId}`)"
                    class="inline-flex items-center gap-1 text-[#2563EB] hover:text-[#1E40AF] font-semibold text-sm hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1.5 py-1"
                  >
                    <span>View Details</span>
                    <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Mobile Cards -->
        <div v-if="filteredComplaints.length > 0" class="md:hidden divide-y divide-slate-100">
          <div v-for="c in filteredComplaints" :key="c.id" class="p-4 space-y-3 hover:bg-slate-50/70 transition-colors min-w-0">
            <div class="flex justify-between items-start gap-2.5">
              <p class="font-bold text-sm text-slate-900 leading-snug break-words min-w-0">{{ c.title }}</p>
              <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wide ring-1 ring-inset shrink-0', statusColors(c.status)]">
                {{ c.status }}
              </span>
            </div>
            <div class="flex flex-wrap items-center gap-2 text-xs text-slate-500">
              <span class="font-mono font-semibold text-slate-700 bg-slate-100 px-2 py-0.5 rounded tabular-nums">
                ID: {{ c.id }}
              </span>
              <span>|</span>
              <span class="truncate">{{ c.category }}</span>
              <span :class="['inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase ring-1 ring-inset', priorityColors(c.priority)]">
                {{ c.priority }}
              </span>
            </div>
            <button
              type="button"
              @click="$router.push(`/citizen/complaintdetails/${c.rawId}`)"
              class="w-full min-h-[40px] py-2 px-3 bg-slate-50 hover:bg-blue-50 border border-slate-200/80 hover:border-blue-200 rounded-xl text-sm font-semibold text-slate-700 hover:text-[#2563EB] inline-flex items-center justify-center gap-1.5 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span>View Details</span>
              <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
            </button>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="filteredComplaints.length === 0" class="p-12 sm:p-16 text-center">
          <div class="w-16 h-16 bg-slate-50 ring-1 ring-inset ring-slate-200/90 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <Inbox class="w-8 h-8 text-slate-400" aria-hidden="true" />
          </div>
          <h3 class="text-lg font-bold text-slate-900 tracking-tight">No complaints submitted</h3>
          <p class="text-sm text-slate-500 mb-6 mt-1 max-w-sm mx-auto leading-relaxed">
            Get started by reporting your first civic issue.
          </p>
          <button
            type="button"
            @click="$router.push('/citizen/submit')"
            class="inline-flex items-center justify-center gap-2 min-h-[44px] px-6 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
          >
            <Plus class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>Submit Complaint</span>
          </button>
        </div>
      </template>
    </section>

    <!-- Results Count -->
    <div class="flex items-center justify-between text-xs sm:text-sm font-medium text-slate-500 tabular-nums px-1">
      <p>Showing {{ filteredComplaints.length }} of {{ complaints.length }} complaint{{ complaints.length === 1 ? '' : 's' }}</p>
    </div>

  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import {
  ClipboardList, Search, Bell, AlertTriangle,
  CheckCircle, Clock, Plus, Inbox, ChevronDown, ChevronRight, Loader2
} from 'lucide-vue-next'

const router = useRouter()
const isLoading = ref(true)
const searchQuery = ref('')
const filterStatus = ref('All')

const complaints = ref([])
const stats = ref([
  { title: 'Total', count: 0, icon: ClipboardList, bgClass: 'bg-blue-50 ring-blue-600/15', textClass: 'text-[#2563EB]' },
  { title: 'Pending', count: 0, icon: Clock, bgClass: 'bg-amber-50 ring-amber-600/15', textClass: 'text-amber-600' },
  { title: 'In Progress', count: 0, icon: AlertTriangle, bgClass: 'bg-blue-50 ring-blue-600/15', textClass: 'text-[#2563EB]' },
  { title: 'Resolved', count: 0, icon: CheckCircle, bgClass: 'bg-emerald-50 ring-emerald-600/15', textClass: 'text-[#22C55E]' },
])

const filteredComplaints = computed(() => complaints.value)

const fetchComplaints = async () => {
  isLoading.value = true
  try {
    const token = localStorage.getItem('token')
    const params = {}
    if (filterStatus.value !== 'All') params.status = filterStatus.value
    if (searchQuery.value.trim()) params.search = searchQuery.value.trim()

    const [{ data }, { data: summaryData }] = await Promise.all([
      axios.get('http://127.0.0.1:5000/api/citizen/complaints', {
        headers: { Authorization: `Bearer ${token}` }, params
      }),
      axios.get('http://127.0.0.1:5000/api/citizen/complaints/summary', {
        headers: { Authorization: `Bearer ${token}` }
      })
    ])
    complaints.value = data.complaints.map(c => ({
      id: c.id, rawId: c.raw_id,
      title: c.title, category: c.category,
      status: c.status, priority: c.priority,
    }))
    stats.value[0].count = summaryData.summary.total
    stats.value[1].count = summaryData.summary.pending
    stats.value[2].count = summaryData.summary.in_progress
    stats.value[3].count = summaryData.summary.resolved
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
  } finally { isLoading.value = false }
}

let searchTimer = null
watch(searchQuery, () => { clearTimeout(searchTimer); searchTimer = setTimeout(fetchComplaints, 400) })
watch(filterStatus, fetchComplaints)
onMounted(fetchComplaints)

const statusColors = (status) => {
  switch (status) {
    case 'Resolved': return 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
    case 'Closed': return 'bg-slate-100 text-slate-600 ring-slate-500/20'
    case 'In Progress': return 'bg-blue-50 text-[#2563EB] ring-blue-600/20'
    case 'Assigned': return 'bg-indigo-50 text-indigo-700 ring-indigo-600/20'
    case 'Under Review': return 'bg-slate-100 text-slate-700 ring-slate-500/20'
    case 'Pending': return 'bg-amber-50 text-amber-700 ring-amber-600/20'
    default: return 'bg-slate-100 text-slate-700 ring-slate-500/20'
  }
}

const priorityColors = (priority) => {
  switch (priority) {
    case 'Emergency': return 'bg-red-50 text-red-700 ring-red-600/20'
    case 'High': return 'bg-orange-50 text-orange-700 ring-orange-600/20'
    case 'Medium': return 'bg-blue-50 text-blue-700 ring-blue-600/20'
    default: return 'bg-slate-100 text-slate-700 ring-slate-500/20'
  }
}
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
</style>