<template>
  <div class="w-full max-w-[1400px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Header & Breadcrumb -->
    <header class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 min-w-0">
      <div class="min-w-0">
        <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-1.5 text-xs sm:text-[13px] font-medium text-slate-500 mb-2">
          <router-link
            to="/officer/dashboard"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Dashboard
          </router-link>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Profile</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <User class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Officer Profile
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Manage your professional details and monitor performance.
            </p>
          </div>
        </div>
      </div>
    </header>

    <!-- Error Alert -->
    <div
      v-if="loadError"
      role="alert"
      class="bg-red-50/90 border border-red-200/80 text-red-700 text-sm rounded-2xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 shadow-sm"
    >
      <div class="flex items-start gap-2.5 min-w-0">
        <AlertCircle class="w-5 h-5 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
        <span class="font-medium leading-snug break-words">{{ loadError }}</span>
      </div>
      <button
        type="button"
        @click="fetchProfile"
        class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Overview Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left: Profile Info & Performance -->
      <aside class="lg:col-span-5 xl:col-span-4 space-y-5 sm:space-y-6 min-w-0">

        <!-- Profile Summary Card -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden">
          <!-- Subtle Brand Cover Banner -->
          <div class="h-20 sm:h-24 bg-gradient-to-br from-[#1E3A8A] via-[#1E40AF] to-[#2563EB] relative overflow-hidden" aria-hidden="true">
            <div class="absolute -top-10 -right-8 w-40 h-40 bg-white opacity-10 rounded-full blur-2xl"></div>
            <div class="absolute -bottom-10 -left-8 w-36 h-36 bg-blue-300 opacity-15 rounded-full blur-2xl"></div>
          </div>

          <div class="px-5 sm:px-6 pb-6 flex flex-col items-center text-center">
            <div class="relative -mt-12 sm:-mt-14 mb-4">
              <img
                :src="profile.profilePhoto ? `${API_ORIGIN}${profile.profilePhoto}` : defaultAvatar"
                :alt="profile.fullName ? `${profile.fullName} profile photo` : 'Officer profile photo'"
                class="w-24 h-24 sm:w-28 sm:h-28 rounded-full object-cover ring-4 ring-white shadow-md bg-slate-100"
              />
              <div
                class="absolute bottom-1 right-1 w-5 h-5 bg-emerald-500 border-[3px] border-white rounded-full shadow-sm"
                aria-hidden="true"
              ></div>
            </div>

            <h2 class="text-xl font-extrabold text-slate-900 tracking-[-0.02em] leading-tight break-words max-w-full">
              {{ profile.fullName || 'Loading…' }}
            </h2>

            <p class="text-xs sm:text-sm text-slate-500 font-medium mt-1.5 mb-5 leading-relaxed break-words max-w-full">
              ID: <span class="font-mono font-semibold text-slate-700">{{ profile.empId }}</span><span v-if="profile.department"> | {{ profile.department }}</span>
            </p>

            <button
              type="button"
              @click="openEditModal"
              class="w-full sm:w-auto min-h-[42px] px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white text-sm font-bold rounded-xl shadow-[0_4px_14px_-4px_rgba(37,99,235,0.45)] transition-all inline-flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
            >
              <Edit class="w-4 h-4 shrink-0" aria-hidden="true" />
              <span>Edit Profile</span>
            </button>
          </div>
        </section>

        <!-- Performance Stats -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 sm:p-6">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 mb-4 flex items-center gap-2.5 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <TrendingUp class="w-4 h-4" />
            </span>
            <span>Performance Stats</span>
          </h3>

          <div class="grid grid-cols-2 gap-3">
            <div class="p-3.5 sm:p-4 bg-emerald-50/60 rounded-xl border border-emerald-100/90 hover:border-emerald-200 transition-colors min-w-0">
              <div class="flex items-center justify-between gap-1.5 mb-2">
                <p class="text-[10px] sm:text-[11px] uppercase font-bold tracking-[0.06em] text-slate-500 truncate">Resolved</p>
                <CheckCircle class="w-3.5 h-3.5 text-emerald-500 shrink-0" aria-hidden="true" />
              </div>
              <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tabular-nums leading-none truncate">
                {{ profile.resolvedCount ?? '—' }}
              </p>
            </div>

            <div class="p-3.5 sm:p-4 bg-amber-50/60 rounded-xl border border-amber-100/90 hover:border-amber-200 transition-colors min-w-0">
              <div class="flex items-center justify-between gap-1.5 mb-2">
                <p class="text-[10px] sm:text-[11px] uppercase font-bold tracking-[0.06em] text-slate-500 truncate">Rating</p>
                <TrendingUp class="w-3.5 h-3.5 text-amber-500 shrink-0" aria-hidden="true" />
              </div>
              <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tabular-nums leading-none flex items-center gap-1 truncate">
                <span>{{ profile.avgRating ?? '—' }}</span>
                <span v-if="profile.avgRating" class="text-sm sm:text-base text-amber-500 leading-none">★</span>
              </p>
            </div>
          </div>
        </section>

      </aside>

      <!-- Right: Detailed Info & Activity -->
      <div class="lg:col-span-7 xl:col-span-8 space-y-5 sm:space-y-6 min-w-0">

        <!-- Personal/Professional Info -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
          <div class="px-5 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/60 flex items-center gap-2.5">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <Briefcase class="w-4 h-4" />
            </span>
            <h3 class="font-bold text-sm sm:text-base text-slate-900 tracking-tight">Professional Details</h3>
          </div>

          <div class="p-4 sm:p-6 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2 gap-3 sm:gap-4">
            <div
              v-for="(val, label) in profInfo"
              :key="label"
              class="p-3.5 sm:p-4 rounded-xl bg-slate-50/70 border border-slate-100 hover:border-slate-200/90 hover:bg-slate-50 transition-colors flex items-start gap-3 min-w-0"
            >
              <div
                class="w-9 h-9 rounded-lg bg-white text-slate-500 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.03)]"
                aria-hidden="true"
              >
                <component :is="detailIcon(label)" class="w-4 h-4" />
              </div>
              <div class="min-w-0 flex-1">
                <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] truncate">{{ label }}</p>
                <p
                  class="text-sm font-bold text-slate-900 mt-1 leading-snug break-words [overflow-wrap:anywhere]"
                  :class="tabularField(label) ? 'tabular-nums' : ''"
                >
                  {{ val || '—' }}
                </p>
              </div>
            </div>
          </div>
        </section>

        <!-- Recent Activities -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
          <div class="px-5 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/60 flex items-center gap-2.5">
            <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0" aria-hidden="true">
              <Activity class="w-4 h-4" />
            </span>
            <h3 class="font-bold text-sm sm:text-base text-slate-900 tracking-tight">Recent Activities</h3>
          </div>

          <div class="p-5 sm:p-6">
            <div v-if="activities.length" class="relative space-y-4">
              <!-- Continuous timeline line centered on the 12px dots -->
              <div class="absolute left-[5px] top-3 bottom-3 w-0.5 bg-slate-100 pointer-events-none" aria-hidden="true"></div>

              <div v-for="act in activities" :key="act.id" class="relative pl-7 group min-w-0">
                <div
                  class="absolute left-0 top-3 w-3 h-3 bg-[#2563EB] rounded-full ring-4 ring-white shadow-sm group-hover:scale-110 motion-reduce:group-hover:scale-100 transition-transform"
                  aria-hidden="true"
                ></div>
                <div class="p-3 rounded-xl bg-slate-50/40 hover:bg-slate-50 border border-transparent hover:border-slate-200/70 transition-colors min-w-0">
                  <p class="text-sm font-bold text-slate-900 leading-snug break-words">{{ act.description }}</p>
                  <p class="text-xs text-slate-500 mt-1.5 flex flex-wrap items-center gap-1.5 tabular-nums">
                    <span>{{ act.date }}</span>
                    <template v-if="act.complaintId">
                      <span class="text-slate-300" aria-hidden="true">•</span>
                      <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-[11px] font-semibold text-slate-700 break-all">
                        {{ act.complaintId }}
                      </span>
                    </template>
                  </p>
                </div>
              </div>
            </div>

            <div v-else class="py-10 text-center">
              <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3">
                <Activity class="w-5 h-5 text-slate-300" aria-hidden="true" />
              </div>
              <p class="text-sm font-medium text-slate-400">No recent activity yet.</p>
            </div>
          </div>
        </section>

      </div>
    </div>

    <!-- Modals (Teleported) -->
    <Teleport to="body">
      <!-- Edit Profile Modal -->
      <div
        v-if="activeModal === 'edit'"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="activeModal = null"
      >
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Edit Profile"
          class="bg-white rounded-2xl w-full max-w-lg shadow-2xl border border-slate-200/80 overflow-hidden flex flex-col max-h-[90vh]"
        >
          <!-- Modal Header -->
          <div class="px-5 sm:px-6 py-4 border-b border-slate-100 flex items-center justify-between gap-3 shrink-0">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Edit Profile</h3>
            <button
              type="button"
              @click="activeModal = null"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <!-- Modal Body -->
          <div class="p-5 sm:p-6 overflow-y-auto custom-scrollbar space-y-4">
            <div>
              <label for="edit-full-name" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">
                Full Name
              </label>
              <input
                id="edit-full-name"
                v-model="editForm.fullName"
                type="text"
                class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>

            <div>
              <label for="edit-mobile" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">
                Mobile
              </label>
              <input
                id="edit-mobile"
                v-model="editForm.mobile"
                type="text"
                maxlength="10"
                class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 tabular-nums focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>

            <div>
              <label for="edit-gender" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">
                Gender
              </label>
              <div class="relative">
                <select
                  id="edit-gender"
                  v-model="editForm.gender"
                  class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                >
                  <option value="">Select</option>
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                  <option value="Other">Other</option>
                </select>
                <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
            </div>

            <div>
              <label for="edit-photo" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">
                Profile Photo
              </label>
              <input
                id="edit-photo"
                type="file"
                accept="image/png,image/jpeg"
                @change="onPhotoSelected"
                class="w-full p-2 bg-slate-50/90 border border-slate-200/90 rounded-xl text-xs sm:text-sm text-slate-600 file:mr-3 file:py-1.5 file:px-3.5 file:rounded-lg file:border-0 file:text-xs file:font-bold file:bg-blue-50 file:text-[#2563EB] hover:file:bg-blue-100 file:cursor-pointer file:transition-colors focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10"
              />
            </div>

            <div
              v-if="editError"
              role="alert"
              class="flex items-start gap-2 bg-red-50/90 border border-red-200/80 text-red-700 text-xs sm:text-sm font-medium rounded-xl px-3.5 py-2.5"
            >
              <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="break-words">{{ editError }}</span>
            </div>
          </div>

          <!-- Modal Footer -->
          <div class="px-5 sm:px-6 py-4 bg-slate-50/80 border-t border-slate-100 flex flex-col-reverse sm:flex-row sm:justify-end gap-2.5 shrink-0">
            <button
              type="button"
              @click="activeModal = null"
              class="w-full sm:w-auto min-h-[42px] px-4 py-2 bg-white hover:bg-slate-100 border border-slate-200/90 rounded-xl text-sm font-semibold text-slate-700 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Cancel
            </button>
            <button
              type="button"
              @click="saveProfile"
              :disabled="isSaving"
              class="w-full sm:w-auto min-h-[42px] px-5 py-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white rounded-xl text-sm font-bold shadow-sm transition-all inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
            >
              <Loader2 v-if="isSaving" class="w-4 h-4 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
              <span>{{ isSaving ? 'Saving…' : 'Save Changes' }}</span>
            </button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { API_ORIGIN } from '@/config/api'
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import {
  TrendingUp, Briefcase, Activity, ChevronRight, ChevronDown,
  User, Edit, X, AlertCircle, RefreshCw, Mail, Phone,
  BadgeCheck, Building, Calendar, ShieldCheck, Clock,
  CheckCircle, Loader2
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })
const defaultAvatar = 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200&h=200&fit=crop'

