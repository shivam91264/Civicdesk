<template>
  <!-- Loading state -->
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
            <span>Loading complaint details...</span>
          </div>
          <div class="h-7 w-52 max-w-full rounded-lg bg-slate-200/80 animate-pulse"></div>
          <div class="h-4 w-72 max-w-full rounded-md bg-slate-200/60 animate-pulse"></div>
        </div>
        <div class="flex flex-col sm:flex-row gap-2.5 sm:gap-3 shrink-0 w-full sm:w-auto">
          <div class="h-[42px] w-full sm:w-24 rounded-xl bg-slate-200/70 animate-pulse"></div>
          <div class="h-[42px] w-full sm:w-36 rounded-xl bg-slate-200/80 animate-pulse"></div>
        </div>
      </div>
    </div>

    <!-- Main grid skeleton -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-5 sm:gap-6 items-start">
      <div class="lg:col-span-2 space-y-5 sm:space-y-6">
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3 animate-pulse">
          <div class="h-5 w-32 rounded-md bg-slate-200/80"></div>
          <div class="h-4 w-full rounded bg-slate-200/60"></div>
          <div class="h-4 w-11/12 rounded bg-slate-200/60"></div>
          <div class="h-4 w-3/4 rounded bg-slate-200/50"></div>
        </div>
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-4 animate-pulse">
          <div class="h-5 w-40 rounded-md bg-slate-200/80"></div>
          <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
            <div v-for="n in 3" :key="n" class="h-16 rounded-xl bg-slate-100"></div>
          </div>
          <div class="h-48 sm:h-56 rounded-xl bg-slate-100"></div>
        </div>
      </div>
      <div class="lg:col-span-1 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 gap-5 sm:gap-6 content-start">
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3 animate-pulse">
          <div class="h-3.5 w-28 mx-auto rounded bg-slate-200/70"></div>
          <div class="h-9 w-36 mx-auto rounded-full bg-slate-200/80"></div>
        </div>
        <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3 animate-pulse">
          <div class="h-4 w-36 rounded bg-slate-200/80"></div>
          <div class="h-14 rounded-xl bg-slate-100"></div>
          <div class="h-14 rounded-xl bg-slate-100"></div>
        </div>
        <div class="sm:col-span-2 lg:col-span-1 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-4 animate-pulse">
          <div class="h-4 w-24 rounded bg-slate-200/80"></div>
          <div v-for="n in 4" :key="n" class="flex items-center gap-3">
            <div class="w-6 h-6 rounded-full bg-slate-200/80 shrink-0"></div>
            <div class="h-3.5 w-32 rounded bg-slate-200/60"></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- No complaint selected: let the user pick one instead of a dead end -->
  <div v-else-if="!route.params.id" class="max-w-5xl mx-auto w-full min-w-0 font-sans animate-fade-in">
    <ComplaintPicker
      title="Select a Complaint"
      subtitle="Choose one of your complaints to view its full details."
      action-label="View Details"
      empty-message="No complaints available to view."
      @select="(id) => router.push(`/citizen/complaintdetails/${id}`)"
    />
  </div>

  <!-- Error / not found state -->
  <div
    v-else-if="!complaint"
    class="max-w-2xl mx-auto w-full min-w-0 py-14 sm:py-20 px-5 sm:px-8 text-center bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 font-sans animate-fade-in"
  >
    <div class="w-16 h-16 bg-red-50 ring-1 ring-inset ring-red-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
      <AlertTriangle class="w-7 h-7 text-red-500" aria-hidden="true" />
    </div>
    <p class="text-lg font-bold text-slate-900 tracking-tight">We couldn't load this complaint.</p>
    <p class="text-sm text-slate-500 mt-1.5 max-w-sm mx-auto leading-relaxed">
      It may not exist, or you may not have access to it.
    </p>
    <button
      type="button"
      @click="router.push('/citizen/complaints')"
      class="mt-6 inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
    >
      <ArrowLeft class="w-4 h-4 shrink-0" aria-hidden="true" />
      <span>Back to My Complaints</span>
    </button>
  </div>

  <!-- Main Complaint Details View -->
  <div v-else class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in print:space-y-4">

    <!-- Header Actions -->
    <header class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden print:shadow-none print:border-slate-300">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] print:hidden" aria-hidden="true"></div>
      <div class="p-5 sm:p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="min-w-0">
          <h1 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight leading-tight tabular-nums break-words">
            Complaint #{{ complaint.id }}
          </h1>
          <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
            {{ complaint.title }}
          </p>
        </div>
        <div class="flex flex-col sm:flex-row sm:items-center gap-2.5 sm:gap-3 shrink-0 w-full sm:w-auto print:hidden">
          <button
            type="button"
            @click="printPage"
            class="w-full sm:w-auto min-h-[42px] px-4 py-2.5 bg-white border border-slate-200 rounded-xl text-sm font-semibold text-slate-700 hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 transition-all duration-200 inline-flex items-center justify-center gap-2 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
          >
            <Printer class="w-4 h-4 text-slate-500 shrink-0" aria-hidden="true" />
            <span>Print</span>
          </button>
          <button
            type="button"
            @click="downloadPdf"
            class="w-full sm:w-auto min-h-[42px] px-4 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow transition-all duration-200 inline-flex items-center justify-center gap-2 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
          >
            <Download class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>Download PDF</span>
          </button>
        </div>
      </div>
    </header>

    <!-- Main Layout Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 print:grid-cols-3 gap-5 sm:gap-6 print:gap-4 items-start">

      <!-- Left Column (Main Content - 2/3 width) -->
      <div class="lg:col-span-2 print:col-span-2 space-y-5 sm:space-y-6 print:space-y-4 min-w-0">

        <!-- Complaint Info Card -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 print:shadow-none print:border-slate-300 print:break-inside-avoid min-w-0">
          <div class="flex items-center gap-3 mb-4">
            <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
              <FileText class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Description</h2>
          </div>
          <p class="text-sm sm:text-[15px] text-slate-600 leading-relaxed whitespace-pre-line break-words">
            {{ complaint.description }}
          </p>
        </section>

        <!-- Location Card -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 print:shadow-none print:border-slate-300 print:break-inside-avoid min-w-0">
          <div class="flex items-center gap-3 mb-4 sm:mb-5">
            <div class="w-9 h-9 rounded-xl bg-indigo-50 text-indigo-600 ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
              <MapPin class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Location Details</h2>
          </div>

          <div
            v-if="Object.keys(locationDetails).length"
            class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2.5 sm:gap-3.5 mb-5 print:mb-0"
          >
            <div
              v-for="(val, label) in locationDetails"
              :key="label"
              class="bg-slate-50/75 border border-slate-200/70 rounded-xl p-3 sm:p-3.5 min-w-0 hover:border-slate-300/80 transition-colors print:bg-white print:border-slate-300"
            >
              <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-1">
                {{ label }}
              </p>
              <p class="text-sm font-semibold text-slate-900 leading-snug break-words">
                {{ val }}
              </p>
            </div>
          </div>

          <!-- Maps Placeholder -->
          <div class="relative w-full h-48 sm:h-56 bg-gradient-to-br from-slate-100 via-blue-50/35 to-slate-100 rounded-xl border-2 border-dashed border-slate-300/90 flex flex-col items-center justify-center text-slate-500 gap-2.5 overflow-hidden px-4 text-center print:hidden">
            <div class="absolute inset-0 map-pattern opacity-45 pointer-events-none" aria-hidden="true"></div>
            <div class="relative z-10 w-11 h-11 rounded-xl bg-white shadow-sm ring-1 ring-inset ring-slate-200/90 flex items-center justify-center text-[#2563EB]">
              <MapPin class="w-5 h-5" aria-hidden="true" />
            </div>
            <span class="relative z-10 text-sm font-medium text-slate-500">Google Maps Placeholder</span>
          </div>
        </section>

        <!-- Evidence Card -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 print:shadow-none print:border-slate-300 print:break-inside-avoid min-w-0">
          <div class="flex items-center gap-3 mb-4 sm:mb-5">
            <div class="w-9 h-9 rounded-xl bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
              <Camera class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Uploaded Evidence</h2>
          </div>

          <div
            v-if="images.length"
            :class="[
              'grid gap-3 sm:gap-4',
              images.length === 1 ? 'grid-cols-1 max-w-xl' : 'grid-cols-1 sm:grid-cols-2'
            ]"
          >
            <div
              v-for="(img, i) in images"
              :key="i"
              class="relative group cursor-pointer overflow-hidden rounded-xl aspect-[4/3] border border-slate-200/80 bg-slate-100 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:shadow-md hover:border-slate-300 transition-all duration-300"
            >
              <img
                :src="`http://127.0.0.1:5000${img}`"
                alt="Evidence"
                loading="lazy"
                class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
              />
              <div class="absolute inset-0 bg-slate-900/40 backdrop-blur-[1px] opacity-0 group-hover:opacity-100 flex items-center justify-center transition-opacity duration-200 print:hidden">
                <div class="w-10 h-10 rounded-xl bg-white/20 ring-1 ring-inset ring-white/40 flex items-center justify-center text-white">
                  <Maximize2 class="w-5 h-5" aria-hidden="true" />
                </div>
              </div>
            </div>
          </div>

          <div
            v-else
            class="rounded-xl border border-dashed border-slate-200/90 bg-slate-50/55 py-8 sm:py-10 px-4 text-center flex flex-col items-center gap-2.5"
          >
            <div class="w-10 h-10 rounded-xl bg-white ring-1 ring-inset ring-slate-200/80 flex items-center justify-center text-slate-400">
              <Camera class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm text-slate-500 leading-relaxed max-w-sm">
              No evidence images were attached to this complaint.
            </p>
          </div>
        </section>

      </div>

      <!-- Right Column (Status & Assigned Info - 1/3 width) -->
      <aside class="lg:col-span-1 print:col-span-1 lg:sticky lg:top-24 print:static grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 print:grid-cols-1 gap-5 sm:gap-6 print:gap-4 content-start min-w-0">

        <!-- Status Card -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden print:shadow-none print:border-slate-300 print:break-inside-avoid min-w-0">
          <div :class="['h-1.5 w-full bg-gradient-to-r print:hidden', statusMeta.bar]" aria-hidden="true"></div>
          <div class="p-5 sm:p-6 text-center flex flex-col items-center justify-center">
            <div class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center text-slate-600 mb-3 print:hidden">
              <ShieldCheck class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-2.5">
              Current Status
            </p>
            <span
              :class="[
                'inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-xs sm:text-[13px] font-bold uppercase tracking-wide ring-1 ring-inset max-w-full break-words',
                statusMeta.badge
              ]"
            >
              <span :class="['w-2 h-2 rounded-full shrink-0', statusMeta.dot]" aria-hidden="true"></span>
              <span>{{ complaint.status }}</span>
            </span>
          </div>
        </section>

        <!-- Assigned Personnel Card -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 print:shadow-none print:border-slate-300 print:break-inside-avoid min-w-0">
          <div class="flex items-center gap-3 mb-4">
            <div class="w-9 h-9 rounded-xl bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0">
              <Users class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h3 class="text-sm sm:text-[15px] font-bold text-slate-900 tracking-tight">Assigned Personnel</h3>
          </div>

          <div class="space-y-3">
            <div class="flex items-center gap-3 p-3 rounded-xl bg-slate-50/70 border border-slate-200/70 min-w-0 print:bg-white print:border-slate-300">
              <div
                :class="[
                  'w-10 h-10 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset',
                  complaint.officer?.name
                    ? 'bg-blue-50 text-[#2563EB] ring-blue-600/15'
                    : 'bg-white text-slate-400 ring-slate-200/80'
                ]"
              >
                <User class="w-5 h-5" aria-hidden="true" />
              </div>
              <div class="min-w-0 flex-1">
                <p
                  :class="[
                    'text-sm leading-snug break-words',
                    complaint.officer?.name ? 'font-semibold text-slate-900' : 'font-medium text-slate-500'
                  ]"
                >
                  {{ complaint.officer?.name || 'Not yet assigned' }}
                </p>
                <p class="text-xs font-medium text-slate-500 mt-0.5">Civic Officer</p>
              </div>
            </div>

            <div class="flex items-center gap-3 p-3 rounded-xl bg-slate-50/70 border border-slate-200/70 min-w-0 print:bg-white print:border-slate-300">
              <div
                :class="[
                  'w-10 h-10 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset',
                  complaint.worker?.name
                    ? 'bg-amber-50 text-amber-600 ring-amber-600/15'
                    : 'bg-white text-slate-400 ring-slate-200/80'
                ]"
              >
                <HardHat class="w-5 h-5" aria-hidden="true" />
              </div>
              <div class="min-w-0 flex-1">
                <p
                  :class="[
                    'text-sm leading-snug break-words',
                    complaint.worker?.name ? 'font-semibold text-slate-900' : 'font-medium text-slate-500'
                  ]"
                >
                  {{ complaint.worker?.name || 'Not yet assigned' }}
                </p>
                <p class="text-xs font-medium text-slate-500 mt-0.5">Field Worker</p>
              </div>
            </div>
          </div>
        </section>

        <!-- Timeline Preview -->
        <section class="sm:col-span-2 lg:col-span-1 print:col-span-1 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 print:shadow-none print:border-slate-300 print:break-inside-avoid min-w-0">
          <div class="flex items-center gap-3 mb-5">
            <div class="w-9 h-9 rounded-xl bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0">
              <Clock class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h3 class="text-sm sm:text-[15px] font-bold text-slate-900 tracking-tight">Timeline</h3>
          </div>

          <div>
            <div
              v-for="(step, idx) in timeline"
              :key="step.title"
              class="flex items-stretch gap-3.5 group"
            >
              <!-- Node & Self-Aligning Connector -->
              <div class="flex flex-col items-center shrink-0 w-6">
                <div
                  :class="[
                    'w-6 h-6 rounded-full flex items-center justify-center shrink-0 transition-all',
                    step.completed
                      ? [
                          'bg-emerald-50 text-[#22C55E] ring-1 ring-inset ring-emerald-600/25',
                          step.title === STAGE_LABELS[complaint.status] ? 'shadow-[0_0_0_4px_rgba(16,185,129,0.12)] print:shadow-none' : ''
                        ]
                      : 'bg-slate-50 ring-1 ring-inset ring-slate-300/80'
                  ]"
                >
                  <Check v-if="step.completed" class="w-3.5 h-3.5 stroke-[2.5]" aria-hidden="true" />
                  <span v-else class="w-2 h-2 rounded-full bg-slate-300" aria-hidden="true"></span>
                </div>
                <span
                  v-if="idx < timeline.length - 1"
                  :class="[
                    'w-[2px] flex-1 my-1 rounded-full min-h-[20px]',
                    step.completed && timeline[idx + 1]?.completed ? 'bg-emerald-300/90' : 'bg-slate-200/85'
                  ]"
                  aria-hidden="true"
                ></span>
              </div>

              <!-- Label & Date -->
              <div class="flex-1 min-w-0 pb-4 group-last:pb-0 pt-0.5">
                <p
                  :class="[
                    'text-sm leading-snug break-words',
                    step.completed ? 'font-semibold text-slate-900' : 'font-medium text-slate-400'
                  ]"
                >
                  {{ step.title }}
                </p>
                <p v-if="step.date" class="text-xs font-medium text-slate-400 tabular-nums mt-0.5">
                  {{ step.date }}
                </p>
              </div>
            </div>
          </div>

          <button
            type="button"
            @click="router.push(`/citizen/track/${rawId}`)"
            class="w-full mt-5 min-h-[42px] px-4 py-2.5 bg-blue-50/70 hover:bg-[#2563EB] text-[#2563EB] hover:text-white border border-blue-200/80 hover:border-[#2563EB] rounded-xl text-sm font-semibold inline-flex items-center justify-center gap-1.5 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1 print:hidden"
          >
            <span>View Complete Timeline</span>
            <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
          </button>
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
import ComplaintPicker from '@/components/dashboard/ComplaintPicker.vue'
import {
  Printer, Download, MapPin, Camera, Maximize2,
  User, HardHat, ShieldCheck, FileText, Users,
  Clock, Check, ChevronRight, ArrowLeft, AlertTriangle, Loader2
} from 'lucide-vue-next'

