<template>
  <!-- Loading State -->
  <div
    v-if="isLoading"
    role="status"
    aria-busy="true"
    class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in"
  >
    <!-- Header skeleton -->
    <div class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-5 sm:p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="space-y-2.5 min-w-0 flex-1">
          <div class="inline-flex items-center gap-2 text-xs font-semibold text-slate-500">
            <Loader2 class="w-3.5 h-3.5 animate-spin text-[#2563EB] shrink-0" aria-hidden="true" />
            <span>Loading tracking details...</span>
          </div>
          <div class="h-7 w-56 max-w-full rounded-lg bg-slate-200/80 animate-pulse"></div>
          <div class="h-4 w-40 max-w-full rounded-md bg-slate-200/60 animate-pulse"></div>
        </div>
        <div class="h-[42px] w-full sm:w-44 rounded-xl bg-slate-200/80 animate-pulse shrink-0"></div>
      </div>
    </div>

    <!-- Grid skeleton -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-5 sm:gap-6 items-start">
      <div class="lg:col-span-2 space-y-5 sm:space-y-6">
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-5 animate-pulse">
          <div class="flex justify-between gap-4">
            <div class="space-y-2 flex-1">
              <div class="h-5 w-36 rounded bg-slate-200/80"></div>
              <div class="h-3.5 w-64 max-w-full rounded bg-slate-200/60"></div>
            </div>
            <div class="h-7 w-24 rounded-full bg-slate-200/70 shrink-0"></div>
          </div>
          <div class="h-2.5 w-full rounded-full bg-slate-100"></div>
          <div class="space-y-4 pt-2">
            <div v-for="n in 4" :key="n" class="flex items-center gap-3.5">
              <div class="w-8 h-8 rounded-full bg-slate-200/80 shrink-0"></div>
              <div class="space-y-1.5 flex-1">
                <div class="h-4 w-32 rounded bg-slate-200/80"></div>
                <div class="h-3 w-44 max-w-full rounded bg-slate-200/60"></div>
              </div>
            </div>
          </div>
        </div>
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3 animate-pulse">
          <div class="h-5 w-28 rounded bg-slate-200/80"></div>
          <div class="h-12 w-full rounded-xl bg-slate-100"></div>
          <div class="h-12 w-full rounded-xl bg-slate-100"></div>
        </div>
      </div>
      <div class="space-y-5 sm:space-y-6">
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3 animate-pulse">
          <div class="h-5 w-36 rounded bg-slate-200/80"></div>
          <div v-for="n in 3" :key="n" class="h-10 rounded-xl bg-slate-100"></div>
        </div>
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3 animate-pulse">
          <div class="h-5 w-24 rounded bg-slate-200/80"></div>
          <div class="h-44 rounded-xl bg-slate-100"></div>
        </div>
      </div>
    </div>
  </div>

  <!-- No complaint selected: let the user pick one instead of a dead end -->
  <div v-else-if="!route.params.id" class="max-w-5xl mx-auto w-full min-w-0 py-4 sm:py-6 font-sans animate-fade-in">
    <ComplaintPicker
      title="Select a Complaint to Track"
      subtitle="Choose one of your complaints to see its full tracking timeline."
      action-label="Track"
      empty-message="No complaints available to track."
      @select="(id) => router.push(`/citizen/track/${id}`)"
    />
  </div>

  <!-- Complaint Not Found State -->
  <div
    v-else-if="!complaint"
    class="max-w-2xl mx-auto w-full min-w-0 py-14 sm:py-20 px-5 sm:px-8 text-center bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 font-sans animate-fade-in"
  >
    <div class="w-20 h-20 bg-slate-50 ring-1 ring-inset ring-slate-200/90 rounded-2xl flex items-center justify-center mx-auto mb-5">
      <SearchX class="w-9 h-9 text-slate-400" aria-hidden="true" />
    </div>
    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight mb-2">Complaint Not Found</h2>
    <p class="text-sm sm:text-[15px] text-slate-500 max-w-sm mx-auto leading-relaxed mb-6">
      The Complaint ID you are looking for does not exist.
    </p>
    <router-link
      to="/citizen/complaints"
      class="inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
    >
      <ArrowLeft class="w-4 h-4 shrink-0" aria-hidden="true" />
      <span>Return to My Complaints</span>
    </router-link>
  </div>

  <!-- Complaint Found State -->
  <div v-else class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Header -->
    <header class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-5 sm:p-6 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div class="min-w-0">
          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight leading-tight">
            Complaint Tracking
          </h1>
          <div class="flex flex-wrap items-center gap-2 mt-2">
            <span class="text-xs sm:text-sm font-medium text-slate-500">Complaint ID:</span>
            <span class="text-xs sm:text-sm font-mono font-bold text-slate-800 bg-slate-100 ring-1 ring-inset ring-slate-200/90 px-2.5 py-0.5 rounded-lg tabular-nums">
              {{ complaint.id }}
            </span>
          </div>
        </div>
        <div class="flex w-full sm:w-auto shrink-0">
          <button
            type="button"
            @click="downloadReport"
            class="w-full sm:w-auto min-h-[42px] px-4 py-2.5 border border-slate-200 bg-white rounded-xl text-sm font-semibold text-slate-700 hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 transition-all duration-200 inline-flex items-center justify-center gap-2 whitespace-nowrap shadow-[0_1px_2px_rgba(15,23,42,0.03)] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <Download class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
            <span>Download Report</span>
          </button>
        </div>
      </div>
    </header>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Progress Tracker & Activity Log -->
      <div class="lg:col-span-2 space-y-5 sm:space-y-6 min-w-0">

        <!-- Progress Tracker -->
        <section class="bg-white p-5 sm:p-7 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
          <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-3.5 sm:gap-4 mb-6">
            <div class="flex items-start gap-3 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 mt-0.5">
                <Activity class="w-[18px] h-[18px]" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight leading-snug">Progress Status</h3>
                <p class="text-xs sm:text-sm text-slate-500 mt-1 leading-relaxed">{{ progressSummary }}</p>
              </div>
            </div>
            <span
              :class="[
                'inline-flex items-center gap-1.5 self-start px-3 py-1.5 rounded-full text-xs font-bold ring-1 ring-inset whitespace-nowrap shrink-0',
                statusPillClass
              ]"
            >
              <span :class="['w-1.5 h-1.5 rounded-full shrink-0', isTerminal ? 'bg-emerald-500' : 'bg-[#2563EB]']" aria-hidden="true"></span>
              <span>{{ complaint.status }}</span>
            </span>
          </div>

          <!-- Progress Bar -->
          <div
            class="h-2.5 rounded-full bg-slate-100 overflow-hidden mb-5 ring-1 ring-inset ring-slate-200/60"
            role="progressbar"
            :aria-valuenow="progressPercent"
            aria-valuemin="0"
            aria-valuemax="100"
            aria-label="Complaint progress"
          >
            <div
              class="h-full rounded-full transition-all duration-500 ease-out"
              :class="isTerminal ? 'bg-gradient-to-r from-emerald-400 to-emerald-500' : 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]'"
              :style="{ width: `${progressPercent}%` }"
            ></div>
          </div>

          <!-- Legend -->
          <div class="flex flex-wrap gap-x-4 gap-y-2 mb-6 sm:mb-7 pb-5 border-b border-slate-100 text-xs font-medium text-slate-500">
            <span class="inline-flex items-center gap-1.5">
              <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 shrink-0" aria-hidden="true"></span>
              Completed
            </span>
            <span class="inline-flex items-center gap-1.5">
              <span class="w-2.5 h-2.5 rounded-full bg-[#2563EB] shrink-0" aria-hidden="true"></span>
              Current
            </span>
            <span class="inline-flex items-center gap-1.5">
              <span class="w-2.5 h-2.5 rounded-full bg-slate-200 ring-1 ring-inset ring-slate-300/70 shrink-0" aria-hidden="true"></span>
              Upcoming
            </span>
            <span class="inline-flex items-center gap-1.5">
              <SkipForward class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
              Skipped
            </span>
          </div>

          <!-- Self-Aligning Timeline Steps -->
          <div>
            <div
              v-for="(step, index) in timelineSteps"
              :key="step.title"
              class="flex items-stretch gap-3.5 sm:gap-4 group"
            >
              <!-- Node & Connector Column -->
              <div class="flex flex-col items-center shrink-0 w-8">
                <div
                  :class="[
                    'w-8 h-8 rounded-full flex items-center justify-center shrink-0 border-2 z-10 transition-all duration-200',
                    step.status === 'completed'
                      ? 'bg-emerald-50 border-[#22C55E] text-[#22C55E]'
                      : step.status === 'active'
                        ? 'bg-blue-50 border-[#2563EB] shadow-[0_0_0_4px_rgba(37,99,235,0.12)]'
                        : step.status === 'skipped'
                          ? 'bg-slate-100 border-slate-300 text-slate-400'
                          : 'bg-white border-slate-200'
                  ]"
                >
                  <Check v-if="step.status === 'completed'" class="w-4 h-4 stroke-[2.5]" aria-hidden="true" />
                  <div v-else-if="step.status === 'active'" class="w-2.5 h-2.5 bg-[#2563EB] rounded-full animate-pulse"></div>
                  <SkipForward v-else-if="step.status === 'skipped'" class="w-3.5 h-3.5" aria-hidden="true" />
                  <div v-else class="w-2 h-2 bg-slate-200 rounded-full"></div>
                </div>
                <span
                  v-if="index !== timelineSteps.length - 1"
                  :class="[
                    'w-0.5 flex-1 my-1 rounded-full min-h-[24px]',
                    step.status === 'completed' && timelineSteps[index + 1]?.status === 'completed'
                      ? 'bg-emerald-300/90'
                      : step.status === 'completed' && timelineSteps[index + 1]?.status === 'active'
                        ? 'bg-blue-300/80'
                        : 'bg-slate-200/80'
                  ]"
                  aria-hidden="true"
                ></span>
              </div>

              <!-- Step Content -->
              <div class="flex-1 min-w-0 pb-6 group-last:pb-0 pt-0.5">
                <div class="flex flex-wrap items-center gap-2">
                  <p
                    :class="[
                      'text-sm sm:text-[15px] font-bold leading-snug break-words',
                      step.status === 'active'
                        ? 'text-[#2563EB]'
                        : step.status === 'skipped' || step.status === 'unrecorded'
                          ? 'text-slate-400'
                          : step.status === 'upcoming'
                            ? 'text-slate-500'
                            : 'text-slate-900'
                    ]"
                  >
                    {{ step.title }}
                  </p>
                  <span
                    v-if="step.isCurrent"
                    :class="[
                      'text-[10px] font-bold uppercase tracking-wider px-2.5 py-0.5 rounded-full ring-1 ring-inset whitespace-nowrap',
                      isTerminal
                        ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                        : 'bg-blue-50 text-[#2563EB] ring-blue-600/20'
                    ]"
                  >
                    {{ isTerminal ? 'Current outcome' : 'Current stage' }}
                  </span>
                </div>
                <p class="text-xs font-medium text-slate-500 mt-1 flex items-center flex-wrap gap-1.5 tabular-nums break-words">
                  <Clock v-if="step.date" class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                  <span>{{ step.date || step.description }}</span>
                </p>
              </div>
            </div>
          </div>
        </section>

        <!-- Activity Timeline Table -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
          <div class="flex items-center gap-3 mb-4 sm:mb-5">
            <div class="w-9 h-9 rounded-xl bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/15 flex items-center justify-center shrink-0">
              <History class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Activity Log</h3>
          </div>

          <div class="overflow-x-auto -mx-5 px-5 sm:mx-0 sm:px-0">
            <table class="w-full min-w-[560px] text-left text-sm border-collapse">
              <thead>
                <tr class="text-slate-500 uppercase text-[11px] tracking-wider border-b border-slate-200/80 bg-slate-50/70">
                  <th class="py-3 px-3.5 font-semibold first:rounded-tl-xl whitespace-nowrap">Date</th>
                  <th class="py-3 px-3.5 font-semibold whitespace-nowrap">Status</th>
                  <th class="py-3 px-3.5 font-semibold whitespace-nowrap">Transition</th>
                  <th class="py-3 px-3.5 font-semibold last:rounded-tr-xl">Remarks</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr
                  v-for="act in activityLog"
                  :key="act.id"
                  class="text-slate-700 hover:bg-slate-50/75 transition-colors"
                >
                  <td class="py-3.5 px-3.5 font-medium text-xs sm:text-[13px] text-slate-600 whitespace-nowrap tabular-nums">
                    {{ act.date }}
                  </td>
                  <td class="py-3.5 px-3.5 whitespace-nowrap">
                    <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15">
                      {{ act.status }}
                    </span>
                  </td>
                  <td class="py-3.5 px-3.5 text-xs sm:text-[13px] font-medium text-slate-800 whitespace-nowrap">
                    {{ act.transition }}
                  </td>
                  <td class="py-3.5 px-3.5 text-xs sm:text-[13px] text-slate-500 leading-relaxed break-words max-w-xs">
                    {{ act.remarks }}
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>
      </div>

      <!-- Right Column: Status & Map -->
      <aside class="lg:sticky lg:top-24 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 gap-5 sm:gap-6 content-start min-w-0">

        <!-- Status Card -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0">
          <div :class="['h-1.5 w-full bg-gradient-to-r', isTerminal ? 'from-emerald-400 to-emerald-600' : 'from-[#1E40AF] via-[#2563EB] to-[#3B82F6]']" aria-hidden="true"></div>
          <div class="p-5 sm:p-6">
            <div class="flex items-center justify-between gap-3 mb-5">
              <h3 class="text-base font-bold text-slate-900 tracking-tight">Current Overview</h3>
              <span
                :class="[
                  'inline-flex items-center gap-1.5 px-2.5 py-1 text-[11px] font-bold rounded-full uppercase tracking-wide ring-1 ring-inset whitespace-nowrap shrink-0',
                  statusPillClass
                ]"
              >
                {{ complaint.status }}
              </span>
            </div>
            <div class="space-y-3">
              <div class="flex items-start justify-between gap-3 border-b border-slate-100 pb-3">
                <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Department</span>
                <span class="text-xs sm:text-sm font-semibold text-slate-900 text-right break-words">{{ complaint.department }}</span>
              </div>
              <div class="flex items-start justify-between gap-3 border-b border-slate-100 pb-3">
                <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Assigned To</span>
                <span class="text-xs sm:text-sm font-semibold text-slate-900 text-right break-words">{{ complaint.officer?.name || 'Not yet assigned' }}</span>
              </div>
              <div class="flex items-start justify-between gap-3 pt-0.5">
                <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Priority</span>
                <span class="text-xs sm:text-sm font-semibold text-slate-900 text-right break-words">{{ complaint.priority }}</span>
              </div>
            </div>
          </div>
        </section>

        <!-- Map Placeholder -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
          <div class="flex items-center gap-2.5 mb-4">
            <div class="w-8 h-8 rounded-lg bg-indigo-50 text-indigo-600 ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
              <MapPin class="w-4 h-4" aria-hidden="true" />
            </div>
            <h3 class="text-base font-bold text-slate-900 tracking-tight">Location</h3>
          </div>
          <div class="relative h-40 sm:h-44 bg-gradient-to-br from-slate-100 via-blue-50/35 to-slate-100 rounded-xl border-2 border-dashed border-slate-300/90 flex flex-col items-center justify-center text-slate-500 gap-2 overflow-hidden px-4 text-center">
            <div class="absolute inset-0 map-pattern opacity-45 pointer-events-none" aria-hidden="true"></div>
            <div class="relative z-10 w-10 h-10 rounded-xl bg-white shadow-sm ring-1 ring-inset ring-slate-200/90 flex items-center justify-center text-[#2563EB]">
              <MapPin class="w-5 h-5" aria-hidden="true" />
            </div>
            <span class="relative z-10 text-xs sm:text-sm font-medium text-slate-500">Map View</span>
          </div>
        </section>

        <!-- Summary -->
        <section class="sm:col-span-2 lg:col-span-1 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
          <div class="flex items-start gap-3">
            <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 mt-0.5">
              <FileText class="w-4 h-4" aria-hidden="true" />
            </div>
            <div class="min-w-0">
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug break-words">{{ complaint.title }}</h3>
              <p class="text-xs sm:text-sm text-slate-600 mt-1.5 leading-relaxed break-words">{{ complaint.location }}</p>
            </div>
          </div>
        </section>
      </aside>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import jsPDF from 'jspdf'