const activeModal = ref(null)
const loadError = ref('')
const isSaving = ref(false)
const editError = ref('')

const profile = ref({})
const activities = ref([])
const editForm = reactive({ fullName: '', mobile: '', gender: '' })
const selectedPhoto = ref(null)

const profInfo = computed(() => ({
  'Email': profile.value.email,
  'Mobile': profile.value.mobile,
  'Designation': profile.value.designation,
  'Department': profile.value.department,
  'Gender': profile.value.gender,
  'Date of Birth': profile.value.dob,
  'Member Since': profile.value.memberSince,
  'Last Login': profile.value.lastLogin,
}))

const detailIcon = (label) => {
  const map = {
    'Email': Mail,
    'Mobile': Phone,
    'Designation': BadgeCheck,
    'Department': Building,
    'Gender': User,
    'Date of Birth': Calendar,
    'Member Since': ShieldCheck,
    'Last Login': Clock,
  }
  return map[label] || Briefcase
}

const tabularField = (label) =>
  ['Mobile', 'Date of Birth', 'Member Since', 'Last Login'].includes(label)

const fetchProfile = async () => {
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/profile`, authHeaders())
    profile.value = data.profile
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load profile.'
  }
}

const fetchActivity = async () => {
  try {
    const { data } = await axios.get(`${API_BASE}/activity`, { ...authHeaders(), params: { limit: 8 } })
    activities.value = data.activity.map(a => ({
      id: a.id,
      description: a.description,
      complaintId: a.complaintId,
      date: a.createdAt ? new Date(a.createdAt).toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' }) : ''
    }))
  } catch (err) {
    console.error(err)
  }
}

const openEditModal = () => {
  editForm.fullName = profile.value.fullName || ''
  editForm.mobile = profile.value.mobile || ''
  editForm.gender = profile.value.gender || ''
  editError.value = ''
  selectedPhoto.value = null
  activeModal.value = 'edit'
}

const onPhotoSelected = (e) => {
  selectedPhoto.value = e.target.files[0] || null
}

const saveProfile = async () => {
  isSaving.value = true
  editError.value = ''
  try {
    await axios.put(`${API_BASE}/profile`, {
      fullName: editForm.fullName,
      mobile: editForm.mobile,
      gender: editForm.gender,
    }, authHeaders())

    if (selectedPhoto.value) {
      const formData = new FormData()
      formData.append('photo', selectedPhoto.value)
      await axios.post(`${API_BASE}/profile/photo`, formData, {
        headers: { ...authHeaders().headers, 'Content-Type': 'multipart/form-data' }
      })
    }

    await fetchProfile()
    activeModal.value = null
  } catch (err) {
    editError.value = err.response?.data?.message || 'Failed to update profile.'
  } finally {
    isSaving.value = false
  }
}

const handleKeydown = (event) => {
  if (event.key === 'Escape' && activeModal.value) {
    activeModal.value = null
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  fetchProfile()
  fetchActivity()
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.animate-fade-in {
  animation: fadeIn 0.2s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
  }
}

.custom-scrollbar {
  scrollbar-width: thin;
  scrollbar-color: rgba(148, 163, 184, 0.5) transparent;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}

.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: rgba(148, 163, 184, 0.5);
  border-radius: 9999px;
}

.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background-color: rgba(100, 116, 139, 0.7);
}
</style>