defineProps({ id: { type: String, default: null } })

const route = useRoute()
const router = useRouter()
const isLoading = ref(true)

const complaint = ref(null)
const locationDetails = ref({})
const images = ref([])
const timeline = ref([])
const rawId = ref(null)

const STAGE_ORDER = ['Pending', 'Under Review', 'Assigned', 'In Progress', 'Resolved', 'Closed']
const STAGE_LABELS = { Pending: 'Submitted', 'Under Review': 'Under Review', Assigned: 'Assigned', 'In Progress': 'In Progress', Resolved: 'Resolved', Closed: 'Closed' }

const STATUS_STYLES = {
  Pending:        { badge: 'bg-amber-50 text-amber-700 ring-amber-600/20',       dot: 'bg-amber-500', bar: 'from-amber-400 to-amber-500' },
  'Under Review': { badge: 'bg-sky-50 text-sky-700 ring-sky-600/20',             dot: 'bg-sky-500',   bar: 'from-sky-400 to-blue-500' },
  Assigned:       { badge: 'bg-indigo-50 text-indigo-700 ring-indigo-600/20',    dot: 'bg-indigo-500', bar: 'from-indigo-500 to-blue-600' },
  'In Progress':  { badge: 'bg-blue-50 text-[#2563EB] ring-blue-600/20',         dot: 'bg-[#2563EB]', bar: 'from-[#1E40AF] via-[#2563EB] to-[#3B82F6]' },
  Resolved:       { badge: 'bg-emerald-50 text-emerald-700 ring-emerald-600/20', dot: 'bg-[#22C55E]', bar: 'from-emerald-400 to-emerald-600' },
  Closed:         { badge: 'bg-slate-100 text-slate-700 ring-slate-500/20',      dot: 'bg-slate-500', bar: 'from-slate-400 to-slate-600' },
}