import ComplaintPicker from '../../components/dashboard/ComplaintPicker.vue'
import {
  Download, MapPin, SearchX, Check, SkipForward,
  Activity, History, Clock, FileText, ArrowLeft, Loader2
} from 'lucide-vue-next'

defineProps({ id: { type: String, default: null } })

const route = useRoute()
const router = useRouter()
const isLoading = ref(true)

const complaint = ref(null)
const timelineSteps = ref([])
const activityLog = ref([])

const STAGE_ORDER = ['Pending', 'Under Review', 'Assigned', 'In Progress', 'Resolved', 'Closed']
const STAGE_LABELS = { Pending: 'Submitted', 'Under Review': 'Under Review', Assigned: 'Assigned', 'In Progress': 'In Progress', Resolved: 'Resolved', Closed: 'Closed' }
const TERMINAL_STATUSES = new Set(['Resolved', 'Closed', 'Rejected'])

const isTerminal = computed(() => TERMINAL_STATUSES.has(complaint.value?.status))
const currentStageIndex = computed(() => STAGE_ORDER.indexOf(complaint.value?.status))
const progressPercent = computed(() => {
  if (isTerminal.value) return 100
  if (currentStageIndex.value < 0) return 0
  return Math.round((currentStageIndex.value / (STAGE_ORDER.length - 1)) * 100)
})
const progressSummary = computed(() => {
  if (!complaint.value) return ''
  if (complaint.value.status === 'Resolved') return 'Work is complete. You can now share your feedback.'
  if (complaint.value.status === 'Closed') return 'This complaint has been closed. Review the activity log for the closing note.'
  return `Currently ${String(complaint.value.status || '').toLowerCase()}. Activity updates appear here as they are recorded.`
})
const statusPillClass = computed(() => isTerminal.value ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20' : 'bg-blue-50 text-[#2563EB] ring-blue-600/20')
const formatDate = (value) => value ? new Date(value).toLocaleDateString('en-US', {
  month: 'short', day: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit'
}) : null

const buildTimeline = (logs, currentStatus) => {
  const normalizedLogs = [...logs]
    .filter(log => STAGE_ORDER.includes(log.new_status))
    .sort((a, b) => new Date(a.changed_at || 0) - new Date(b.changed_at || 0))
  const reached = new Map()
  const skipped = new Set()

  // A stage is skipped only when a recorded transition jumps over it. Missing
  // log rows remain "not recorded" rather than being guessed as skipped.
  normalizedLogs.forEach(log => {
    const oldIndex = STAGE_ORDER.indexOf(log.old_status)
    const newIndex = STAGE_ORDER.indexOf(log.new_status)
    if (newIndex >= 0) reached.set(log.new_status, log)
    if (oldIndex >= 0 && newIndex > oldIndex + 1) {
      STAGE_ORDER.slice(oldIndex + 1, newIndex).forEach(stage => skipped.add(stage))
    }
  })

  const currentIndex = STAGE_ORDER.indexOf(currentStatus)
  const steps = STAGE_ORDER.map((stage, index) => {
    const entry = reached.get(stage)
    const isCurrentStage = stage === currentStatus
    let status = 'upcoming'
    let description = 'Upcoming'
    if (isCurrentStage) {
      status = TERMINAL_STATUSES.has(stage) ? 'completed' : 'active'
      description = TERMINAL_STATUSES.has(stage) ? 'Current outcome' : 'Currently in progress'
    } else if (entry) {
      status = 'completed'
      description = 'Completed'
    } else if (skipped.has(stage)) {
      status = 'skipped'
      description = 'Skipped by a recorded workflow transition'
    } else if (currentIndex >= 0 && index < currentIndex) {
      status = 'unrecorded'
      description = 'No activity recorded for this stage'
    }
    return { title: STAGE_LABELS[stage], status, isCurrent: isCurrentStage, date: formatDate(entry?.changed_at), description }
  })
  // The current database model uses Closed, but keep the display truthful if a
  // future workflow introduces another terminal state such as Rejected.
  if (currentStatus && currentIndex < 0) {
    const entry = [...logs].filter(log => log.new_status === currentStatus).at(-1)
    steps.push({
      title: currentStatus,
      status: TERMINAL_STATUSES.has(currentStatus) ? 'completed' : 'active',
      isCurrent: true,
      date: formatDate(entry?.changed_at),
      description: TERMINAL_STATUSES.has(currentStatus) ? 'Current outcome' : 'Current status'
    })
  }
  return steps
}

const fetchTracking = async () => {
  if (!route.params.id) {
    complaint.value = null
    isLoading.value = false
    return
  }
  isLoading.value = true
  try {
    const token = localStorage.getItem('token')
    const id = route.params.id
    const { data } = await axios.get(
      `http://127.0.0.1:5000/api/citizen/complaints/${id}/tracking`,
      { headers: { Authorization: `Bearer ${token}` } }
    )
    complaint.value = data.complaint

    timelineSteps.value = buildTimeline(data.activity_log || [], complaint.value.status)

    activityLog.value = data.activity_log.map((log, index) => ({
      id: index,
      date: log.changed_at ? new Date(log.changed_at).toLocaleString() : '—',
      status: log.new_status,
      transition: log.old_status ? `${log.old_status} → ${log.new_status}` : `Created as ${log.new_status}`,
      officer: STAGE_ORDER.indexOf(log.new_status) >= STAGE_ORDER.indexOf('Assigned') ? (complaint.value.officer?.name || '—') : '—',
      remarks: log.remark || '—',
    }))
  } catch (err) {
    complaint.value = null
    if (err.response?.status === 401) router.push('/login')
    console.error('Tracking fetch error:', err)
  } finally {
    isLoading.value = false
  }
}

onMounted(fetchTracking)
// Vue Router reuses this component instance when navigating between
// /citizen/track and /citizen/track/:id (same route, different param) —
// onMounted alone won't re-fire, so re-fetch whenever the id changes.
watch(() => route.params.id, fetchTracking)

const downloadReport = () => {
  if (!complaint.value) return
  const doc = new jsPDF()
  const marginX = 14
  const pageWidth = doc.internal.pageSize.getWidth()
  let y = 20

  doc.setFontSize(18)
  doc.setFont(undefined, 'bold')
  doc.text('CivicDesk — Complaint Tracking Report', marginX, y)
  y += 12

  doc.setFontSize(11)
  doc.setFont(undefined, 'normal')
  const fields = [
    ['Complaint ID', complaint.value.id],
    ['Title', complaint.value.title],
    ['Category', complaint.value.category],
    ['Department', complaint.value.department],
    ['Status', complaint.value.status],
    ['Priority', complaint.value.priority],
    ['Location', complaint.value.location],
  ]
  fields.forEach(([label, value]) => {
    doc.setFont(undefined, 'bold')
    doc.text(`${label}:`, marginX, y)
    doc.setFont(undefined, 'normal')
    const lines = doc.splitTextToSize(String(value ?? '—'), pageWidth - marginX * 2 - 40)
    doc.text(lines, marginX + 40, y)
    y += 6 * lines.length + 2
  })

  y += 6
  doc.setFont(undefined, 'bold')
  doc.text('Progress Timeline', marginX, y)
  y += 7
  doc.setFont(undefined, 'normal')
  timelineSteps.value.forEach(step => {
    doc.text(`${step.title}: ${step.status}${step.date ? ' (' + step.date + ')' : ''}`, marginX, y)
    y += 6
  })

  y += 6
  doc.setFont(undefined, 'bold')
  doc.text('Activity Log', marginX, y)
  y += 7
  doc.setFont(undefined, 'normal')
  if (activityLog.value.length) {
    activityLog.value.forEach(log => {
      if (y > 270) { doc.addPage(); y = 20 }
      doc.text(`${log.date} — ${log.status}: ${log.remarks}`, marginX, y)
      y += 6
    })
  } else {
    doc.text('No activity recorded yet.', marginX, y)
  }

  doc.save(`${complaint.value.id}-tracking-report.pdf`)
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.map-pattern {
  background-image: radial-gradient(rgba(37, 99, 235, 0.22) 1px, transparent 1px);
  background-size: 16px 16px;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}
</style>