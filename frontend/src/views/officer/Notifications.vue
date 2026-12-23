<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Header & Breadcrumbs -->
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
          <span class="text-slate-900 font-semibold" aria-current="page">Notifications</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <Bell class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Notification Center
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Stay informed about complaint assignments and system updates.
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
        @click="fetchNotifications"
        class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Summary Cards -->
    <section aria-label="Notification Summary" class="stats-grid grid grid-cols-2 sm:grid-cols-3 gap-3 sm:gap-4">
      <article class="group relative col-span-2 sm:col-span-1 bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center sm:flex-col sm:items-start justify-between gap-3 min-w-0 overflow-hidden hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200" aria-hidden="true">
          <Bell class="w-5 h-5" />
        </div>
        <div class="min-w-0 flex-1 sm:flex-none text-right sm:text-left">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums">
            {{ summary.all }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Total Notifications</p>
        </div>
      </article>

      <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-amber-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200" aria-hidden="true">
          <Clock class="w-5 h-5" />
        </div>
        <div class="min-w-0">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums">
            {{ summary.unread }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Unread</p>
        </div>
      </article>

      <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-emerald-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-emerald-400 via-emerald-500 to-teal-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div class="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200" aria-hidden="true">
          <CheckCircle class="w-5 h-5" />
        </div>
        <div class="min-w-0">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums">
            {{ summary.read }}
          </p>
          <p class="text-xs font-semibold text-slate-500 mt-1.5 truncate">Read</p>
        </div>
      </article>
    </section>

    <!-- Main Two-Column Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Search & Filters -->
      <aside class="lg:col-span-4 xl:col-span-3 space-y-5 min-w-0 lg:sticky lg:top-6">

        <!-- Search & Filter Card -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] p-4 sm:p-5">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <Search class="w-4 h-4" />
            </span>
            <span>Search &amp; Filter</span>
          </h3>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 gap-3.5 sm:gap-4">
            <div class="relative">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Search title, message, ID..."
                aria-label="Search notifications"
                class="w-full h-10 pl-10 pr-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>

            <div>
              <label for="timeframe-select" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5 sm:sr-only lg:not-sr-only">
                Timeframe
              </label>
              <div class="relative">
                <select
                  id="timeframe-select"
                  v-model="filters.date"
                  class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                >
                  <option value="All">All Time</option>
                  <option value="Today">Today</option>
                  <option value="Week">This Week</option>
                  <option value="Month">This Month</option>
                </select>
                <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
            </div>
          </div>

          <div class="mt-4 pt-4 border-t border-slate-100">
            <button
              type="button"
              @click="resetFilters"
              class="w-full min-h-[40px] py-2 text-sm font-bold text-slate-600 bg-slate-100/90 hover:bg-slate-200/80 hover:text-slate-900 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Reset
            </button>
          </div>
        </section>

        <!-- Quick Links Card -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-5 hidden lg:block">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 mb-3 tracking-tight">Quick Links</h3>
          <div class="space-y-1">
            <router-link
              to="/officer/complaints"
              class="w-full min-h-[40px] text-left px-3 py-2 text-sm font-medium text-slate-600 hover:text-[#1E40AF] hover:bg-blue-50/70 rounded-xl transition-colors flex items-center justify-between gap-2 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span class="flex items-center gap-2.5 min-w-0">
                <Clipboard class="w-4 h-4 text-slate-400 group-hover:text-[#2563EB] shrink-0 transition-colors" aria-hidden="true" />
                <span class="truncate">Complaint Management</span>
              </span>
              <ChevronRight class="w-3.5 h-3.5 text-slate-300 group-hover:text-[#2563EB] shrink-0 transition-colors" aria-hidden="true" />
            </router-link>

            <router-link
              to="/officer/analytics"
              class="w-full min-h-[40px] text-left px-3 py-2 text-sm font-medium text-slate-600 hover:text-[#1E40AF] hover:bg-blue-50/70 rounded-xl transition-colors flex items-center justify-between gap-2 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span class="flex items-center gap-2.5 min-w-0">
                <Activity class="w-4 h-4 text-slate-400 group-hover:text-[#2563EB] shrink-0 transition-colors" aria-hidden="true" />
                <span class="truncate">Open Analytics</span>
              </span>
              <ChevronRight class="w-3.5 h-3.5 text-slate-300 group-hover:text-[#2563EB] shrink-0 transition-colors" aria-hidden="true" />
            </router-link>

            <router-link
              to="/officer/workers"
              class="w-full min-h-[40px] text-left px-3 py-2 text-sm font-medium text-slate-600 hover:text-[#1E40AF] hover:bg-blue-50/70 rounded-xl transition-colors flex items-center justify-between gap-2 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span class="flex items-center gap-2.5 min-w-0">
                <Users class="w-4 h-4 text-slate-400 group-hover:text-[#2563EB] shrink-0 transition-colors" aria-hidden="true" />
                <span class="truncate">Manage Workers</span>
              </span>
              <ChevronRight class="w-3.5 h-3.5 text-slate-300 group-hover:text-[#2563EB] shrink-0 transition-colors" aria-hidden="true" />
            </router-link>
          </div>
        </section>

      </aside>

      <!-- Right Column: Notifications Feed -->
      <section
        aria-label="Notifications Feed"
        class="lg:col-span-8 xl:col-span-9 flex flex-col bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden min-w-0"
      >
        <!-- Tabs -->
        <div role="tablist" aria-label="Filter notifications by category" class="border-b border-slate-200/80 bg-slate-50/70 flex overflow-x-auto no-scrollbar px-2 sm:px-3">
          <button
            v-for="tab in tabs"
            :key="tab.name"
            type="button"
            role="tab"
            :aria-selected="activeTab === tab.name"
            @click="activeTab = tab.name"
            class="px-3.5 sm:px-4 py-3.5 text-xs sm:text-sm font-bold whitespace-nowrap border-b-2 transition-colors flex items-center gap-2 focus-visible:outline-none focus-visible:bg-blue-50/60"
            :class="activeTab === tab.name
              ? 'border-[#2563EB] text-[#2563EB]'
              : 'border-transparent text-slate-500 hover:text-slate-800 hover:border-slate-300'"
          >
            {{ tab.name }}
          </button>
        </div>

        <!-- List Header -->
        <div class="px-4 sm:px-5 py-3 border-b border-slate-100 flex flex-wrap items-center justify-between gap-2 bg-white shrink-0">
          <span class="text-xs sm:text-sm font-semibold text-slate-600 tabular-nums">
            {{ filteredNotifications.length }} notifications
          </span>
          <button
            type="button"
            @click="markAllRead"
            class="text-xs font-bold text-[#2563EB] hover:text-[#1E40AF] hover:underline px-2 py-1 -mr-2 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Mark all as read
          </button>
        </div>

        <!-- Notification List -->
        <div class="flex-1 bg-slate-50/30">
          <!-- Loading State -->
          <div
            v-if="isLoading"
            role="status"
            aria-live="polite"
            class="px-6 py-16 flex flex-col items-center justify-center text-center bg-white"
          >
            <div class="w-12 h-12 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3">
              <Loader2 class="w-6 h-6 animate-spin motion-reduce:animate-none" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500">Loading notifications…</p>
          </div>

          <!-- Items -->
          <div v-else-if="filteredNotifications.length > 0" class="divide-y divide-slate-100">
            <article
              v-for="notif in filteredNotifications"
              :key="notif.id"
              @click="openDrawer(notif)"
              class="p-4 sm:p-5 flex items-start gap-3 sm:gap-4 transition-colors cursor-pointer group relative min-w-0"
              :class="notif.isRead
                ? 'bg-white hover:bg-slate-50/90'
                : 'bg-blue-50/35 hover:bg-blue-50/60'"
            >
              <!-- Unread Accent Bar -->
              <div
                v-if="!notif.isRead"
                class="absolute left-0 top-0 bottom-0 w-1 bg-[#2563EB]"
                aria-hidden="true"
              ></div>

              <div
                :class="[
                  'w-10 h-10 rounded-xl ring-1 ring-inset flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)]',
                  typeColors(notif.type).bg,
                  typeColors(notif.type).text,
                  typeColors(notif.type).ring
                ]"
                aria-hidden="true"
              >
                <component :is="typeIcon(notif.type)" class="w-5 h-5" />
              </div>

              <div class="flex-1 min-w-0">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-1 mb-1 min-w-0">
                  <div class="flex items-center gap-2 flex-wrap min-w-0">
                    <span
                      v-if="!notif.isRead"
                      class="w-2 h-2 rounded-full bg-[#2563EB] shrink-0"
                      aria-hidden="true"
                    ></span>
                    <h4
                      class="text-sm font-bold text-slate-900 group-hover:text-[#2563EB] transition-colors line-clamp-1 break-words"
                    >
                      {{ notif.title }}
                    </h4>
                    <span
                      v-if="notif.complaintId"
                      class="px-2 py-0.5 rounded-md bg-slate-100/90 text-[10px] font-bold text-slate-700 ring-1 ring-inset ring-slate-200/80 font-mono shrink-0"
                    >
                      {{ notif.complaintId }}
                    </span>
                  </div>
                  <span class="text-[11px] sm:text-xs font-medium text-slate-400 shrink-0 tabular-nums">
                    {{ timeAgo(notif.createdAt) }}
                  </span>
                </div>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed line-clamp-2 break-words">
                  {{ notif.message }}
                </p>
              </div>

              <div class="hidden sm:flex lg:opacity-0 lg:group-hover:opacity-100 focus-within:opacity-100 transition-opacity gap-1.5 shrink-0 pt-0.5">
                <button
                  type="button"
                  @click.stop="toggleRead(notif)"
                  class="w-8 h-8 inline-flex items-center justify-center rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  :class="notif.isRead
                    ? 'text-emerald-500/70 cursor-default'
                    : 'text-slate-400 hover:text-[#2563EB] hover:bg-blue-50'"
                  title="Mark Read"
                  aria-label="Mark Read"
                >
                  <CheckCircle class="w-4 h-4" aria-hidden="true" />
                </button>
              </div>
            </article>
          </div>

          <!-- Empty State -->
          <div v-else class="px-6 py-14 text-center bg-white">
            <div class="w-14 h-14 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3.5">
              <Bell class="w-6 h-6 text-slate-300" aria-hidden="true" />
            </div>
            <p class="font-extrabold text-slate-900 text-base">No notifications found</p>
            <p class="text-sm text-slate-500 mt-1">Try adjusting your filters or search query.</p>
          </div>
        </div>
      </section>

    </div>

    <!-- Notification Details Drawer -->
    <Teleport to="body">
      <div
        v-if="drawerOpen && activeNotif"
        class="fixed inset-0 z-50 bg-slate-950/45 backdrop-blur-[2px] flex justify-end animate-fade-in"
        @click="closeDrawer"
      >
        <div
          role="dialog"
          aria-modal="true"
          :aria-label="`${activeNotif.type} Notification`"
          class="w-full max-w-md bg-white h-full shadow-2xl flex flex-col animate-slide-in"
          @click.stop
        >
          <!-- Drawer Header -->
          <div class="p-5 sm:p-6 border-b border-slate-100 flex justify-between items-start gap-3 bg-slate-50/80 shrink-0">
            <div class="flex items-center gap-3 min-w-0">
              <div
                :class="[
                  'w-10 h-10 rounded-xl ring-1 ring-inset flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)]',
                  typeColors(activeNotif.type).bg,
                  typeColors(activeNotif.type).text,
                  typeColors(activeNotif.type).ring
                ]"
                aria-hidden="true"
              >
                <component :is="typeIcon(activeNotif.type)" class="w-5 h-5" />
              </div>
              <div class="min-w-0">
                <h2 class="text-base sm:text-lg font-extrabold text-slate-900 leading-tight capitalize truncate">
                  {{ activeNotif.type }} Notification
                </h2>
                <p class="text-xs text-slate-500 mt-0.5 tabular-nums truncate">
                  {{ formatDateTime(activeNotif.createdAt) }}
                </p>
              </div>
            </div>
            <button
              type="button"
              @click="closeDrawer"
              aria-label="Close drawer"
              class="w-9 h-9 rounded-xl inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <!-- Drawer Body -->
          <div class="flex-1 overflow-y-auto custom-scrollbar p-5 sm:p-6 space-y-6">
            <div>
              <h3 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight leading-snug mb-3 break-words">
                {{ activeNotif.title }}
              </h3>
              <p class="text-sm text-slate-700 leading-relaxed bg-slate-50/90 p-4 rounded-xl border border-slate-200/70 whitespace-pre-line break-words">
                {{ activeNotif.message }}
              </p>
            </div>

            <div v-if="activeNotif.complaintId" class="space-y-2.5">
              <h4 class="font-bold text-slate-500 text-[11px] uppercase tracking-[0.06em]">Related Complaint</h4>
              <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70">
                <p class="text-[11px] text-slate-500 font-bold uppercase tracking-wider mb-1">ID</p>
                <p class="font-mono text-sm font-bold text-[#2563EB] break-all">{{ activeNotif.complaintId }}</p>
              </div>
            </div>
          </div>

          <!-- Drawer Footer -->
          <div
            class="p-4 sm:p-5 border-t border-slate-100 bg-white grid gap-2.5 shrink-0"
            :class="activeNotif.complaintId ? 'grid-cols-1 min-[340px]:grid-cols-2' : 'grid-cols-1'"
          >
            <button
              v-if="!activeNotif.isRead"
              type="button"
              @click="toggleRead(activeNotif); closeDrawer()"
              class="min-h-[42px] py-2.5 px-4 border border-slate-200/90 text-slate-700 font-bold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors flex items-center justify-center gap-2 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <CheckCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
              <span>Mark Read</span>
            </button>
            <button
              v-else
              type="button"
              @click="closeDrawer"
              class="min-h-[42px] py-2.5 px-4 border border-slate-200/90 text-slate-700 font-bold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Close
            </button>

            <router-link
              v-if="activeNotif.complaintId"
              :to="`/officer/complaints/${activeNotif.complaintId.replace('CMP-', '').replace(/^0+/, '')}`"
              class="min-h-[42px] py-2.5 px-4 bg-[#2563EB] text-white font-bold rounded-xl hover:bg-[#1E40AF] active:scale-[0.98] transition-all flex items-center justify-center gap-2 text-sm shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
            >
              <Eye class="w-4 h-4 shrink-0" aria-hidden="true" />
              <span>Open Complaint</span>
            </router-link>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import {
  Bell, CheckCircle, Clock, Clipboard, Users, Search, Eye, Activity, X,
  ChevronRight, ChevronDown, AlertCircle, Loader2, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })

const drawerOpen = ref(false)
const activeNotif = ref(null)
const isLoading = ref(true)
const loadError = ref('')
let closeDrawerTimer = null

const activeTab = ref('All')
const searchQuery = ref('')
const filters = reactive({ date: 'All' })

const notifications = ref([])
const summary = ref({ all: 0, unread: 0, read: 0 })

const tabs = [
  { name: 'All' },
  { name: 'Unread' },
  { name: 'Read' },
  { name: 'Assignment' },
  { name: 'System' },
]

const fetchNotifications = async () => {
  isLoading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/notifications`, authHeaders())
    notifications.value = data.notifications
    summary.value = data.summary
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load notifications.'
  } finally {
    isLoading.value = false
  }
}

const withinTimeframe = (iso, frame) => {
  if (frame === 'All' || !iso) return true
  const created = new Date(iso)
  const now = new Date()
  const diffDays = (now - created) / (1000 * 60 * 60 * 24)
  if (frame === 'Today') return diffDays < 1
  if (frame === 'Week') return diffDays < 7
  if (frame === 'Month') return diffDays < 30
  return true
}

const filteredNotifications = computed(() => {
  let result = notifications.value

  if (activeTab.value === 'Unread') result = result.filter(n => !n.isRead)
  else if (activeTab.value === 'Read') result = result.filter(n => n.isRead)
  else if (activeTab.value === 'Assignment') result = result.filter(n => n.type === 'assigned')
  else if (activeTab.value === 'System') result = result.filter(n => n.type === 'system')

  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase()
    result = result.filter(n =>
      n.title.toLowerCase().includes(q) ||
      n.message.toLowerCase().includes(q) ||
      (n.complaintId && n.complaintId.toLowerCase().includes(q))
    )
  }

  result = result.filter(n => withinTimeframe(n.createdAt, filters.date))

  return result
})

const resetFilters = () => {
  searchQuery.value = ''
  filters.date = 'All'
}

const toggleRead = async (notif) => {
  if (notif.isRead) return
  try {
    await axios.patch(`${API_BASE}/notifications/${notif.id}/read`, {}, authHeaders())
    notif.isRead = true
    summary.value.unread = Math.max(0, summary.value.unread - 1)
    summary.value.read += 1
  } catch (err) {
    console.error(err)
  }
}

const markAllRead = async () => {
  try {
    await axios.patch(`${API_BASE}/notifications/read-all`, {}, authHeaders())
    notifications.value.forEach(n => { n.isRead = true })
    summary.value.read = summary.value.all
    summary.value.unread = 0
  } catch (err) {
    console.error(err)
  }
}

const openDrawer = (notif) => {
  clearTimeout(closeDrawerTimer)
  activeNotif.value = notif
  drawerOpen.value = true
  toggleRead(notif)
}

const closeDrawer = () => {
  drawerOpen.value = false
  clearTimeout(closeDrawerTimer)
  closeDrawerTimer = setTimeout(() => { activeNotif.value = null }, 300)
}

const handleKeydown = (event) => {
  if (event.key === 'Escape' && drawerOpen.value) {
    closeDrawer()
  }
}

const timeAgo = (iso) => {
  if (!iso) return ''
  const diffMs = Date.now() - new Date(iso).getTime()
  const mins = Math.floor(diffMs / 60000)
  if (mins < 1) return 'Just now'
  if (mins < 60) return `${mins}m ago`
  const hrs = Math.floor(mins / 60)
  if (hrs < 24) return `${hrs}h ago`
  return new Date(iso).toLocaleDateString('en-US', { month: 'short', day: '2-digit' })
}

const formatDateTime = (iso) => {
  if (!iso) return ''
  return new Date(iso).toLocaleString('en-US', { month: 'short', day: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}

const typeIcon = (type) => {
  const map = { 'assigned': Clipboard, 'system': Activity }
  return map[type] || Bell
}

const typeColors = (type) => {
  const map = {
    'assigned': { bg: 'bg-purple-50', text: 'text-purple-600', ring: 'ring-purple-600/15' },
    'system':   { bg: 'bg-slate-100', text: 'text-slate-600', ring: 'ring-slate-500/15' },
  }
  return map[type] || { bg: 'bg-blue-50', text: 'text-[#2563EB]', ring: 'ring-blue-600/15' }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  fetchNotifications()
})

onUnmounted(() => {
  clearTimeout(closeDrawerTimer)
  window.removeEventListener('keydown', handleKeydown)
})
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

.no-scrollbar::-webkit-scrollbar {
  display: none;
}

.no-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}

.animate-fade-in {
  animation: fadeIn 0.2s ease-out forwards;
}

.animate-slide-in {
  animation: slideIn 0.3s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideIn {
  from { transform: translateX(100%); }
  to { transform: translateX(0); }
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in,
  .animate-slide-in {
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