const statusMeta = computed(() => {
  return STATUS_STYLES[complaint.value?.status] || STATUS_STYLES['In Progress']
})

const fetchComplaintDetails = async () => {
  if (!route.params.id) {
    complaint.value = null
    isLoading.value = false
    return
  }
  isLoading.value = true
  try {
    const token = localStorage.getItem('token')
    const id = route.params.id

    // The plain /complaints/:id endpoint has full complaint fields but no
    // activity history — that lives on the separate /tracking endpoint, so
    // fetch both for this page's details + timeline preview.
    const [{ data }, { data: trackingData }] = await Promise.all([
      axios.get(`http://127.0.0.1:5000/api/citizen/complaints/${id}`, {
        headers: { Authorization: `Bearer ${token}` }
      }),
      axios.get(`http://127.0.0.1:5000/api/citizen/complaints/${id}/tracking`, {
        headers: { Authorization: `Bearer ${token}` }
      })
    ])
    const c = data.complaint
    rawId.value = c.raw_id
    complaint.value = {
      id: c.id,
      title: c.title,
      category: c.category,
      status: c.status,
      priority: c.priority,
      submittedAt: c.created_at ? new Date(c.created_at).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: '2-digit' }) : '',
      description: c.description,
      has_feedback: c.has_feedback,
      officer: c.officer,
      worker: c.worker,
    }
    images.value = c.images || []

    locationDetails.value = Object.fromEntries(
      Object.entries({
        City: c.city, Ward: c.ward, Area: c.area, Street: c.street, Landmark: c.landmark
      }).filter(([, val]) => !!val)
    )

    const currentIndex = STAGE_ORDER.indexOf(c.status)
    timeline.value = STAGE_ORDER.map((stage, index) => {
      const logEntry = trackingData.activity_log.find(l => l.new_status === stage)
      return {
        title: STAGE_LABELS[stage],
        completed: index <= currentIndex,
        date: logEntry?.changed_at
          ? new Date(logEntry.changed_at).toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' })
          : ''
      }
    })
  } catch (err) {
    complaint.value = null
    if (err.response?.status === 401) router.push('/login')
    console.error('ComplaintDetails fetch error:', err)
  } finally {
    isLoading.value = false
  }
}

