<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <!-- Header & Breadcrumbs -->
      <header class="mb-6 flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div class="min-w-0">
          <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
            <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
            <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="text-slate-900 font-semibold">Contact Messages</span>
          </nav>
          <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
            Contact Messages
          </h1>
          <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
            Messages submitted by visitors through the public Contact Us form.
          </p>
        </div>
        <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 self-start md:self-auto max-w-full sm:shrink-0">
          <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
            <Calendar class="w-3.5 h-3.5" aria-hidden="true" />
          </div>
          <span class="text-xs sm:text-sm font-medium text-slate-700 leading-snug tabular-nums">{{ currentDate }}</span>
        </div>
      </header>

      <!-- Error banner -->
      <div
        v-if="errorMessage"
        role="alert"
        class="mb-6 p-4 bg-red-50/90 border border-red-200/90 rounded-2xl text-red-700 text-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3 shadow-[0_1px_2px_rgba(220,38,38,0.05)]"
      >
        <div class="flex items-start sm:items-center gap-2.5 min-w-0">
          <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5 sm:mt-0" aria-hidden="true" />
          <span class="font-medium break-words">{{ errorMessage }}</span>
        </div>
        <button
          @click="fetchMessages"
          class="inline-flex items-center justify-center gap-1.5 px-3.5 py-1.5 bg-white border border-red-200 text-red-700 font-semibold rounded-lg hover:bg-red-100/70 transition-colors shrink-0 self-start sm:self-auto focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
        >
          <RefreshCw class="w-3.5 h-3.5" aria-hidden="true" />
          Retry
        </button>
      </div>

      <!-- Loading state -->
      <div
        v-if="isLoading"
        class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] py-16 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
      >
        <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
        <p class="text-sm font-medium">Loading messages…</p>
      </div>

      <template v-else>
        <!-- Summary Cards -->
        <section class="mb-6 grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
          <div
            v-for="card in summaryCards"
            :key="card.key"
            class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col sm:flex-row sm:items-center gap-3 sm:gap-4 min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200"
          >
            <div :class="['w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 transition-transform duration-200 group-hover:scale-105', card.iconBg]">
              <component :is="card.icon" class="w-5 h-5" :class="card.iconColor" aria-hidden="true" />
            </div>
            <div class="min-w-0">
              <p class="text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
                {{ card.count }}
              </p>
              <p class="text-[11px] sm:text-xs font-semibold text-slate-500 uppercase tracking-wide mt-1.5 leading-snug break-words">
                {{ card.label }}
              </p>
            </div>
          </div>
        </section>

        <!-- Search & Filter Panel -->
        <section class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 flex flex-col md:flex-row gap-3.5 md:items-center justify-between">
          <div class="w-full md:flex-1 md:max-w-lg relative min-w-0">
            <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            <input
              v-model="filters.search"
              type="text"
              placeholder="Search name, email, subject, message..."
              class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
            />
          </div>
          <div
            role="group"
            aria-label="Filter messages by read status"
            class="grid grid-cols-3 sm:inline-flex gap-1 p-1 bg-slate-100/80 border border-slate-200/70 rounded-xl w-full md:w-auto shrink-0"
          >
            <button
              v-for="opt in statusOptions"
              :key="opt"
              type="button"
              :aria-pressed="filters.status === opt"
              @click="filters.status = opt; fetchMessages()"
              :class="[
                'px-3 sm:px-4 py-2 min-h-[36px] text-xs sm:text-sm font-semibold rounded-lg transition-all duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
                filters.status === opt
                  ? 'bg-[#2563EB] text-white shadow-sm'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-white/70'
              ]"
            >
              {{ opt }}
            </button>
          </div>
        </section>

        <!-- Messages List -->
        <div v-if="filteredMessages.length > 0" class="space-y-3 mb-2">
          <article
            v-for="msg in filteredMessages"
            :key="msg.id"
            role="button"
            tabindex="0"
            @click="openMessage(msg)"
            @keydown.enter.prevent="openMessage(msg)"
            @keydown.space.prevent="openMessage(msg)"
            class="p-4 sm:p-5 rounded-2xl border shadow-[0_1px_2px_rgba(15,23,42,0.04)] flex items-start gap-3 sm:gap-4 transition-all duration-150 cursor-pointer hover:shadow-md active:scale-[0.995] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            :class="msg.is_read
              ? 'bg-white border-slate-200/80 hover:border-slate-300'
              : 'bg-blue-50/25 border-blue-200/90 border-l-[3px] border-l-[#2563EB] hover:bg-blue-50/45 hover:border-blue-300'"
          >
            <div
              class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 transition-colors"
              :class="msg.is_read
                ? 'bg-slate-100 text-slate-400 ring-1 ring-inset ring-slate-500/10 group-hover:bg-slate-200/70 group-hover:text-slate-500'
                : 'bg-blue-100/80 text-[#2563EB] ring-1 ring-inset ring-blue-600/15'"
            >
              <MailOpen v-if="msg.is_read" class="w-[18px] h-[18px] sm:w-5 sm:h-5" aria-hidden="true" />
              <Mail v-else class="w-[18px] h-[18px] sm:w-5 sm:h-5" aria-hidden="true" />
            </div>

            <div class="flex-1 min-w-0">
              <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-1 sm:gap-4">
                <div class="min-w-0">
                  <div class="flex items-center gap-2 min-w-0">
                    <h4
                      class="text-sm sm:text-[15px] leading-snug truncate"
                      :class="msg.is_read ? 'font-semibold text-slate-800' : 'font-bold text-slate-900'"
                    >
                      {{ msg.name }}
                    </h4>
                    <span
                      v-if="!msg.is_read"
                      class="w-2 h-2 rounded-full bg-[#2563EB] ring-4 ring-blue-500/15 shrink-0"
                      aria-label="Unread"
                    ></span>
                  </div>
                  <p class="text-xs text-slate-500 truncate mt-0.5">{{ msg.email }}</p>
                </div>
                <span
                  class="text-[11px] sm:text-xs font-medium whitespace-nowrap shrink-0 tabular-nums"
                  :class="msg.is_read ? 'text-slate-400' : 'text-[#2563EB] font-semibold'"
                >
                  {{ timeAgo(msg.created_at) }}
                </span>
              </div>

              <p
                class="text-sm mt-2 leading-snug truncate"
                :class="msg.is_read ? 'font-medium text-slate-700' : 'font-semibold text-slate-900'"
              >
                {{ msg.subject }}
              </p>
              <p class="text-xs sm:text-sm text-slate-500 mt-1 leading-relaxed line-clamp-2 break-words">
                {{ msg.message }}
              </p>
            </div>
          </article>
        </div>

        <!-- Empty State -->
        <div
          v-else
          class="text-center py-16 sm:py-20 px-6 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)]"
        >
          <div class="w-14 h-14 bg-slate-100 ring-1 ring-inset ring-slate-500/10 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <Mail class="w-7 h-7 text-slate-400" aria-hidden="true" />
          </div>
          <h3 class="text-lg font-bold text-slate-900">No Messages</h3>
          <p class="text-sm text-slate-500 mt-1.5 max-w-xs mx-auto leading-relaxed">
            Nothing here matches the current filters.
          </p>
        </div>
      </template>
    </main>

    <!-- Detail Drawer -->
    <Transition name="drawer" :duration="260">
      <div
        v-if="isDrawerOpen"
        class="fixed inset-0 z-50 flex justify-end overflow-hidden font-sans"
        role="dialog"
        aria-modal="true"
        aria-labelledby="message-drawer-title"
      >
        <div
          class="drawer-backdrop fixed inset-0 bg-slate-900/45 backdrop-blur-[2px]"
          @click="closeDrawer"
        ></div>

        <div class="drawer-panel relative w-full sm:max-w-lg bg-white h-full shadow-2xl border-l border-slate-200/80 flex flex-col">
          <template v-if="selectedMsg">
            <!-- Drawer Header -->
            <div class="p-5 sm:p-6 border-b border-slate-100 bg-slate-50/70 flex items-start justify-between gap-3 shrink-0">
              <div class="min-w-0">
                <h3
                  id="message-drawer-title"
                  class="text-lg sm:text-xl font-bold text-slate-900 leading-snug break-words"
                >
                  {{ selectedMsg.subject }}
                </h3>
                <p class="text-xs sm:text-sm text-slate-500 mt-1.5 tabular-nums">
                  {{ timeAgo(selectedMsg.created_at) }}
                </p>
              </div>
              <button
                @click="closeDrawer"
                aria-label="Close message details"
                class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <X class="w-5 h-5" />
              </button>
            </div>

            <!-- Drawer Body -->
            <div class="flex-1 overflow-y-auto custom-scrollbar p-5 sm:p-6 space-y-5">
              <div class="bg-slate-50/80 rounded-xl p-4 border border-slate-200/70 flex items-center gap-3.5 min-w-0">
                <div class="w-10 h-10 rounded-full bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center text-sm font-bold shrink-0">
                  {{ (selectedMsg.name || '?').charAt(0).toUpperCase() }}
                </div>
                <div class="min-w-0">
                  <p class="font-semibold text-slate-900 text-sm sm:text-[15px] leading-snug break-words">
                    {{ selectedMsg.name }}
                  </p>
                  <a
                    :href="`mailto:${selectedMsg.email}`"
                    class="text-xs sm:text-sm text-[#2563EB] font-medium hover:underline break-all inline-block mt-0.5"
                  >
                    {{ selectedMsg.email }}
                  </a>
                </div>
              </div>

              <div class="bg-white rounded-xl p-4 sm:p-5 border border-slate-200/70 shadow-[0_1px_2px_rgba(15,23,42,0.02)]">
                <p class="text-sm sm:text-[15px] text-slate-700 leading-relaxed whitespace-pre-wrap break-words">
                  {{ selectedMsg.message }}
                </p>
              </div>
            </div>

            <!-- Drawer Footer Actions -->
            <div class="p-4 border-t border-slate-100 bg-white flex flex-col sm:flex-row gap-2.5 shrink-0">
              <a
                :href="`mailto:${selectedMsg.email}?subject=Re: ${encodeURIComponent(selectedMsg.subject || '')}`"
                class="w-full sm:flex-1 flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] text-white font-semibold py-2.5 px-4 min-h-[42px] rounded-xl shadow-sm transition-colors text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <Reply class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Reply by Email</span>
              </a>
              <div class="flex gap-2.5 sm:shrink-0">
                <button
                  @click="toggleRead(selectedMsg)"
                  class="flex-1 sm:flex-initial flex items-center justify-center gap-2 bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300 font-semibold py-2.5 px-4 min-h-[42px] rounded-xl transition-colors text-sm whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                >
                  <component :is="selectedMsg.is_read ? MailX : MailCheck" class="w-4 h-4 shrink-0" aria-hidden="true" />
                  <span>{{ selectedMsg.is_read ? 'Mark Unread' : 'Mark Read' }}</span>
                </button>
                <button
                  @click="removeMessage(selectedMsg)"
                  title="Delete message"
                  aria-label="Delete message"
                  class="flex items-center justify-center bg-white border border-red-200/90 text-red-600 hover:bg-red-50 hover:border-red-300 font-semibold py-2.5 px-3.5 min-h-[42px] min-w-[44px] rounded-xl transition-colors text-sm shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                >
                  <Trash2 class="w-4 h-4" aria-hidden="true" />
                </button>
              </div>
            </div>
          </template>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import {
  Mail, MailOpen, MailCheck, MailX, Calendar, Search, X, Reply, Trash2,
  Inbox, CircleDot, ChevronRight, AlertTriangle, RefreshCw
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });

