<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Dashboard Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <div class="max-w-[1400px] mx-auto">
        <!-- Header & Breadcrumbs -->
        <header class="mb-6 sm:mb-8 flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div class="min-w-0">
            <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
              <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
              <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
              <span class="text-slate-900 font-semibold">Notifications</span>
            </nav>
            <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
              Notifications
            </h1>
            <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
              System-wide feed of approvals, suspensions, department changes, and escalations.
            </p>
          </div>
          <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 self-start md:self-auto max-w-full sm:shrink-0">
            <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
              <Calendar class="w-3.5 h-3.5" aria-hidden="true" />
            </div>
            <span class="text-xs sm:text-sm font-medium text-slate-700 leading-snug tabular-nums">{{ currentDate }}</span>
          </div>
        </header>

        <!-- Error Banner -->
        <div
          v-if="errorMessage"
          role="alert"
          class="mb-6 p-4 bg-red-50/90 border border-red-200/90 rounded-2xl shadow-[0_1px_2px_rgba(220,38,38,0.05)] text-red-700 text-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3"
        >
          <div class="flex items-start sm:items-center gap-2.5 min-w-0">
            <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5 sm:mt-0" aria-hidden="true" />
            <span class="font-medium break-words">{{ errorMessage }}</span>
          </div>
          <button
            type="button"
            @click="fetchNotifications"
            class="self-start sm:self-auto inline-flex items-center gap-1.5 px-3.5 py-2 min-h-[36px] bg-white border border-red-200/90 text-red-700 hover:bg-red-100/70 rounded-xl text-xs sm:text-sm font-semibold transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
          >
            <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Retry</span>
          </button>
        </div>

        <!-- Loading State -->
        <div
          v-if="isLoading"
          class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
        >
          <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
          <p class="text-sm font-medium">Loading notifications…</p>
        </div>

        <template v-else>
          <!-- Summary Cards -->
          <section
            aria-label="Notification summary"
            class="mb-5 sm:mb-6 grid grid-cols-2 sm:grid-cols-6 xl:grid-cols-5 gap-3 sm:gap-3.5 xl:gap-4"
          >
            <div
              v-for="card in summaryCards"
              :key="card.key"
              :class="[
                'bg-white p-3.5 sm:p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex hover:border-slate-300/90 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 min-w-0 group',
                card.spanClass,
                card.layoutClass
              ]"
            >
              <div
                :class="[
                  'w-9 h-9 sm:w-10 sm:h-10 rounded-xl flex items-center justify-center shrink-0 transition-transform duration-200 group-hover:scale-105',
                  card.iconBg
                ]"
              >
                <component :is="card.icon" class="w-[18px] h-[18px] sm:w-5 sm:h-5" :class="card.iconColor" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <p class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
                  {{ card.count }}
                </p>
                <p class="text-xs font-medium text-slate-500 mt-1 leading-snug break-words">
                  {{ card.label }}
                </p>
              </div>
            </div>
          </section>

          <!-- Filter Bar -->
          <div
            role="group"
            aria-label="Filter notifications by category"
            class="bg-white p-1.5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 grid grid-cols-2 sm:inline-flex sm:flex-wrap gap-1.5 mb-5 sm:mb-6 w-full sm:w-auto"
          >
            <button
              v-for="filter in filters"
              :key="filter.key"
              type="button"
              :aria-pressed="activeFilter === filter.key"
              @click="activeFilter = filter.key"
              :class="[
                'px-2.5 sm:px-4 py-2 min-h-[38px] text-xs sm:text-sm font-semibold rounded-xl transition-all duration-150 text-center whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
                filter.key === 'all' ? 'col-span-2 sm:col-span-1' : '',
                activeFilter === filter.key
                  ? 'bg-[#2563EB] text-white shadow-sm'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100/80'
              ]"
            >
              {{ filter.label }}
            </button>
          </div>

          <!-- Feed -->
          <section v-if="filteredNotifications.length > 0" aria-label="Notification feed" class="space-y-3">
            <article
              v-for="note in filteredNotifications"
              :key="note.id"
              class="relative overflow-hidden bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:border-slate-300/90 hover:shadow-md transition-all duration-200 min-w-0"
            >
              <!-- Subtle Category Accent Bar -->
              <span
                :class="['absolute left-0 top-0 bottom-0 w-1', getCategoryMeta(note.category).accentClass]"
                aria-hidden="true"
              ></span>

              <div class="flex items-start gap-3 sm:gap-4 pl-1.5 sm:pl-2 min-w-0">
                <div
                  :class="[
                    'w-9 h-9 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0',
                    getCategoryMeta(note.category).iconBg
                  ]"
                >
                  <component
                    :is="getCategoryMeta(note.category).icon"
                    class="w-[18px] h-[18px] sm:w-5 sm:h-5"
                    :class="getCategoryMeta(note.category).iconColor"
                    aria-hidden="true"
                  />
                </div>

                <div class="flex-1 min-w-0">
                  <div class="flex flex-col sm:flex-row sm:justify-between sm:items-start gap-1 sm:gap-4">
                    <h4 class="text-sm sm:text-[15px] font-semibold text-slate-900 leading-snug break-words min-w-0">
                      {{ note.title }}
                    </h4>
                    <span class="inline-flex items-center gap-1 text-[11px] sm:text-xs text-slate-400 font-medium whitespace-nowrap shrink-0 tabular-nums">
                      <Clock class="w-3 h-3 shrink-0" aria-hidden="true" />
                      <span>{{ timeAgo(note.created_at) }}</span>
                    </span>
                  </div>

                  <p class="text-xs sm:text-sm text-slate-600 leading-relaxed mt-1.5 break-words">
                    {{ note.message }}
                  </p>

                  <div class="flex flex-wrap items-center gap-x-2.5 gap-y-2 mt-3.5 pt-3 border-t border-slate-100">
                    <span
                      :class="[
                        'inline-flex items-center gap-1.5 text-[10px] sm:text-[11px] font-semibold uppercase tracking-wide px-2.5 py-0.5 rounded-full',
                        getCategoryMeta(note.category).badgeClass
                      ]"
                    >
                      <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                      {{ getCategoryMeta(note.category).label }}
                    </span>

                    <span
                      v-if="note.admin"
                      class="inline-flex items-center gap-1 text-[11px] sm:text-xs text-slate-500 font-medium break-words"
                    >
                      <User class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
                      <span>by {{ note.admin }}</span>
                    </span>

                    <span
                      v-if="note.complaint_id"
                      class="inline-flex items-center font-mono text-[10px] sm:text-[11px] font-semibold text-slate-600 bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2 py-0.5 rounded-md break-all"
                    >
                      {{ note.complaint_id }}
                    </span>
                  </div>
                </div>
              </div>
            </article>
          </section>

          <!-- Empty State -->
          <div
            v-else
            class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 sm:py-20 px-6 text-center"
          >
            <div class="w-14 h-14 bg-slate-100 ring-1 ring-inset ring-slate-500/10 rounded-2xl flex items-center justify-center mx-auto mb-4 text-slate-400">
              <Bell class="w-7 h-7" aria-hidden="true" />
            </div>
            <h3 class="text-base sm:text-lg font-bold text-slate-900">No Notifications</h3>
            <p class="text-sm text-slate-500 mt-1.5 max-w-sm mx-auto leading-relaxed">
              Nothing in this category yet.
            </p>
          </div>
        </template>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import {
  Bell, Calendar, UserCheck, UserX, Building2, AlertTriangle,
  ChevronRight, Clock, User, RotateCcw,
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
const isLoading = ref(true);
const errorMessage = ref('');
const activeFilter = ref('all');
const notifications = ref([]);
const summary = ref({ total: 0, approvals: 0, suspensions: 0, departments: 0, escalations: 0 });

// This feed is read-only and derived (see the backend comment on
// GET /api/admin/notifications) — there's no persisted read/unread state,
// so unlike the citizen Notifications page, there's no "Mark All Read"
// here and no per-item read styling. It's a live system feed, not an inbox.
const CATEGORY_META = {
  approvals:   { label: 'Approval',   icon: UserCheck,     iconBg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', iconColor: 'text-emerald-600', badgeClass: 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20', accentClass: 'bg-emerald-500' },
  suspensions: { label: 'Suspension', icon: UserX,         iconBg: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         iconColor: 'text-red-600',     badgeClass: 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20',             accentClass: 'bg-red-500' },
  departments: { label: 'Department', icon: Building2,     iconBg: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',   iconColor: 'text-[#1E40AF]',   badgeClass: 'bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/20',     accentClass: 'bg-[#1E40AF]' },
  escalations: { label: 'Escalation', icon: AlertTriangle, iconBg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     iconColor: 'text-amber-600',   badgeClass: 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20',       accentClass: 'bg-amber-500' },
};

const getCategoryMeta = (category) => CATEGORY_META[category] || {
  label: category || '',
  icon: Bell,
  iconBg: 'bg-slate-100 ring-1 ring-inset ring-slate-500/15',
  iconColor: 'text-slate-600',
  badgeClass: 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15',
  accentClass: 'bg-slate-400',
};

const summaryCards = computed(() => [
  {
    key: 'total',
    label: 'Total',
    count: summary.value.total,
    icon: Bell,
    iconBg: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',
    iconColor: 'text-[#2563EB]',
    spanClass: 'col-span-2 sm:col-span-2 xl:col-span-1',
    layoutClass: 'flex-row items-center gap-3.5 sm:gap-3',
  },
  {
    key: 'approvals',
    label: 'Approvals',
    count: summary.value.approvals,
    icon: UserCheck,
    iconBg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15',
    iconColor: 'text-emerald-600',
    spanClass: 'col-span-1 sm:col-span-2 xl:col-span-1',
    layoutClass: 'flex-col items-start gap-2.5 sm:flex-row sm:items-center sm:gap-3',
  },
  {
    key: 'suspensions',
    label: 'Suspensions',
    count: summary.value.suspensions,
    icon: UserX,
    iconBg: 'bg-red-50 ring-1 ring-inset ring-red-600/15',
    iconColor: 'text-red-600',
    spanClass: 'col-span-1 sm:col-span-2 xl:col-span-1',
    layoutClass: 'flex-col items-start gap-2.5 sm:flex-row sm:items-center sm:gap-3',
  },
  {
    key: 'departments',
    label: 'Departments',
    count: summary.value.departments,
    icon: Building2,
    iconBg: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',
    iconColor: 'text-[#1E40AF]',
    spanClass: 'col-span-1 sm:col-span-3 xl:col-span-1',
    layoutClass: 'flex-col items-start gap-2.5 sm:flex-row sm:items-center sm:gap-3',
  },
  {
    key: 'escalations',
    label: 'Escalations',
    count: summary.value.escalations,
    icon: AlertTriangle,
    iconBg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',
    iconColor: 'text-amber-600',
    spanClass: 'col-span-1 sm:col-span-3 xl:col-span-1',
    layoutClass: 'flex-col items-start gap-2.5 sm:flex-row sm:items-center sm:gap-3',
  },
]);

const filters = [
  { key: 'all', label: 'All' },
  { key: 'approvals', label: 'Approvals' },
  { key: 'suspensions', label: 'Suspensions' },
  { key: 'departments', label: 'Departments' },
  { key: 'escalations', label: 'Escalations' },
];

const filteredNotifications = computed(() => {
  if (activeFilter.value === 'all') return notifications.value;
  return notifications.value.filter(n => n.category === activeFilter.value);
});

const timeAgo = (iso) => {
  const diffMs = Date.now() - new Date(iso).getTime();
  const mins = Math.floor(diffMs / 60000);
  if (mins < 1) return 'Just now';
  if (mins < 60) return `${mins} min ago`;
  const hrs = Math.floor(mins / 60);
  if (hrs < 24) return `${hrs} hr${hrs !== 1 ? 's' : ''} ago`;
  const days = Math.floor(hrs / 24);
  if (days < 7) return days === 1 ? 'Yesterday' : `${days} days ago`;
  return new Date(iso).toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
};

const fetchNotifications = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/notifications`, authHeaders());
    notifications.value = data.notifications;
    summary.value = data.summary;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else errorMessage.value = err.response?.data?.message || 'Failed to load notifications.';
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchNotifications);
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Custom Scrollbars */
.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #CBD5E1;
  border-radius: 999px;
}
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: #94A3B8;
}

/* Page Entry Animation */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}
</style>