onMounted(fetchComplaintDetails)
// Vue Router reuses this component instance when navigating between
// /citizen/complaintdetails and /citizen/complaintdetails/:id (same route,
// different param) — onMounted alone won't re-fire, so re-fetch on id change.
watch(() => route.params.id, fetchComplaintDetails)

const printPage = () => window.print()

const downloadPdf = () => {
  if (!complaint.value) return
  const doc = new jsPDF()
  const marginX = 14
  const pageWidth = doc.internal.pageSize.getWidth()
  let y = 20

  doc.setFontSize(18)
  doc.setFont(undefined, 'bold')
  doc.text('CivicDesk — Complaint Report', marginX, y)
  y += 12

  doc.setFontSize(11)
  doc.setFont(undefined, 'normal')
  const fields = [
    ['Complaint ID', complaint.value.id],
    ['Title', complaint.value.title],
    ['Category', complaint.value.category],
    ['Status', complaint.value.status],
    ['Priority', complaint.value.priority],
    ['Submitted', complaint.value.submittedAt],
  ]
  fields.forEach(([label, value]) => {
    doc.setFont(undefined, 'bold')
    doc.text(`${label}:`, marginX, y)
    doc.setFont(undefined, 'normal')
    doc.text(String(value ?? '—'), marginX + 40, y)
    y += 8
  })

  y += 4
  doc.setFont(undefined, 'bold')
  doc.text('Description', marginX, y)
  y += 7
  doc.setFont(undefined, 'normal')
  const descLines = doc.splitTextToSize(complaint.value.description || 'No description provided.', pageWidth - marginX * 2)
  doc.text(descLines, marginX, y)
  y += descLines.length * 6 + 8

  if (Object.keys(locationDetails.value).length) {
    doc.setFont(undefined, 'bold')
    doc.text('Location', marginX, y)
    y += 7
    doc.setFont(undefined, 'normal')
    Object.entries(locationDetails.value).forEach(([label, value]) => {
      doc.text(`${label}: ${value}`, marginX, y)
      y += 6
    })
    y += 6
  }

  if (timeline.value.length) {
    doc.setFont(undefined, 'bold')
    doc.text('Status Timeline', marginX, y)
    y += 7
    doc.setFont(undefined, 'normal')
    timeline.value.forEach(step => {
      const status = step.completed ? 'Completed' : 'Pending'
      doc.text(`${step.title}: ${status}${step.date ? ' (' + step.date + ')' : ''}`, marginX, y)
      y += 6
    })
  }

  doc.save(`${complaint.value.id}-report.pdf`)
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