const isLoading = ref(true);
const errorMessage = ref('');
const messages = ref([]);
const summary = ref({ total: 0, unread: 0, read: 0, today: 0 });
const filters = ref({ search: '', status: 'All' });
const statusOptions = ['All', 'Unread', 'Read'];

const isDrawerOpen = ref(false);
const selectedMsg = ref(null);
let drawerCloseTimer = null;

const summaryCards = computed(() => [
  { key: 'total',  label: 'Total Messages', count: summary.value.total,  icon: Inbox,     iconBg: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       iconColor: 'text-[#2563EB]' },
  { key: 'unread', label: 'Unread',         count: summary.value.unread, icon: CircleDot, iconBg: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         iconColor: 'text-red-600' },
  { key: 'read',   label: 'Read',           count: summary.value.read,   icon: MailCheck, iconBg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', iconColor: 'text-emerald-600' },
  { key: 'today',  label: 'Received Today', count: summary.value.today,  icon: Calendar,  iconBg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     iconColor: 'text-amber-600' },
]);

const filteredMessages = computed(() => {
  if (!filters.value.search.trim()) return messages.value;
  const q = filters.value.search.trim().toLowerCase();
  return messages.value.filter(m =>
    m.name.toLowerCase().includes(q) ||
    m.email.toLowerCase().includes(q) ||
    m.subject.toLowerCase().includes(q) ||
    m.message.toLowerCase().includes(q)
  );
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
  return new Date(iso).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
};

const fetchMessages = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/contact-messages`, {
      params: { status: filters.value.status },
      ...authHeaders()
    });
    messages.value = data.messages;
    summary.value = data.summary;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else errorMessage.value = err.response?.data?.message || 'Failed to load contact messages.';
  } finally {
    isLoading.value = false;
  }
};

const openMessage = async (msg) => {
  if (drawerCloseTimer) {
    clearTimeout(drawerCloseTimer);
    drawerCloseTimer = null;
  }
  selectedMsg.value = msg;
  isDrawerOpen.value = true;
  if (!msg.is_read) {
    await toggleRead(msg, true);
  }
};

const closeDrawer = () => {
  isDrawerOpen.value = false;
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  drawerCloseTimer = setTimeout(() => {
    selectedMsg.value = null;
    drawerCloseTimer = null;
  }, 260);
};

const handleKeydown = (e) => {
  if (e.key === 'Escape' && isDrawerOpen.value) closeDrawer();
};

const toggleRead = async (msg, forceRead = null) => {
  const nextState = forceRead !== null ? forceRead : !msg.is_read;
  try {
    const { data } = await axios.patch(
      `${API_BASE}/contact-messages/${msg.id}/read`,
      { read: nextState },
      authHeaders()
    );
    const updated = data.message_data;
    const idx = messages.value.findIndex(m => m.id === msg.id);
    if (idx !== -1) messages.value[idx] = updated;
    if (selectedMsg.value?.id === msg.id) selectedMsg.value = updated;
    summary.value.unread += updated.is_read ? -1 : 1;
    summary.value.read += updated.is_read ? 1 : -1;
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to update message.';
  }
};

const removeMessage = async (msg) => {
  if (!confirm('Delete this message permanently?')) return;
  try {
    await axios.delete(`${API_BASE}/contact-messages/${msg.id}`, authHeaders());
    closeDrawer();
    await fetchMessages();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to delete message.';
  }
};

onMounted(() => {
  fetchMessages();
  window.addEventListener('keydown', handleKeydown);
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

.font-sans { font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }

.custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 999px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #94A3B8; }

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in { animation: fadeIn 0.35s ease-out forwards; }

/* Drawer Enter / Leave Transition */
.drawer-enter-active .drawer-backdrop,
.drawer-leave-active .drawer-backdrop { transition: opacity 0.22s ease; }
.drawer-enter-from .drawer-backdrop,
.drawer-leave-to .drawer-backdrop { opacity: 0; }

.drawer-enter-active .drawer-panel,
.drawer-leave-active .drawer-panel { transition: transform 0.26s cubic-bezier(0.16, 1, 0.3, 1); }
.drawer-enter-from .drawer-panel,
.drawer-leave-to .drawer-panel { transform: translateX(100%); }

.line-clamp-2 {
  display: -webkit-box;
  line-clamp: 2;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>