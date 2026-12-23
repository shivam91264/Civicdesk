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
            <span class="text-slate-900 font-semibold">Activity Logs</span>
          </nav>
          <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
            Activity Logs
          </h1>
          <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
            Monitor platform activities, user actions, and administrative events across CivicDesk.
          </p>
        </div>
        <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 self-start md:self-auto max-w-full sm:shrink-0">
          <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
            <Clock class="w-3.5 h-3.5" aria-hidden="true" />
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
          @click="fetchLogs"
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
        <p class="text-sm font-medium">Loading activity logs…</p>
      </div>

      <template v-else>
        <!-- Top Statistics Grid -->
        <section class="mb-6 grid grid-cols-2 md:grid-cols-4 2xl:grid-cols-8 gap-3 sm:gap-3.5">
          <div
            v-for="(stat, index) in topStats"
            :key="index"
            class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col justify-between min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200"
          >
            <div class="flex items-start justify-between mb-3">
              <div :class="`w-9 h-9 rounded-xl flex items-center justify-center shrink-0 transition-transform duration-200 group-hover:scale-105 ${stat.colorClass}`">
                <component :is="stat.icon" class="w-4 h-4" :class="stat.textClass" aria-hidden="true" />
              </div>
            </div>
            <div class="min-w-0">
              <h3 class="text-2xl font-bold text-slate-900 tracking-tight leading-none mb-1.5 tabular-nums">
                {{ stat.value }}
              </h3>
              <span class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wide leading-snug break-words">
                {{ stat.label }}
              </span>
            </div>
          </div>
        </section>

        <!-- Quick Actions & Log Statistics -->
        <section class="grid grid-cols-1 xl:grid-cols-12 gap-5 lg:gap-6 mb-6">
          <div class="xl:col-span-8 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-4 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-amber-50 text-[#F59E0B] ring-1 ring-inset ring-amber-500/15 flex items-center justify-center shrink-0">
                <Monitor class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Quick Actions
            </h2>
            <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2.5 sm:gap-3">
              <button
                @click="openExportModal"
                class="flex flex-col items-center justify-center min-h-[88px] px-2.5 py-3.5 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] transition-all duration-150 active:scale-[0.98] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span class="w-9 h-9 rounded-lg bg-white border border-slate-200/70 group-hover:border-blue-200 group-hover:bg-blue-100/70 flex items-center justify-center mb-2 transition-colors">
                  <Download class="w-4 h-4 text-slate-500 group-hover:text-[#2563EB] transition-colors" aria-hidden="true" />
                </span>
                <span class="text-xs font-semibold text-center leading-tight">Export<br>Logs</span>
              </button>
              <button
                @click="exportCSV"
                class="flex flex-col items-center justify-center min-h-[88px] px-2.5 py-3.5 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:border-emerald-500/40 hover:bg-emerald-50/60 text-slate-700 hover:text-emerald-700 transition-all duration-150 active:scale-[0.98] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
              >
                <span class="w-9 h-9 rounded-lg bg-white border border-slate-200/70 group-hover:border-emerald-200 group-hover:bg-emerald-100/70 flex items-center justify-center mb-2 transition-colors">
                  <FileText class="w-4 h-4 text-slate-500 group-hover:text-emerald-600 transition-colors" aria-hidden="true" />
                </span>
                <span class="text-xs font-semibold text-center leading-tight">Download<br>CSV</span>
              </button>
              <button
                @click="openExportModal"
                class="flex flex-col items-center justify-center min-h-[88px] px-2.5 py-3.5 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:border-red-500/40 hover:bg-red-50/60 text-slate-700 hover:text-red-700 transition-all duration-150 active:scale-[0.98] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
              >
                <span class="w-9 h-9 rounded-lg bg-white border border-slate-200/70 group-hover:border-red-200 group-hover:bg-red-100/70 flex items-center justify-center mb-2 transition-colors">
                  <FileText class="w-4 h-4 text-slate-500 group-hover:text-[#EF4444] transition-colors" aria-hidden="true" />
                </span>
                <span class="text-xs font-semibold text-center leading-tight">Download<br>PDF</span>
              </button>
              <button
                @click="scrollTo('filter')"
                class="flex flex-col items-center justify-center min-h-[88px] px-2.5 py-3.5 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:border-amber-500/40 hover:bg-amber-50/60 text-slate-700 hover:text-amber-700 transition-all duration-150 active:scale-[0.98] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
              >
                <span class="w-9 h-9 rounded-lg bg-white border border-slate-200/70 group-hover:border-amber-200 group-hover:bg-amber-100/70 flex items-center justify-center mb-2 transition-colors">
                  <Filter class="w-4 h-4 text-slate-500 group-hover:text-[#F59E0B] transition-colors" aria-hidden="true" />
                </span>
                <span class="text-xs font-semibold text-center leading-tight">Filter<br>Events</span>
              </button>
              <button
                @click="scrollTo('security')"
                class="flex flex-col items-center justify-center min-h-[88px] px-2.5 py-3.5 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:border-red-500/40 hover:bg-red-50/60 text-slate-700 hover:text-red-700 transition-all duration-150 active:scale-[0.98] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
              >
                <span class="w-9 h-9 rounded-lg bg-white border border-slate-200/70 group-hover:border-red-200 group-hover:bg-red-100/70 flex items-center justify-center mb-2 transition-colors">
                  <ShieldAlert class="w-4 h-4 text-slate-500 group-hover:text-[#EF4444] transition-colors" aria-hidden="true" />
                </span>
                <span class="text-xs font-semibold text-center leading-tight">Security<br>Events</span>
              </button>
              <button
                @click="fetchLogs"
                class="flex flex-col items-center justify-center min-h-[88px] px-2.5 py-3.5 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] transition-all duration-150 active:scale-[0.98] group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span class="w-9 h-9 rounded-lg bg-white border border-slate-200/70 group-hover:border-blue-200 group-hover:bg-blue-100/70 flex items-center justify-center mb-2 transition-colors">
                  <RefreshCw class="w-4 h-4 text-slate-500 group-hover:text-[#2563EB] transition-transform duration-300 group-hover:rotate-45" aria-hidden="true" />
                </span>
                <span class="text-xs font-semibold text-center leading-tight">Refresh<br>Logs</span>
              </button>
            </div>
          </div>

          <div class="xl:col-span-4 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col justify-between min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-4 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <BarChart3 class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Log Statistics
            </h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 xl:grid-cols-2 gap-3 flex-1">
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/60 flex flex-col justify-center min-w-0">
                <p class="text-[10px] text-slate-500 font-semibold uppercase tracking-wide mb-1">Most Active Module</p>
                <p class="text-sm font-bold text-[#2563EB] break-words">{{ logStats.most_active_module }}</p>
              </div>
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/60 flex flex-col justify-center min-w-0">
                <p class="text-[10px] text-slate-500 font-semibold uppercase tracking-wide mb-1">Peak Login</p>
                <p class="text-sm font-bold text-slate-900 tabular-nums break-words">{{ logStats.peak_login_hour }}</p>
              </div>
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/60 flex flex-col justify-center min-w-0">
                <p class="text-[10px] text-slate-500 font-semibold uppercase tracking-wide mb-1">Busiest Day</p>
                <p class="text-sm font-bold text-slate-900 break-words">{{ logStats.busiest_day }}</p>
              </div>
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/60 flex flex-col justify-center min-w-0">
                <p class="text-[10px] text-slate-500 font-semibold uppercase tracking-wide mb-1">Avg Daily Events</p>
                <p class="text-sm font-bold text-emerald-600 tabular-nums">{{ logStats.avg_daily_events }}</p>
              </div>
            </div>
          </div>
        </section>

        <!-- Advanced Search & Filter Panel -->
        <section id="filter" class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 flex flex-col gap-3.5 scroll-mt-4">
          <div class="flex flex-col gap-3 w-full">
            <div class="w-full relative">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="filters.search"
                type="text"
                placeholder="Search User, Email, Log ID, IP..."
                class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
              />
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
              <select
                v-model="filters.role"
                aria-label="Filter by role"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Roles</option>
                <option value="Admin">Admin</option>
                <option value="Officer">Officer</option>
                <option value="Worker">Worker</option>
                <option value="Citizen">Citizen</option>
              </select>
              <select
                v-model="filters.module"
                aria-label="Filter by module"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Modules</option>
                <option value="Authentication">Authentication</option>
                <option value="Profile">Profile</option>
                <option value="Complaint">Complaint</option>
                <option value="Officer">Officer</option>
                <option value="Department">Department</option>
              </select>
              <select
                v-model="filters.status"
                aria-label="Filter by status"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Status</option>
                <option value="Success">Success</option>
                <option value="Warning">Warning</option>
                <option value="Critical">Critical</option>
              </select>
              <select
                v-model="filters.date"
                aria-label="Filter by date range"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All Time">All Time</option>
                <option value="Today">Today</option>
                <option value="Yesterday">Yesterday</option>
                <option value="Last 7 Days">Last 7 Days</option>
                <option value="Last 30 Days">Last 30 Days</option>
              </select>
            </div>
          </div>
          <div class="flex justify-end border-t border-slate-100 pt-3.5">
            <button
              @click="resetFilters"
              class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-4 py-2 min-h-[38px] bg-white text-slate-600 hover:text-slate-900 text-sm font-semibold border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/30"
            >
              <RotateCcw class="w-3.5 h-3.5" aria-hidden="true" />
              Reset Filters
            </button>
          </div>
        </section>

        <!-- Activity Logs Table (Desktop) -->
        <section id="table" class="hidden lg:block bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden mb-6 min-w-0 scroll-mt-4">
          <div class="overflow-x-auto custom-scrollbar">
            <table class="w-full text-left border-collapse min-w-[980px]">
              <thead>
                <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                  <th class="px-5 py-3.5 whitespace-nowrap">Log ID / Time</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">User & Role</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Module</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Action & Description</th>
                  <th class="px-4 py-3.5 whitespace-nowrap text-center">Status</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">IP Address</th>
                  <th class="px-5 py-3.5 whitespace-nowrap text-right">Actions</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-sm">
                <tr
                  v-for="log in pagedLogs"
                  :key="log.id"
                  class="hover:bg-slate-50/80 transition-colors group cursor-pointer"
                  @click="openDrawer(log)"
                >
                  <td class="px-5 py-3.5 whitespace-nowrap">
                    <span class="inline-block font-semibold text-[#2563EB] bg-blue-50/80 border border-blue-100 px-2 py-0.5 rounded-md text-xs font-mono">
                      {{ log.id }}
                    </span>
                    <p class="text-xs text-slate-500 mt-1 tabular-nums">{{ log.date }} {{ log.time }}</p>
                  </td>
                  <td class="px-4 py-3.5">
                    <p class="font-semibold text-slate-900 leading-snug">{{ log.user }}</p>
                    <span :class="['mt-1 inline-flex items-center px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide rounded-md', getRoleBadge(log.role)]">
                      {{ log.role }}
                    </span>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap">
                    <span class="text-slate-700 font-medium text-[13px]">{{ log.module }}</span>
                  </td>
                  <td class="px-4 py-3.5 max-w-[280px]">
                    <p class="font-semibold text-slate-900 leading-snug">{{ log.action }}</p>
                    <p class="text-xs text-slate-500 truncate mt-0.5" :title="log.desc">{{ log.desc }}</p>
                  </td>
                  <td class="px-4 py-3.5 text-center whitespace-nowrap">
                    <span :class="['px-2.5 py-1 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center justify-center gap-1.5', getStatusBadge(log.status)]">
                      <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                      {{ log.status }}
                    </span>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap">
                    <p class="font-mono text-xs text-slate-600 tabular-nums">{{ log.ip }}</p>
                  </td>
                  <td class="px-5 py-3.5 text-right whitespace-nowrap" @click.stop>
                    <div class="inline-flex items-center justify-end gap-1 opacity-75 group-hover:opacity-100 focus-within:opacity-100 transition-opacity">
                      <button
                        @click="openDrawer(log)"
                        class="p-2 text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                        title="View Details"
                        aria-label="View Details"
                      >
                        <Eye class="w-4 h-4" />
                      </button>
                      <button
                        @click="copyText(log.id)"
                        class="p-2 text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                        title="Copy Log ID"
                        aria-label="Copy Log ID"
                      >
                        <Copy class="w-4 h-4" />
                      </button>
                      <button
                        @click="downloadBlob(JSON.stringify(log, null, 2), `${log.id}.json`, 'application/json')"
                        class="p-2 text-slate-400 hover:text-emerald-600 hover:bg-emerald-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
                        title="Export Entry"
                        aria-label="Export Entry"
                      >
                        <Download class="w-4 h-4" />
                      </button>
                    </div>
                  </td>
                </tr>
                <tr v-if="filteredLogs.length === 0">
                  <td colspan="7" class="px-6 py-14 text-center">
                    <div class="w-11 h-11 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-3">
                      <Search class="w-5 h-5" aria-hidden="true" />
                    </div>
                    <p class="text-sm font-medium text-slate-500">No activity logs found matching the current filters.</p>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <!-- Pagination -->
          <div class="px-5 py-3.5 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-3 text-sm text-slate-500 bg-slate-50/60">
            <span class="tabular-nums text-[13px]">
              Showing <strong class="font-semibold text-slate-700">{{ filteredLogs.length === 0 ? 0 : (currentPage - 1) * PAGE_SIZE + 1 }}–{{ Math.min(currentPage * PAGE_SIZE, filteredLogs.length) }}</strong>
              of <strong class="font-semibold text-slate-700">{{ filteredLogs.length }}</strong> logs
            </span>
            <div class="flex items-center gap-2">
              <button
                @click="goToPage(-1)"
                :disabled="currentPage === 1"
                class="inline-flex items-center gap-1 px-3 py-1.5 min-h-[34px] text-xs font-semibold text-slate-700 border border-slate-200 bg-white rounded-lg hover:bg-slate-50 hover:border-slate-300 disabled:opacity-40 disabled:cursor-not-allowed transition-colors shadow-[0_1px_2px_rgba(15,23,42,0.03)]"
              >
                <ChevronLeft class="w-3.5 h-3.5" aria-hidden="true" />
                Previous 50
              </button>
              <span class="text-xs font-medium text-slate-500 px-2 tabular-nums">Page {{ currentPage }} of {{ totalPages }}</span>
              <button
                @click="goToPage(1)"
                :disabled="currentPage === totalPages"
                class="inline-flex items-center gap-1 px-3 py-1.5 min-h-[34px] text-xs font-semibold text-slate-700 border border-slate-200 bg-white rounded-lg hover:bg-slate-50 hover:border-slate-300 disabled:opacity-40 disabled:cursor-not-allowed transition-colors shadow-[0_1px_2px_rgba(15,23,42,0.03)]"
              >
                Next 50
                <ChevronRight class="w-3.5 h-3.5" aria-hidden="true" />
              </button>
            </div>
          </div>
        </section>

        <!-- Mobile & Tablet Activity Cards -->
        <section class="lg:hidden grid grid-cols-1 md:grid-cols-2 gap-3.5 mb-6">
          <div
            v-for="log in pagedLogs"
            :key="log.id"
            class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-slate-300 hover:shadow-sm transition-all cursor-pointer active:scale-[0.99] flex flex-col justify-between min-w-0"
            @click="openDrawer(log)"
          >
            <div>
              <div class="flex justify-between items-start gap-2.5 mb-2.5">
                <div class="min-w-0">
                  <h3 class="font-semibold text-slate-900 text-sm leading-snug break-words">{{ log.user }}</h3>
                  <p class="text-[11px] text-slate-500 font-mono mt-0.5 break-all tabular-nums">{{ log.id }} • {{ log.time }}</p>
                </div>
                <span :class="['px-2 py-0.5 rounded-md text-[10px] font-semibold uppercase tracking-wide shrink-0', getRoleBadge(log.role)]">
                  {{ log.role }}
                </span>
              </div>
              <div class="mb-3 min-w-0">
                <p class="font-semibold text-slate-800 text-sm leading-snug break-words">{{ log.action }}</p>
                <p class="text-xs text-slate-500 line-clamp-2 mt-1 leading-relaxed">{{ log.desc }}</p>
              </div>
            </div>
            <div class="flex justify-between items-center gap-2 pt-3 border-t border-slate-100">
              <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5', getStatusBadge(log.status)]">
                <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                {{ log.status }}
              </span>
              <button
                class="inline-flex items-center gap-1 px-2.5 py-1.5 min-h-[32px] rounded-lg bg-blue-50/80 text-[#2563EB] text-xs font-semibold hover:bg-blue-100 transition-colors shrink-0"
              >
                Details
                <ChevronRight class="w-3.5 h-3.5" aria-hidden="true" />
              </button>
            </div>
          </div>

          <div
            v-if="filteredLogs.length === 0"
            class="md:col-span-2 text-center py-12 px-4 bg-white rounded-2xl border border-slate-200/80 text-slate-500"
          >
            <div class="w-10 h-10 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-2.5">
              <Search class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium">No activity logs found matching the current filters.</p>
          </div>

          <div
            v-else
            class="md:col-span-2 bg-white p-3.5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center justify-between gap-2 text-sm text-slate-500"
          >
            <button
              @click="goToPage(-1)"
              :disabled="currentPage === 1"
              class="inline-flex items-center gap-1 px-3.5 py-2 min-h-[40px] border border-slate-200 bg-white text-slate-700 rounded-xl disabled:opacity-40 disabled:cursor-not-allowed font-semibold text-xs hover:bg-slate-50 transition-colors"
            >
              <ChevronLeft class="w-3.5 h-3.5" aria-hidden="true" />
              Prev
            </button>
            <span class="text-xs font-medium text-slate-600 tabular-nums text-center">Page {{ currentPage }} of {{ totalPages }}</span>
            <button
              @click="goToPage(1)"
              :disabled="currentPage === totalPages"
              class="inline-flex items-center gap-1 px-3.5 py-2 min-h-[40px] border border-slate-200 bg-white text-slate-700 rounded-xl disabled:opacity-40 disabled:cursor-not-allowed font-semibold text-xs hover:bg-slate-50 transition-colors"
            >
              Next
              <ChevronRight class="w-3.5 h-3.5" aria-hidden="true" />
            </button>
          </div>
        </section>

        <!-- Charts Row -->
        <section class="grid grid-cols-1 lg:grid-cols-12 gap-5 lg:gap-6 mb-6">
          <div class="lg:col-span-7 xl:col-span-8 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-5 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <BarChart3 class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Most Frequent Activities
            </h2>
            <div class="relative h-[260px] sm:h-[290px] w-full min-w-0">
              <canvas ref="horizontalBarChartRef"></canvas>
            </div>
          </div>
          <div class="lg:col-span-5 xl:col-span-4 bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-5 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <PieChart class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Role Distribution
            </h2>
            <div class="relative h-[260px] sm:h-[290px] w-full min-w-0 flex items-center justify-center">
              <canvas ref="pieChartRef"></canvas>
            </div>
          </div>
        </section>

        <!-- Activity Heatmap -->
        <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 overflow-hidden min-w-0">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-5">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Activity class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Platform Activity by Day & Hour
            </h2>
            <div class="flex items-center gap-2 text-[10px] text-slate-500 font-semibold uppercase tracking-wide self-start sm:self-auto">
              <span>Less</span>
              <div class="flex gap-1" aria-hidden="true">
                <div class="w-3 h-3 rounded-[3px] border border-slate-900/5" style="background-color: rgba(37, 99, 235, 0.05)"></div>
                <div class="w-3 h-3 rounded-[3px] border border-slate-900/5" style="background-color: rgba(37, 99, 235, 0.25)"></div>
                <div class="w-3 h-3 rounded-[3px] border border-slate-900/5" style="background-color: rgba(37, 99, 235, 0.45)"></div>
                <div class="w-3 h-3 rounded-[3px] border border-slate-900/5" style="background-color: rgba(37, 99, 235, 0.68)"></div>
                <div class="w-3 h-3 rounded-[3px] border border-slate-900/5" style="background-color: rgba(37, 99, 235, 0.9)"></div>
              </div>
              <span>More</span>
            </div>
          </div>

          <div class="w-full overflow-x-auto pb-2 custom-scrollbar">
            <div class="min-w-[660px]">
              <!-- Hours Header -->
              <div class="pl-10 grid grid-cols-6 gap-1 mb-2 text-[10px] text-slate-400 font-medium tabular-nums">
                <div class="text-left" v-for="h in [0, 4, 8, 12, 16, 20]" :key="h">{{ h }}:00</div>
              </div>
              <!-- Grid -->
              <div class="flex flex-col gap-1.5">
                <div
                  v-for="(day, dIndex) in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']"
                  :key="dIndex"
                  class="flex gap-2 items-center"
                >
                  <span class="w-8 text-[11px] text-slate-500 font-medium shrink-0">{{ day }}</span>
                  <div class="flex flex-1 gap-1">
                    <div
                      v-for="(hour, hIndex) in 24"
                      :key="hIndex"
                      class="flex-1 aspect-square rounded-[4px] border border-slate-900/5 hover:ring-2 hover:ring-[#2563EB]/40 hover:z-10 transition-all cursor-pointer relative"
                      :style="`background-color: ${getHeatmapColor(dIndex, hIndex)}`"
                      :title="`${day} ${hIndex}:00 - Activity Level`"
                    ></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- Security, Timelines & Active Users -->
        <section class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5 lg:gap-6 mb-2">
          <!-- Security Events -->
          <div id="security" class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col h-[400px] min-w-0 scroll-mt-4">
            <h2 class="text-xs font-bold text-red-600 uppercase tracking-wider pb-4 mb-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
                <ShieldAlert class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Security Events
            </h2>
            <div class="flex-1 overflow-y-auto custom-scrollbar space-y-2.5 pr-1.5">
              <div
                v-for="sec in securityEvents"
                :key="sec.id"
                class="p-3.5 border border-slate-200/70 rounded-xl bg-slate-50/70 hover:bg-white hover:border-slate-300 transition-colors group"
              >
                <div class="flex justify-between items-start gap-2.5 mb-2">
                  <h4 class="font-semibold text-slate-900 text-sm leading-snug group-hover:text-[#2563EB] transition-colors break-words min-w-0">
                    {{ sec.event }}
                  </h4>
                  <span
                    :class="[
                      'px-2 py-0.5 rounded-md text-[10px] font-semibold uppercase tracking-wide shrink-0 ring-1 ring-inset',
                      sec.severity === 'High'
                        ? 'bg-red-50 text-red-700 ring-red-600/20'
                        : 'bg-amber-50 text-amber-700 ring-amber-600/20'
                    ]"
                  >
                    {{ sec.severity }}
                  </span>
                </div>
                <div class="flex justify-end items-end">
                  <span class="text-2xl font-bold text-slate-900 leading-none tabular-nums">{{ sec.count }}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Recent Critical Events Timeline -->
          <div class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col h-[400px] min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider pb-4 mb-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-amber-50 text-[#F59E0B] ring-1 ring-inset ring-amber-500/15 flex items-center justify-center shrink-0">
                <AlertTriangle class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Critical Events
            </h2>
            <div class="flex-1 overflow-y-auto custom-scrollbar pr-1.5">
              <div class="relative border-l-2 border-slate-200/80 ml-3 space-y-5 py-1">
                <div v-for="act in criticalEvents" :key="act.id" class="relative pl-5 min-w-0">
                  <span :class="`absolute -left-[9px] top-0.5 w-4 h-4 rounded-full bg-white border-2 ring-4 ring-white ${act.color}`"></span>
                  <div class="flex flex-wrap justify-between items-baseline gap-x-2 gap-y-0.5 mb-1">
                    <h4 class="text-xs font-bold text-slate-900 break-words min-w-0">{{ act.action }}</h4>
                    <span class="text-[10px] text-slate-400 font-medium shrink-0 tabular-nums">{{ act.time }}</span>
                  </div>
                  <p class="text-xs text-slate-500 leading-relaxed break-words">{{ act.desc }}</p>
                  <p class="text-[11px] text-[#2563EB] font-semibold mt-1 break-words">{{ act.user }}</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Most Active Users -->
          <div class="md:col-span-2 xl:col-span-1 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col h-[400px] min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider pb-4 mb-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Users class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Most Active Users
            </h2>
            <div class="flex-1 overflow-y-auto custom-scrollbar space-y-2.5 pr-1.5">
              <div
                v-for="user in activeUsers"
                :key="user.name"
                class="flex justify-between items-center gap-3 p-3 bg-slate-50/70 hover:bg-white border border-slate-200/70 hover:border-slate-300 rounded-xl transition-colors"
              >
                <div class="flex items-center gap-3 min-w-0 flex-1">
                  <div class="w-9 h-9 rounded-full bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center text-sm font-bold shrink-0">
                    {{ user.name.charAt(0) }}
                  </div>
                  <div class="min-w-0">
                    <p class="font-semibold text-slate-900 text-sm leading-snug truncate">{{ user.name }}</p>
                    <span :class="['mt-1 inline-flex items-center px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide rounded-md', getRoleBadge(user.role)]">
                      {{ user.role }}
                    </span>
                  </div>
                </div>
                <div class="text-right shrink-0">
                  <p class="font-bold text-slate-900 text-sm tabular-nums whitespace-nowrap">
                    {{ user.count }}
                    <span class="text-[11px] font-medium text-slate-500">Logs</span>
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>
      </template>
    </main>
  </div>

  <!-- Activity Details Drawer -->
  <div
    v-if="isDrawerOpen || selectedLog"
    class="fixed inset-0 z-50 overflow-hidden font-sans"
    aria-labelledby="slide-over-title"
    role="dialog"
    aria-modal="true"
  >
    <Transition name="fade" appear>
      <div
        v-if="isDrawerOpen"
        class="absolute inset-0 bg-slate-900/40 backdrop-blur-[2px]"
        @click="closeDrawer"
      ></div>
    </Transition>
    <Transition name="slide-right" appear>
      <div
        v-if="isDrawerOpen && selectedLog"
        class="fixed inset-y-0 right-0 w-full sm:max-w-md bg-white shadow-2xl flex flex-col border-l border-slate-200/80"
      >
        <div class="p-5 sm:p-6 border-b border-slate-100 bg-slate-50/70 flex justify-between items-start gap-3">
          <div class="min-w-0">
            <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide mb-2.5 inline-flex items-center gap-1.5', getStatusBadge(selectedLog.status)]">
              <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
              {{ selectedLog.status }}
            </span>
            <h2 id="slide-over-title" class="text-lg sm:text-xl font-bold text-slate-900 leading-tight font-mono break-all">
              {{ selectedLog.id }}
            </h2>
            <p class="text-xs text-slate-500 mt-1 tabular-nums">{{ selectedLog.date }} • {{ selectedLog.time }}</p>
          </div>
          <button
            @click="closeDrawer"
            aria-label="Close details drawer"
            class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <X class="w-5 h-5" />
          </button>
        </div>

        <div class="flex-1 overflow-y-auto p-5 sm:p-6 custom-scrollbar space-y-5">
          <!-- Actor Info -->
          <div>
            <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2.5">Actor Information</h3>
            <div class="bg-slate-50/80 p-4 rounded-xl border border-slate-200/70 space-y-3">
              <div class="flex justify-between items-center gap-4">
                <span class="text-xs text-slate-500 shrink-0">User</span>
                <span class="text-sm font-semibold text-slate-900 text-right break-words min-w-0">{{ selectedLog.user }}</span>
              </div>
              <div class="flex justify-between items-center gap-4">
                <span class="text-xs text-slate-500 shrink-0">Role</span>
                <span :class="['px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide rounded-md', getRoleBadge(selectedLog.role)]">
                  {{ selectedLog.role }}
                </span>
              </div>
              <div class="flex justify-between items-center gap-4">
                <span class="text-xs text-slate-500 shrink-0">Department</span>
                <span class="text-sm font-medium text-slate-900 text-right break-words min-w-0">{{ selectedLog.department || 'N/A' }}</span>
              </div>
            </div>
          </div>

          <!-- Event Details -->
          <div>
            <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2.5">Event Details</h3>
            <div class="bg-slate-50/80 p-4 rounded-xl border border-slate-200/70 space-y-3.5">
              <div>
                <span class="text-xs text-slate-500 block mb-0.5">Module</span>
                <span class="text-sm font-semibold text-slate-900">{{ selectedLog.module }}</span>
              </div>
              <div>
                <span class="text-xs text-slate-500 block mb-0.5">Action</span>
                <span class="text-sm font-semibold text-[#2563EB]">{{ selectedLog.action }}</span>
              </div>
              <div>
                <span class="text-xs text-slate-500 block mb-0.5">Description</span>
                <span class="text-sm text-slate-700 leading-relaxed block break-words">{{ selectedLog.desc }}</span>
              </div>
            </div>
          </div>

          <!-- Client Details -->
          <div>
            <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2.5">Client Information</h3>
            <div class="bg-slate-50/80 p-4 rounded-xl border border-slate-200/70 text-xs">
              <div class="flex justify-between items-center gap-4">
                <span class="text-slate-500 shrink-0">IP Address</span>
                <span class="font-mono font-medium text-slate-900 tabular-nums break-all text-right">{{ selectedLog.ip }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="p-4 border-t border-slate-100 bg-white grid grid-cols-2 gap-3">
          <button
            @click="copyText(JSON.stringify(selectedLog, null, 2))"
            class="py-2.5 px-3 min-h-[44px] bg-white border border-slate-200 text-slate-700 text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/30"
          >
            <Copy class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>Copy JSON</span>
          </button>
          <button
            @click="downloadBlob(JSON.stringify(selectedLog, null, 2), `${selectedLog.id}.json`, 'application/json')"
            class="py-2.5 px-3 min-h-[44px] bg-[#2563EB] text-white text-sm font-semibold rounded-xl hover:bg-[#1E40AF] shadow-sm transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
          >
            <Download class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>Export Log</span>
          </button>
        </div>
      </div>
    </Transition>
  </div>

  <!-- Export Modal -->
  <Transition name="modal" appear>
    <div
      v-if="exportModalOpen"
      class="fixed inset-0 z-[60] flex items-center justify-center p-4 font-sans"
      role="dialog"
      aria-modal="true"
      aria-labelledby="export-modal-title"
    >
      <div class="modal-backdrop absolute inset-0 bg-slate-900/50 backdrop-blur-[2px]" @click="closeExportModal"></div>
      <div class="modal-card relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-md p-5 sm:p-6">
        <div class="flex items-start justify-between gap-3 mb-5">
          <div class="min-w-0">
            <h2 id="export-modal-title" class="text-lg sm:text-xl font-bold text-slate-900">Export Activity Logs</h2>
            <p class="text-sm text-slate-500 mt-1">Exports whatever's currently filtered on the page.</p>
          </div>
          <button
            @click="closeExportModal"
            aria-label="Close export modal"
            class="p-1.5 text-slate-400 hover:text-slate-700 hover:bg-slate-100 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <X class="w-4 h-4" />
          </button>
        </div>

        <div class="space-y-4">
          <div>
            <label class="block text-xs font-semibold uppercase tracking-wider text-slate-500 mb-2">Export Format</label>
            <div class="grid grid-cols-2 gap-2.5">
              <button
                @click="exportFormat = 'csv'"
                :class="exportFormat === 'csv'
                  ? 'border-[#2563EB] bg-blue-50/70 text-[#2563EB] ring-2 ring-[#2563EB]/15'
                  : 'border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300'"
                class="p-3 min-h-[46px] border font-semibold text-sm rounded-xl transition-all"
              >
                CSV
              </button>
              <button
                @click="exportFormat = 'json'"
                :class="exportFormat === 'json'
                  ? 'border-[#2563EB] bg-blue-50/70 text-[#2563EB] ring-2 ring-[#2563EB]/15'
                  : 'border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300'"
                class="p-3 min-h-[46px] border font-semibold text-sm rounded-xl transition-all"
              >
                JSON
              </button>
              <button
                disabled
                title="Not available yet"
                class="p-3 min-h-[46px] border border-slate-100 bg-slate-50/60 text-slate-300 font-semibold text-sm rounded-xl cursor-not-allowed"
              >
                PDF
              </button>
              <button
                disabled
                title="Not available yet"
                class="p-3 min-h-[46px] border border-slate-100 bg-slate-50/60 text-slate-300 font-semibold text-sm rounded-xl cursor-not-allowed"
              >
                Excel
              </button>
            </div>
          </div>

          <p class="text-xs text-slate-500 bg-slate-50 border border-slate-100 rounded-xl px-3.5 py-2.5 tabular-nums">
            Will export <span class="font-bold text-slate-900">{{ filteredLogs.length }}</span> log{{ filteredLogs.length === 1 ? '' : 's' }} matching the current filters.
          </p>

          <div class="pt-4 flex flex-col-reverse sm:flex-row sm:justify-end gap-2.5 border-t border-slate-100">
            <button
              @click="closeExportModal"
              class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 rounded-xl transition-colors"
            >
              Cancel
            </button>
            <button
              @click="runExport"
              class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl shadow-sm transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              <Download class="w-4 h-4" aria-hidden="true" />
              Export
            </button>
          </div>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, reactive, watch, nextTick } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  Activity, Clock, Shield, ShieldAlert, FileText, ClipboardList, Users,
  UserCog, Search, Filter, Eye, Download, Copy, RefreshCw, RotateCcw,
  Monitor, AlertTriangle, BarChart3, PieChart, X, ChevronLeft, ChevronRight
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

// View State
const sidebarOpen = ref(false);
const isDrawerOpen = ref(false);
const exportModalOpen = ref(false);
const selectedLog = ref(null);
const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' });
const isLoading = ref(true);
const errorMessage = ref('');
const exportFormat = ref('csv');
let drawerCloseTimer = null;

// --- Live data — populated from GET /api/admin/activity-logs ---
const STAT_META = {
  total_events:    { label: 'Total Events',    icon: Activity,      colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',     textClass: 'text-blue-600' },
  today:           { label: 'Today',           icon: Clock,         colorClass: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15', textClass: 'text-indigo-600' },
  admin_actions:   { label: 'Admin Actions',   icon: UserCog,       colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15', textClass: 'text-purple-600' },
  officer_actions: { label: 'Officer Actions', icon: Shield,        colorClass: 'bg-teal-50 ring-1 ring-inset ring-teal-600/15',     textClass: 'text-teal-600' },
  worker_actions:  { label: 'Worker Actions',  icon: ClipboardList, colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',   textClass: 'text-amber-600' },
  citizen_actions: { label: 'Citizen Actions', icon: Users,         colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  security_events: { label: 'Security Events', icon: ShieldAlert,   colorClass: 'bg-red-50 ring-1 ring-inset ring-red-600/15',       textClass: 'text-red-600' },
  system_events:   { label: 'System Events',   icon: Monitor,       colorClass: 'bg-slate-100 ring-1 ring-inset ring-slate-600/10',  textClass: 'text-slate-600' },
};
const STAT_ORDER = ['total_events', 'today', 'admin_actions', 'officer_actions', 'worker_actions', 'citizen_actions', 'security_events', 'system_events'];

const topStats = ref([]);
const logStats = ref({ most_active_module: 'N/A', peak_login_hour: 'N/A', busiest_day: 'N/A', avg_daily_events: 0 });
const securityEvents = ref([]);
const activeUsers = ref([]);
const criticalEvents = ref([]);
const logs = ref([]);
const heatmap = ref(Array.from({ length: 7 }, () => Array(24).fill(0)));
const mostFrequentActivities = ref([]);
const roleDistribution = ref({ Admin: 0, Officer: 0, Worker: 0, Citizen: 0 });

const fetchLogs = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/activity-logs`, authHeaders());

    topStats.value = STAT_ORDER.map(key => ({ ...STAT_META[key], value: data.top_stats[key] }));
    logStats.value = data.log_stats;
    securityEvents.value = data.security_events;
    activeUsers.value = data.active_users;
    criticalEvents.value = data.critical_events;
    logs.value = data.logs;
    heatmap.value = data.heatmap;
    mostFrequentActivities.value = data.most_frequent_activities;
    roleDistribution.value = data.role_distribution;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else errorMessage.value = err.response?.data?.message || 'Failed to load activity logs.';
  } finally {
    isLoading.value = false;
  }

  // Charts live behind v-else="isLoading" — wait for DOM flush so canvas refs exist.
  if (logs.value.length || Object.keys(roleDistribution.value).length) {
    await nextTick();
    renderCharts();
  }
};

// --- Filters & Search Logic ---
const filters = reactive({ search: '', role: 'All', module: 'All', status: 'All', date: 'All Time' });

const filteredLogs = computed(() => {
  let result = logs.value;
  if (filters.search) {
    const q = filters.search.toLowerCase();
    result = result.filter(l => l.user.toLowerCase().includes(q) || l.id.toLowerCase().includes(q) || l.ip.includes(q) || l.desc.toLowerCase().includes(q));
  }
  if (filters.role !== 'All') result = result.filter(l => l.role === filters.role);
  if (filters.module !== 'All') result = result.filter(l => l.module === filters.module);
  if (filters.status !== 'All') result = result.filter(l => l.status === filters.status);
  if (filters.date !== 'All Time') {
    const now = new Date();
    const startOfToday = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    result = result.filter(l => {
      const t = new Date(l.created_at);
      switch (filters.date) {
        case 'Today': return t >= startOfToday;
        case 'Yesterday': {
          const startOfYesterday = new Date(startOfToday); startOfYesterday.setDate(startOfYesterday.getDate() - 1);
          return t >= startOfYesterday && t < startOfToday;
        }
        case 'Last 7 Days': return t >= new Date(startOfToday.getTime() - 7 * 86400000);
        case 'Last 30 Days': return t >= new Date(startOfToday.getTime() - 30 * 86400000);
        default: return true;
      }
    });
  }
  return result;
});

const resetFilters = () => {
  filters.search = '';
  filters.role = 'All';
  filters.module = 'All';
  filters.status = 'All';
  filters.date = 'All Time';
};

// --- Pagination — 50 per page, resets to page 1 whenever the filtered set changes ---
const PAGE_SIZE = 50;
const currentPage = ref(1);
const totalPages = computed(() => Math.max(1, Math.ceil(filteredLogs.value.length / PAGE_SIZE)));
const pagedLogs = computed(() => {
  const start = (currentPage.value - 1) * PAGE_SIZE;
  return filteredLogs.value.slice(start, start + PAGE_SIZE);
});
watch(filteredLogs, () => { currentPage.value = 1; });
const goToPage = (delta) => {
  currentPage.value = Math.min(Math.max(1, currentPage.value + delta), totalPages.value);
  document.getElementById('table')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
};

// --- UI Helpers ---
const getRoleBadge = (role) => {
  switch (role) {
    case 'Admin': return 'bg-purple-50 text-purple-700 ring-1 ring-inset ring-purple-600/15';
    case 'Officer': return 'bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/15';
    case 'Worker': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    default: return 'bg-teal-50 text-teal-700 ring-1 ring-inset ring-teal-600/15'; // Citizen
  }
};
const getStatusBadge = (status) => {
  switch (status) {
    case 'Success': return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
    case 'Warning': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    case 'Critical': return 'bg-red-600 text-white shadow-sm ring-1 ring-inset ring-red-700/25';
    default: return 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-600/15';
  }
};

// Heatmap — real day x hour counts from the backend, color-scaled by the matrix's own max.
const heatmapMax = computed(() => Math.max(1, ...heatmap.value.flat()));
const getHeatmapColor = (dayIndex, hourIndex) => {
  const val = heatmap.value[dayIndex]?.[hourIndex] || 0;
  if (val === 0) return 'rgba(37, 99, 235, 0.05)';
  const intensity = val / heatmapMax.value;
  return `rgba(37, 99, 235, ${0.15 + intensity * 0.75})`;
};

const scrollTo = (id) => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });

// Modal / Drawer interactions
const openDrawer = (log) => {
  if (drawerCloseTimer) {
    clearTimeout(drawerCloseTimer);
    drawerCloseTimer = null;
  }
  selectedLog.value = log;
  isDrawerOpen.value = true;
};
const closeDrawer = () => {
  isDrawerOpen.value = false;
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  drawerCloseTimer = setTimeout(() => {
    selectedLog.value = null;
    drawerCloseTimer = null;
  }, 260);
};
const openExportModal = () => { exportModalOpen.value = true; };
const closeExportModal = () => { exportModalOpen.value = false; };

const handleKeydown = (e) => {
  if (e.key === 'Escape') {
    if (exportModalOpen.value) closeExportModal();
    else if (isDrawerOpen.value) closeDrawer();
  }
};

// --- Real client-side export (CSV/JSON) of whatever's currently filtered. ---
const copyText = (text) => navigator.clipboard.writeText(text);

const downloadBlob = (content, filename, type) => {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
};

const exportCSV = () => {
  const cols = ['id', 'date', 'time', 'user', 'role', 'department', 'action', 'desc', 'module', 'status', 'ip'];
  const header = cols.join(',');
  const rows = filteredLogs.value.map(l => cols.map(c => `"${String(l[c] ?? '').replace(/"/g, '""')}"`).join(','));
  downloadBlob([header, ...rows].join('\n'), `activity-logs-${Date.now()}.csv`, 'text/csv');
  closeExportModal();
};

const exportJSON = () => {
  downloadBlob(JSON.stringify(filteredLogs.value, null, 2), `activity-logs-${Date.now()}.json`, 'application/json');
  closeExportModal();
};

const runExport = () => {
  if (exportFormat.value === 'csv') exportCSV();
  else if (exportFormat.value === 'json') exportJSON();
};

// --- Charts Logic ---
const horizontalBarChartRef = ref(null);
const pieChartRef = ref(null);
let barChart = null;
let pieChart = null;
const ROLE_COLORS = { Admin: '#9333EA', Officer: '#2563EB', Worker: '#F59E0B', Citizen: '#14B8A6' };

const renderCharts = () => {
  if (!horizontalBarChartRef.value || !pieChartRef.value) return;
  Chart.defaults.font.family = 'Inter, sans-serif';
  Chart.defaults.color = '#64748b';

  barChart?.destroy();
  barChart = new Chart(horizontalBarChartRef.value, {
    type: 'bar',
    data: {
      labels: mostFrequentActivities.value.map(a => a.label),
      datasets: [{
        label: 'Event Count',
        data: mostFrequentActivities.value.map(a => a.count),
        backgroundColor: '#2563EB',
        hoverBackgroundColor: '#1D4ED8',
        borderRadius: 6,
        borderSkipped: false,
        maxBarThickness: 28,
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0F172A',
          titleColor: '#F8FAFC',
          bodyColor: '#E2E8F0',
          padding: 10,
          cornerRadius: 8,
          displayColors: false,
        }
      },
      scales: {
        x: {
          beginAtZero: true,
          grid: { color: '#F1F5F9' },
          border: { display: false },
          ticks: { precision: 0, font: { size: 11 } }
        },
        y: {
          grid: { display: false },
          border: { display: false },
          ticks: { font: { size: 11, weight: '500' }, color: '#334155' }
        }
      }
    }
  });

  const roleLabels = Object.keys(roleDistribution.value);
  pieChart?.destroy();
  pieChart = new Chart(pieChartRef.value, {
    type: 'pie',
    data: {
      labels: roleLabels,
      datasets: [{
        data: roleLabels.map(r => roleDistribution.value[r]),
        backgroundColor: roleLabels.map(r => ROLE_COLORS[r] || '#94A3B8'),
        borderColor: '#FFFFFF',
        borderWidth: 2,
        hoverOffset: 6,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            usePointStyle: true,
            pointStyle: 'circle',
            boxWidth: 8,
            padding: 16,
            color: '#475569',
            font: { size: 12, weight: '500' }
          }
        },
        tooltip: {
          backgroundColor: '#0F172A',
          titleColor: '#F8FAFC',
          bodyColor: '#E2E8F0',
          padding: 10,
          cornerRadius: 8,
        }
      }
    }
  });
};

onMounted(() => {
  fetchLogs();
  window.addEventListener('keydown', handleKeydown);
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  barChart?.destroy();
  pieChart?.destroy();
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

.font-sans { font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }

/* Custom Select Chevron */
.custom-select {
  appearance: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%2364748b' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 0.75rem center;
  background-size: 1rem;
}

/* Custom Scrollbars */
.custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 999px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #94A3B8; }

/* Entry Animation */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in { animation: fadeIn 0.35s ease-out forwards; }

/* Drawer & Modal Transitions */
.fade-enter-active,
.fade-leave-active { transition: opacity 0.22s ease; }
.fade-enter-from,
.fade-leave-to { opacity: 0; }

.slide-right-enter-active,
.slide-right-leave-active { transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1); }
.slide-right-enter-from,
.slide-right-leave-to { transform: translateX(100%); }

.modal-enter-active,
.modal-leave-active { transition: opacity 0.2s ease; }
.modal-enter-active .modal-card,
.modal-leave-active .modal-card { transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.2s ease; }
.modal-enter-from,
.modal-leave-to { opacity: 0; }
.modal-enter-from .modal-card,
.modal-leave-to .modal-card { transform: scale(0.96) translateY(6px); opacity: 0; }

.line-clamp-2 {
  display: -webkit-box;
  line-clamp: 2;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>