<template>
  <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 custom-scrollbar font-sans">
    <div class="max-w-[1400px] mx-auto space-y-5 sm:space-y-6 animate-fade-in">
      <!-- Header -->
      <header class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div class="min-w-0">
          <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
            <router-link to="/admin/dashboard" class="hover:text-[#2563EB] transition-colors">Dashboard</router-link>
            <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="text-slate-900 font-semibold">Department Applications</span>
          </nav>
          <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
            Department Applications
          </h1>
          <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
            Review worker requests to transfer into a department.
          </p>
        </div>
      </header>

      <!-- Summary Cards -->
      <section class="grid grid-cols-1 sm:grid-cols-3 gap-3 sm:gap-4" aria-label="Application counts">
        <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center sm:flex-col sm:items-start lg:flex-row lg:items-center gap-3.5 sm:gap-3 lg:gap-4 min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200">
          <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 transition-transform duration-200 group-hover:scale-105">
            <Clock class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
              {{ counts.pending ?? 0 }}
            </p>
            <p class="text-[11px] sm:text-xs font-semibold text-slate-500 uppercase tracking-wide mt-1.5 leading-snug break-words">
              Pending Review
            </p>
          </div>
        </div>

        <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center sm:flex-col sm:items-start lg:flex-row lg:items-center gap-3.5 sm:gap-3 lg:gap-4 min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200">
          <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 transition-transform duration-200 group-hover:scale-105">
            <CheckCircle class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
              {{ counts.approved ?? 0 }}
            </p>
            <p class="text-[11px] sm:text-xs font-semibold text-slate-500 uppercase tracking-wide mt-1.5 leading-snug break-words">
              Approved
            </p>
          </div>
        </div>

        <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center sm:flex-col sm:items-start lg:flex-row lg:items-center gap-3.5 sm:gap-3 lg:gap-4 min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200">
          <div class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 transition-transform duration-200 group-hover:scale-105">
            <XCircle class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
              {{ counts.rejected ?? 0 }}
            </p>
            <p class="text-[11px] sm:text-xs font-semibold text-slate-500 uppercase tracking-wide mt-1.5 leading-snug break-words">
              Rejected
            </p>
          </div>
        </div>
      </section>

      <!-- Filter Tabs -->
      <div
        role="group"
        aria-label="Filter applications by status"
        class="grid grid-cols-2 min-[420px]:grid-cols-4 sm:inline-flex gap-1 p-1 bg-slate-100/90 border border-slate-200/80 rounded-xl w-full sm:w-auto shadow-[0_1px_2px_rgba(15,23,42,0.03)]"
      >
        <button
          v-for="tab in tabs"
          :key="tab"
          type="button"
          :aria-pressed="activeTab === tab"
          @click="activeTab = tab; loadApplications()"
          :class="[
            'px-3 sm:px-4 py-2 min-h-[38px] rounded-lg text-xs sm:text-sm font-semibold transition-all duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
            activeTab === tab
              ? 'bg-[#2563EB] text-white shadow-sm'
              : 'text-slate-600 hover:text-slate-900 hover:bg-white/75'
          ]"
        >
          {{ tab }}
        </button>
      </div>

      <!-- Loading State -->
      <div
        v-if="loading"
        class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
      >
        <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
        <p class="text-sm font-medium">Loading applications…</p>
      </div>

      <!-- Error State -->
      <div
        v-else-if="loadError"
        role="alert"
        class="bg-red-50/90 rounded-2xl shadow-[0_1px_2px_rgba(220,38,38,0.05)] border border-red-200/90 py-12 px-6 flex flex-col items-center justify-center text-center gap-3 text-red-700"
      >
        <div class="w-11 h-11 rounded-xl bg-white ring-1 ring-inset ring-red-600/15 flex items-center justify-center text-red-600">
          <AlertTriangle class="w-5 h-5" aria-hidden="true" />
        </div>
        <p class="text-sm font-medium break-words max-w-md">{{ loadError }}</p>
      </div>

      <!-- Empty State -->
      <div
        v-else-if="applications.length === 0"
        class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 sm:py-20 px-6 text-center"
      >
        <div class="w-14 h-14 rounded-2xl bg-slate-100 ring-1 ring-inset ring-slate-500/10 flex items-center justify-center mx-auto mb-4 text-slate-400">
          <Inbox class="w-7 h-7" aria-hidden="true" />
        </div>
        <p class="text-sm sm:text-[15px] font-medium text-slate-500">No applications here.</p>
      </div>

      <!-- Data Views -->
      <template v-else>
        <!-- Desktop & Tablet Table -->
        <section class="hidden md:block bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0">
          <div class="overflow-x-auto custom-scrollbar">
            <table class="w-full text-left text-sm border-collapse min-w-[780px]">
              <thead class="bg-slate-50/90 text-slate-500 font-semibold text-[11px] uppercase tracking-wider border-b border-slate-200/80">
                <tr>
                  <th class="px-5 py-3.5 whitespace-nowrap">Worker</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Current Dept</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Applying To</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Applied</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Status</th>
                  <th class="px-5 py-3.5 text-right whitespace-nowrap">Actions</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr
                  v-for="app in applications"
                  :key="app.id"
                  class="hover:bg-slate-50/80 transition-colors"
                >
                  <td class="px-5 py-3.5 whitespace-nowrap">
                    <div class="flex items-center gap-3">
                      <div class="w-9 h-9 rounded-full bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center text-xs font-bold shrink-0">
                        {{ (app.workerName || '?').charAt(0).toUpperCase() }}
                      </div>
                      <div class="min-w-0">
                        <p class="font-semibold text-slate-900 leading-snug">{{ app.workerName }}</p>
                        <p class="text-xs text-slate-500 mt-0.5">{{ app.workerEmail }}</p>
                      </div>
                    </div>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap">
                    <span v-if="app.currentDepartment" class="text-slate-600 font-medium">{{ app.currentDepartment }}</span>
                    <span v-else class="text-slate-400 italic text-[13px]">Unassigned</span>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap">
                    <div class="inline-flex items-center gap-2 font-semibold text-slate-900">
                      <Building2 class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
                      <span>{{ app.departmentName }}</span>
                    </div>
                  </td>
                  <td class="px-4 py-3.5 text-slate-600 whitespace-nowrap tabular-nums">
                    <span class="inline-flex items-center gap-1.5 text-[13px]">
                      <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span>{{ formatDate(app.appliedAt) }}</span>
                    </span>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap">
                    <span :class="['px-2.5 py-1 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5', statusBadge(app.status)]">
                      <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                      {{ app.status }}
                    </span>
                  </td>
                  <td class="px-5 py-3.5 text-right whitespace-nowrap">
                    <div v-if="app.status === 'Pending'" class="flex items-center justify-end gap-2">
                      <button
                        type="button"
                        @click="openReview(app, 'Approved')"
                        class="inline-flex items-center gap-1.5 px-3 py-1.5 min-h-[34px] bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/25 hover:bg-emerald-600 hover:text-white hover:ring-emerald-600 text-xs font-semibold rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
                      >
                        <Check class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                        <span>Approve</span>
                      </button>
                      <button
                        type="button"
                        @click="openReview(app, 'Rejected')"
                        class="inline-flex items-center gap-1.5 px-3 py-1.5 min-h-[34px] bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/25 hover:bg-red-600 hover:text-white hover:ring-red-600 text-xs font-semibold rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                      >
                        <X class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                        <span>Reject</span>
                      </button>
                    </div>
                    <span
                      v-else
                      class="inline-block max-w-[220px] truncate align-middle text-xs text-slate-500"
                      :title="app.remark || undefined"
                    >
                      {{ app.remark || '—' }}
                    </span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- Mobile Card List -->
        <section class="md:hidden space-y-3">
          <article
            v-for="app in applications"
            :key="app.id"
            class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3.5 min-w-0"
          >
            <!-- Top Row: Worker + Status -->
            <div class="flex items-start justify-between gap-2.5">
              <div class="flex items-center gap-2.5 min-w-0">
                <div class="w-9 h-9 rounded-full bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center text-xs font-bold shrink-0">
                  {{ (app.workerName || '?').charAt(0).toUpperCase() }}
                </div>
                <div class="min-w-0">
                  <p class="font-semibold text-slate-900 text-sm leading-snug break-words">{{ app.workerName }}</p>
                  <p class="text-xs text-slate-500 break-all mt-0.5">{{ app.workerEmail }}</p>
                </div>
              </div>
              <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5 shrink-0', statusBadge(app.status)]">
                <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                {{ app.status }}
              </span>
            </div>

            <!-- Department Transfer Details -->
            <div class="grid grid-cols-1 min-[360px]:grid-cols-2 gap-2.5 bg-slate-50/80 border border-slate-200/70 rounded-xl p-3">
              <div class="min-w-0">
                <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Current Dept</p>
                <p v-if="app.currentDepartment" class="text-xs font-medium text-slate-700 break-words">
                  {{ app.currentDepartment }}
                </p>
                <p v-else class="text-xs text-slate-400 italic">Unassigned</p>
              </div>
              <div class="min-w-0">
                <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Applying To</p>
                <p class="text-xs font-semibold text-slate-900 break-words inline-flex items-center gap-1.5">
                  <Building2 class="w-3.5 h-3.5 text-[#2563EB] shrink-0" aria-hidden="true" />
                  <span class="break-words">{{ app.departmentName }}</span>
                </p>
              </div>
            </div>

            <!-- Applied Date -->
            <div class="flex items-center justify-between gap-2 text-xs">
              <span class="font-semibold text-slate-400 uppercase tracking-wider text-[10px]">Applied</span>
              <span class="inline-flex items-center gap-1.5 text-slate-600 font-medium tabular-nums">
                <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span>{{ formatDate(app.appliedAt) }}</span>
              </span>
            </div>

            <!-- Actions / Remark -->
            <div class="pt-3 border-t border-slate-100">
              <div v-if="app.status === 'Pending'" class="grid grid-cols-2 gap-2.5">
                <button
                  type="button"
                  @click="openReview(app, 'Approved')"
                  class="w-full inline-flex items-center justify-center gap-1.5 px-3 py-2 min-h-[40px] bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/25 hover:bg-emerald-600 hover:text-white text-xs font-semibold rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
                >
                  <Check class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                  <span>Approve</span>
                </button>
                <button
                  type="button"
                  @click="openReview(app, 'Rejected')"
                  class="w-full inline-flex items-center justify-center gap-1.5 px-3 py-2 min-h-[40px] bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/25 hover:bg-red-600 hover:text-white text-xs font-semibold rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                >
                  <X class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                  <span>Reject</span>
                </button>
              </div>
              <p v-else class="text-xs text-slate-500 leading-relaxed break-words">
                {{ app.remark || '—' }}
              </p>
            </div>
          </article>
        </section>
      </template>
    </div>
  </main>

  <!-- Review Modal -->
  <Teleport to="body">
    <Transition name="modal" :duration="220">
      <div
        v-if="reviewApp"
        class="fixed inset-0 z-50 flex items-center justify-center p-3.5 sm:p-4 font-sans"
        role="dialog"
        aria-modal="true"
        aria-labelledby="review-modal-title"
      >
        <div
          class="modal-backdrop fixed inset-0 bg-slate-900/45 backdrop-blur-[2px]"
          @click="closeReview"
        ></div>

        <div class="modal-panel relative bg-white rounded-2xl w-full max-w-md shadow-2xl border border-slate-200/80 overflow-hidden">
          <!-- Modal Header -->
          <div class="p-4 sm:p-5 border-b border-slate-100 bg-slate-50/80 flex items-center justify-between gap-3">
            <div class="flex items-center gap-3 min-w-0">
              <div
                :class="[
                  'w-9 h-9 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset',
                  reviewDecision === 'Approved'
                    ? 'bg-emerald-50 text-emerald-600 ring-emerald-600/15'
                    : 'bg-red-50 text-red-600 ring-red-600/15'
                ]"
              >
                <CheckCircle v-if="reviewDecision === 'Approved'" class="w-5 h-5" aria-hidden="true" />
                <XCircle v-else class="w-5 h-5" aria-hidden="true" />
              </div>
              <h3 id="review-modal-title" class="font-bold text-base sm:text-lg text-slate-900 leading-snug truncate">
                {{ reviewDecision }} Application
              </h3>
            </div>
            <button
              type="button"
              :disabled="submitting"
              @click="closeReview"
              aria-label="Close modal"
              class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 disabled:opacity-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <!-- Modal Body -->
          <div class="p-4 sm:p-6 space-y-4">
            <div class="bg-slate-50/80 border border-slate-200/70 rounded-xl p-3.5 text-sm text-slate-600 leading-relaxed break-words">
              <strong class="font-semibold text-slate-900">{{ reviewApp.workerName }}</strong>
              <span class="mx-1.5 text-slate-400 font-medium">→</span>
              <strong class="font-semibold text-slate-900">{{ reviewApp.departmentName }}</strong>
            </div>

            <div>
              <label for="review-remark" class="block text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-1.5">
                Remark {{ reviewDecision === 'Rejected' ? '(required)' : '(optional)' }}
              </label>
              <textarea
                id="review-remark"
                v-model="reviewRemark"
                rows="3"
                maxlength="500"
                class="w-full p-3 bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none resize-y min-h-[92px] transition-all"
              ></textarea>
            </div>

            <div
              v-if="reviewError"
              role="alert"
              class="flex items-start gap-2 p-3 rounded-xl bg-red-50/90 border border-red-200/90 text-xs sm:text-sm text-red-700 font-medium"
            >
              <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="break-words">{{ reviewError }}</span>
            </div>
          </div>

          <!-- Modal Footer -->
          <div class="p-4 sm:p-5 border-t border-slate-100 bg-slate-50/60 flex flex-col-reverse min-[360px]:flex-row gap-2.5">
            <button
              type="button"
              :disabled="submitting"
              @click="closeReview"
              class="flex-1 py-2.5 px-4 min-h-[42px] bg-white border border-slate-200 text-slate-700 font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors text-sm disabled:opacity-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Cancel
            </button>
            <button
              type="button"
              @click="submitReview"
              :disabled="submitting"
              :class="[
                'flex-1 py-2.5 px-4 min-h-[42px] text-white font-semibold rounded-xl transition-colors shadow-sm text-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-1',
                reviewDecision === 'Approved'
                  ? 'bg-emerald-600 hover:bg-emerald-700 focus-visible:ring-emerald-500/50'
                  : 'bg-red-600 hover:bg-red-700 focus-visible:ring-red-500/50'
              ]"
            >
              <span v-if="submitting" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
              <span>{{ submitting ? 'Saving…' : `Confirm ${reviewDecision}` }}</span>
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import axios from 'axios'
import {
  Clock, CheckCircle, XCircle, ChevronRight, AlertTriangle,
  Inbox, Building2, Calendar, Check, X
} from 'lucide-vue-next'

const API_BASE = 'http://127.0.0.1:5000/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const loading = ref(true)
const loadError = ref('')
const applications = ref([])
const counts = ref({})
const activeTab = ref('Pending')
const tabs = ['Pending', 'Approved', 'Rejected', 'All']

const reviewApp = ref(null)
const reviewDecision = ref('Approved')
const reviewRemark = ref('')
const reviewError = ref('')
const submitting = ref(false)

const statusBadge = (status) => {
  const map = {
    'Pending': 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20',
    'Approved': 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20',
    'Rejected': 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20',
    'Withdrawn': 'bg-slate-200/80 text-slate-600 ring-1 ring-inset ring-slate-500/20'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15'
}

function formatDate(iso) {
  if (!iso) return '—'
  return new Date(iso).toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' })
}

async function loadApplications() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/admin/department-applications`, {
      headers: authHeaders(),
      params: { status: activeTab.value }
    })
    applications.value = data.applications || []
    counts.value = data.counts || {}
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load applications.'
  } finally {
    loading.value = false
  }
}

function openReview(app, decision) {
  reviewApp.value = app
  reviewDecision.value = decision
  reviewRemark.value = ''
  reviewError.value = ''
}

function closeReview() {
  if (!submitting.value) reviewApp.value = null
}

function handleKeydown(e) {
  if (e.key === 'Escape' && reviewApp.value) closeReview()
}

async function submitReview() {
  reviewError.value = ''
  if (reviewDecision.value === 'Rejected' && !reviewRemark.value.trim()) {
    reviewError.value = 'A remark is required when rejecting an application.'
    return
  }
  submitting.value = true
  try {
    await axios.patch(`${API_BASE}/admin/department-applications/${reviewApp.value.id}`, {
      status: reviewDecision.value,
      remark: reviewRemark.value.trim()
    }, { headers: authHeaders() })
    reviewApp.value = null
    await loadApplications()
  } catch (err) {
    reviewError.value = err.response?.data?.message || 'Failed to submit review.'
  } finally {
    submitting.value = false
  }
}

onMounted(() => {
  loadApplications()
  window.addEventListener('keydown', handleKeydown)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown)
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans { font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }

.animate-fade-in { animation: fadeIn 0.35s ease-out forwards; }
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Modal Enter / Leave Transition */
.modal-enter-active .modal-backdrop,
.modal-leave-active .modal-backdrop { transition: opacity 0.18s ease; }
.modal-enter-from .modal-backdrop,
.modal-leave-to .modal-backdrop { opacity: 0; }

.modal-enter-active .modal-panel,
.modal-leave-active .modal-panel { transition: opacity 0.2s ease, transform 0.22s cubic-bezier(0.16, 1, 0.3, 1); }
.modal-enter-from .modal-panel,
.modal-leave-to .modal-panel { opacity: 0; transform: scale(0.96) translateY(6px); }

/* Custom Scrollbars */
.custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 999px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #94A3B8; }
</style>