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
              <span class="text-slate-900 font-semibold">Officer Management</span>
            </nav>
            <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
              Officer Management
            </h1>
            <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
              Manage officer accounts, department assignments, approvals, and overall officer performance.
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
            @click="fetchOfficers"
            class="self-start sm:self-auto inline-flex items-center gap-1.5 px-3.5 py-2 min-h-[36px] bg-white border border-red-200/90 text-red-700 hover:bg-red-100/70 rounded-xl text-xs sm:text-sm font-semibold transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
          >
            <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Retry</span>
          </button>
        </div>

        <!-- Loading State -->
        <div
          v-if="isLoading"
          class="mb-8 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
        >
          <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
          <p class="text-sm font-medium">Loading officers…</p>
        </div>

        <template v-else>
          <!-- Top Statistics Grid -->
          <section class="mb-6 sm:mb-8 grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-6 gap-3 sm:gap-4" aria-label="Officer Statistics">
            <div
              v-for="(stat, index) in topStats"
              :key="index"
              class="bg-white p-3.5 sm:p-4 lg:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col group hover:border-slate-300/90 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 min-w-0"
            >
              <div :class="['w-9 h-9 sm:w-10 sm:h-10 rounded-xl flex items-center justify-center shrink-0 mb-3 group-hover:scale-105 transition-transform duration-200', stat.colorClass]">
                <component :is="stat.icon" class="w-[18px] h-[18px] sm:w-5 sm:h-5" :class="stat.textClass" aria-hidden="true" />
              </div>
              <h3 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
                {{ stat.value }}
              </h3>
              <span class="text-[11px] font-semibold text-slate-500 uppercase tracking-wide mt-1.5 leading-snug break-words">
                {{ stat.label }}
              </span>
            </div>
          </section>

          <!-- Quick Actions & Insights Split -->
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-6 sm:mb-8">
            <!-- Quick Actions -->
            <section class="xl:col-span-2 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                  <Zap class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Quick Actions</h2>
              </div>

              <div class="grid grid-cols-2 sm:grid-cols-3 min-[1360px]:grid-cols-6 gap-3 flex-1">
                <button
                  type="button"
                  @click="openModal('create')"
                  class="flex flex-col items-center justify-center gap-2.5 p-3.5 min-h-[98px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
                >
                  <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                    <UserPlus class="w-5 h-5" aria-hidden="true" />
                  </span>
                  <span class="text-xs font-semibold text-center leading-tight">Create<br>Officer</span>
                </button>

                <button
                  type="button"
                  @click="scrollTo('pending')"
                  class="flex flex-col items-center justify-center gap-2.5 p-3.5 min-h-[98px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-emerald-500/40 hover:bg-emerald-50/60 text-slate-700 hover:text-emerald-700 active:scale-[0.98] transition-all duration-200 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40 min-w-0"
                >
                  <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-emerald-600 group-hover:border-emerald-600 group-hover:text-white transition-colors shrink-0">
                    <UserCheck class="w-5 h-5" aria-hidden="true" />
                  </span>
                  <span class="text-xs font-semibold text-center leading-tight">Pending<br>Approvals</span>
                </button>

                <button
                  type="button"
                  class="flex flex-col items-center justify-center gap-2.5 p-3.5 min-h-[98px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-amber-500/40 hover:bg-amber-50/60 text-slate-700 hover:text-amber-700 active:scale-[0.98] transition-all duration-200 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40 min-w-0"
                >
                  <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-amber-500 group-hover:border-amber-500 group-hover:text-white transition-colors shrink-0">
                    <RefreshCw class="w-5 h-5" aria-hidden="true" />
                  </span>
                  <span class="text-xs font-semibold text-center leading-tight">Transfer<br>Officer</span>
                </button>

                <button
                  type="button"
                  class="flex flex-col items-center justify-center gap-2.5 p-3.5 min-h-[98px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-red-500/40 hover:bg-red-50/60 text-slate-700 hover:text-red-700 active:scale-[0.98] transition-all duration-200 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40 min-w-0"
                >
                  <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-red-600 group-hover:border-red-600 group-hover:text-white transition-colors shrink-0">
                    <Key class="w-5 h-5" aria-hidden="true" />
                  </span>
                  <span class="text-xs font-semibold text-center leading-tight">Reset<br>Account</span>
                </button>

                <button
                  type="button"
                  class="flex flex-col items-center justify-center gap-2.5 p-3.5 min-h-[98px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
                >
                  <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                    <BarChart3 class="w-5 h-5" aria-hidden="true" />
                  </span>
                  <span class="text-xs font-semibold text-center leading-tight">View<br>Analytics</span>
                </button>

                <button
                  type="button"
                  class="flex flex-col items-center justify-center gap-2.5 p-3.5 min-h-[98px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
                >
                  <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                    <ClipboardList class="w-5 h-5" aria-hidden="true" />
                  </span>
                  <span class="text-xs font-semibold text-center leading-tight">Generate<br>Report</span>
                </button>
              </div>
            </section>

            <!-- Quick Insights -->
            <section class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Lightbulb class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Quick Insights</h2>
              </div>
              <div class="flex-1 space-y-3">
                <div
                  v-for="(insight, index) in quickInsights"
                  :key="index"
                  class="p-3.5 bg-slate-50/70 hover:bg-slate-50 border border-slate-200/70 hover:border-slate-300/80 rounded-xl flex justify-between items-center gap-3 transition-colors min-w-0"
                >
                  <div class="min-w-0">
                    <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider leading-snug break-words">
                      {{ insight.label }}
                    </p>
                    <p class="font-semibold text-slate-900 text-sm mt-0.5 leading-snug break-words">
                      {{ insight.value }}
                    </p>
                  </div>
                  <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <component :is="insight.icon" class="w-4 h-4" aria-hidden="true" />
                  </div>
                </div>
              </div>
            </section>
          </div>

          <!-- Search & Filter Section -->
          <section class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 flex flex-col min-[1360px]:flex-row gap-3 min-[1360px]:items-center">
            <div class="w-full min-[1360px]:flex-1 min-[1360px]:min-w-[210px] relative min-w-0">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="filters.search"
                type="text"
                placeholder="Search by name, ID, or email..."
                class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
              />
            </div>

            <div class="w-full min-[1360px]:w-auto min-[1360px]:shrink-0 grid grid-cols-1 min-[480px]:grid-cols-2 lg:grid-cols-[repeat(4,minmax(0,1fr))_auto] min-[1360px]:flex min-[1360px]:flex-nowrap gap-2.5 sm:gap-3">
              <select
                v-model="filters.status"
                aria-label="Filter by status"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] min-[1360px]:w-[132px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] focus:outline-none transition-all w-full cursor-pointer"
              >
                <option value="All">All Statuses</option>
                <option value="Active">Active</option>
                <option value="Pending">Pending</option>
                <option value="Suspended">Suspended</option>
              </select>

              <select
                v-model="filters.department"
                aria-label="Filter by department"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] min-[1360px]:w-[156px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] focus:outline-none transition-all w-full cursor-pointer"
              >
                <option value="All">All Departments</option>
                <option v-for="dept in departmentList" :key="dept" :value="dept">{{ dept }}</option>
              </select>

              <select
                v-model="filters.performance"
                aria-label="Filter by performance"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] min-[1360px]:w-[160px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] focus:outline-none transition-all w-full cursor-pointer"
              >
                <option value="All">All Performance</option>
                <option value="Excellent">Excellent</option>
                <option value="Good">Good</option>
                <option value="Average">Average</option>
                <option value="Needs Improvement">Needs Improvement</option>
              </select>

              <select
                v-model="filters.sort"
                aria-label="Sort officers"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] min-[1360px]:w-[136px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] focus:outline-none transition-all w-full cursor-pointer"
              >
                <option value="Name">Sort: Name</option>
                <option value="Complaints">Sort: Complaints</option>
                <option value="Score">Sort: Score</option>
              </select>

              <button
                type="button"
                @click="resetFilters"
                class="min-[480px]:col-span-2 lg:col-span-1 px-4 py-2.5 min-h-[42px] text-sm font-semibold text-slate-600 bg-slate-50/80 border border-slate-200 hover:bg-slate-100 hover:text-slate-900 hover:border-slate-300 rounded-xl transition-colors shrink-0 inline-flex items-center justify-center gap-1.5 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                <span>Reset</span>
              </button>
            </div>
          </section>

          <!-- Officer Table (Tablet & Desktop) -->
          <section class="hidden md:block bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden mb-6 sm:mb-8 min-w-0">
            <div class="overflow-x-auto custom-scrollbar">
              <table class="w-full text-left border-collapse min-w-[880px]">
                <thead>
                  <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                    <th class="px-5 py-3.5 whitespace-nowrap sticky left-0 bg-slate-50 z-10 border-r border-slate-200/60">Officer Details</th>
                    <th class="px-4 py-3.5 whitespace-nowrap">Employee ID</th>
                    <th class="px-4 py-3.5 whitespace-nowrap">Department</th>
                    <th class="px-4 py-3.5 text-center whitespace-nowrap">Complaints (P/R)</th>
                    <th class="px-4 py-3.5 text-center whitespace-nowrap">Score</th>
                    <th class="px-4 py-3.5 whitespace-nowrap">Status</th>
                    <th class="px-5 py-3.5 text-right whitespace-nowrap">Actions</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-sm">
                  <tr
                    v-for="officer in filteredOfficers"
                    :key="officer.id"
                    class="hover:bg-slate-50/80 transition-colors group"
                  >
                    <td class="px-5 py-3.5 sticky left-0 bg-white group-hover:bg-slate-50 z-10 transition-colors border-r border-slate-100">
                      <div class="flex items-center gap-3 min-w-0">
                        <img
                          :src="officer.avatar"
                          :alt="officer.name"
                          class="w-10 h-10 rounded-full object-cover ring-2 ring-white shadow-sm bg-slate-200 shrink-0"
                        />
                        <div class="min-w-0">
                          <p class="font-semibold text-slate-900 leading-snug whitespace-nowrap">{{ officer.name }}</p>
                          <p class="text-xs text-slate-500 mt-0.5 whitespace-nowrap">{{ officer.email }}</p>
                        </div>
                      </div>
                    </td>

                    <td class="px-4 py-3.5 whitespace-nowrap">
                      <span class="inline-block font-mono text-[11px] font-semibold text-slate-600 bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2 py-0.5 rounded-md">
                        {{ officer.empId }}
                      </span>
                    </td>

                    <td class="px-4 py-3.5 whitespace-nowrap">
                      <p class="font-semibold text-slate-900 leading-snug">{{ officer.department }}</p>
                      <p class="text-xs text-slate-500 mt-0.5">{{ officer.designation }}</p>
                    </td>

                    <td class="px-4 py-3.5 text-center whitespace-nowrap tabular-nums">
                      <span class="font-semibold text-red-600">{{ officer.pending }}</span>
                      <span class="text-slate-300 mx-1">/</span>
                      <span class="font-semibold text-emerald-600">{{ officer.resolved }}</span>
                    </td>

                    <td class="px-4 py-3.5 text-center whitespace-nowrap">
                      <div class="flex flex-col items-center">
                        <span :class="['text-xs font-bold tabular-nums', getScoreColor(officer.score)]">{{ officer.score }}%</span>
                        <div class="w-16 h-1.5 bg-slate-100 rounded-full mt-1.5 overflow-hidden">
                          <div
                            :class="['h-full rounded-full transition-all duration-500', getScoreBg(officer.score)]"
                            :style="{ width: `${Math.min(100, Math.max(0, Number(officer.score) || 0))}%` }"
                          ></div>
                        </div>
                      </div>
                    </td>

                    <td class="px-4 py-3.5 whitespace-nowrap">
                      <span :class="['px-2.5 py-1 rounded-full text-[11px] font-semibold inline-flex items-center gap-1.5 w-max', getStatusBadge(officer.status)]">
                        <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                        {{ officer.status }}
                      </span>
                    </td>

                    <td class="px-5 py-3.5 text-right whitespace-nowrap">
                      <div class="flex items-center justify-end gap-1">
                        <button
                          type="button"
                          @click="openDrawer(officer)"
                          class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                          title="View Profile"
                          aria-label="View Profile"
                        >
                          <Eye class="w-4 h-4" />
                        </button>
                        <button
                          type="button"
                          @click="openModal('edit', officer)"
                          class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                          title="Edit"
                          aria-label="Edit"
                        >
                          <Pencil class="w-4 h-4" />
                        </button>
                        <button
                          type="button"
                          @click="openModal('transfer', officer)"
                          class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-amber-600 hover:bg-amber-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
                          title="Transfer"
                          aria-label="Transfer"
                        >
                          <RefreshCw class="w-4 h-4" />
                        </button>
                        <button
                          type="button"
                          @click="openModal('suspend', officer)"
                          class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                          title="Suspend"
                          aria-label="Suspend"
                        >
                          <UserMinus class="w-4 h-4" />
                        </button>
                      </div>
                    </td>
                  </tr>

                  <tr v-if="filteredOfficers.length === 0">
                    <td colspan="7" class="px-6 py-14 text-center text-slate-500">
                      <div class="w-12 h-12 rounded-2xl bg-slate-100 ring-1 ring-inset ring-slate-500/10 flex items-center justify-center mx-auto mb-3.5 text-slate-400">
                        <Users class="w-6 h-6" aria-hidden="true" />
                      </div>
                      <p class="text-sm sm:text-base font-bold text-slate-900">No officers found</p>
                      <p class="text-xs sm:text-sm text-slate-500 mt-1">Try adjusting your filters or search query.</p>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Pagination Placeholder -->
            <div class="px-5 py-3.5 border-t border-slate-100 flex flex-wrap items-center justify-between gap-3 text-xs sm:text-sm text-slate-500 bg-slate-50/60">
              <span class="tabular-nums font-medium">
                Showing 1 to {{ filteredOfficers.length }} of {{ officers.length }} entries
              </span>
              <div class="flex items-center gap-1.5">
                <button
                  type="button"
                  class="px-3 py-1.5 min-h-[34px] border border-slate-200 bg-white text-slate-600 font-medium rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors disabled:opacity-50"
                >
                  Prev
                </button>
                <button
                  type="button"
                  class="px-3 py-1.5 min-h-[34px] min-w-[34px] border border-[#2563EB] bg-[#2563EB] text-white font-semibold rounded-lg shadow-sm tabular-nums"
                >
                  1
                </button>
                <button
                  type="button"
                  class="px-3 py-1.5 min-h-[34px] border border-slate-200 bg-white text-slate-600 font-medium rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors disabled:opacity-50"
                >
                  Next
                </button>
              </div>
            </div>
          </section>

          <!-- Officer Cards (Mobile) -->
          <section class="md:hidden space-y-3.5 mb-6">
            <article
              v-for="officer in filteredOfficers"
              :key="officer.id"
              class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3.5 min-w-0"
            >
              <div class="flex justify-between items-start gap-2.5">
                <div class="flex items-center gap-3 min-w-0">
                  <img
                    :src="officer.avatar"
                    :alt="officer.name"
                    class="w-11 h-11 rounded-full ring-2 ring-white shadow-sm bg-slate-200 object-cover shrink-0"
                  />
                  <div class="min-w-0">
                    <h3 class="font-semibold text-sm text-slate-900 leading-snug break-words">{{ officer.name }}</h3>
                    <p class="text-xs text-slate-500 mt-0.5 break-words">
                      <span class="font-mono font-semibold text-slate-600">{{ officer.empId }}</span> • {{ officer.department }}
                    </p>
                  </div>
                </div>
                <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold inline-flex items-center gap-1 shrink-0', getStatusBadge(officer.status)]">
                  <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                  {{ officer.status }}
                </span>
              </div>

              <div class="grid grid-cols-2 gap-2.5 text-sm">
                <div class="bg-slate-50/80 border border-slate-200/70 p-2.5 rounded-xl min-w-0">
                  <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Complaints</p>
                  <p class="text-xs font-semibold text-slate-900 tabular-nums">
                    <span class="text-red-600">{{ officer.pending }}</span> P
                    <span class="text-slate-300 mx-0.5">/</span>
                    <span class="text-emerald-600">{{ officer.resolved }}</span> R
                  </p>
                </div>
                <div class="bg-slate-50/80 border border-slate-200/70 p-2.5 rounded-xl min-w-0">
                  <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Score</p>
                  <p :class="['text-xs font-bold tabular-nums', getScoreColor(officer.score)]">{{ officer.score }}%</p>
                  <div class="w-full h-1 bg-slate-200/80 rounded-full mt-1.5 overflow-hidden">
                    <div
                      :class="['h-full rounded-full transition-all duration-500', getScoreBg(officer.score)]"
                      :style="{ width: `${Math.min(100, Math.max(0, Number(officer.score) || 0))}%` }"
                    ></div>
                  </div>
                </div>
              </div>

              <div class="grid grid-cols-2 gap-2.5 pt-1">
                <button
                  type="button"
                  @click="openDrawer(officer)"
                  class="w-full py-2 px-3 min-h-[38px] bg-blue-50/80 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 rounded-xl text-xs font-semibold hover:bg-blue-100/80 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                >
                  View Profile
                </button>
                <button
                  type="button"
                  @click="openModal('edit', officer)"
                  class="w-full py-2 px-3 min-h-[38px] bg-white text-slate-700 rounded-xl text-xs font-semibold hover:bg-slate-50 transition-colors border border-slate-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                >
                  Manage
                </button>
              </div>
            </article>

            <div
              v-if="filteredOfficers.length === 0"
              class="bg-white rounded-2xl border border-slate-200/80 px-4 py-12 text-center"
            >
              <div class="w-11 h-11 rounded-2xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-3">
                <Users class="w-5 h-5" aria-hidden="true" />
              </div>
              <p class="text-sm font-bold text-slate-900">No officers found</p>
              <p class="text-xs text-slate-500 mt-1">Try adjusting your filters or search query.</p>
            </div>
          </section>

          <!-- Charts Section -->
          <section class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-6 sm:mb-8">
            <div class="xl:col-span-2 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <BarChart3 class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Complaints Managed (Top 5 Officers)</h2>
              </div>
              <div class="relative h-64 sm:h-72 w-full min-w-0">
                <canvas ref="barChartRef"></canvas>
              </div>
            </div>

            <div class="xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
                  <Building2 class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Department Distribution</h2>
              </div>
              <div class="relative h-64 sm:h-72 w-full min-w-0 flex justify-center">
                <canvas ref="pieChartRef"></canvas>
              </div>
            </div>
          </section>

          <!-- Pending Registrations & Timeline Section -->
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-2">
            <!-- Pending Registrations -->
            <section
              id="pending"
              class="scroll-mt-6 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col max-h-[460px] lg:h-[460px] overflow-hidden min-w-0"
            >
              <div class="px-4 sm:px-6 py-4 border-b border-slate-100 flex justify-between items-center gap-3 bg-slate-50/70 shrink-0">
                <div class="flex items-center gap-2.5 min-w-0">
                  <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                    <UserPlus class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight truncate">Pending Approvals</h2>
                </div>
                <span class="px-2.5 py-0.5 bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20 text-xs font-bold rounded-full tabular-nums shrink-0">
                  {{ pendingRegistrations.length }}
                </span>
              </div>

              <div class="p-4 flex-1 overflow-y-auto custom-scrollbar space-y-3">
                <div
                  v-for="app in pendingRegistrations"
                  :key="app.id"
                  class="p-4 border border-slate-200/70 bg-slate-50/50 hover:bg-white hover:border-slate-300/90 rounded-xl transition-colors min-w-0"
                >
                  <div class="flex items-start gap-3 mb-3.5 min-w-0">
                    <div class="w-10 h-10 rounded-full bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center font-bold text-sm shrink-0">
                      {{ app.name.charAt(0) }}
                    </div>
                    <div class="flex-1 min-w-0">
                      <h4 class="font-semibold text-slate-900 text-sm leading-snug break-words">{{ app.name }}</h4>
                      <p class="text-xs text-slate-500 mt-0.5 break-words">{{ app.requestedDept || 'Unassigned' }}</p>
                    </div>
                    <span class="text-[11px] font-medium text-slate-400 whitespace-nowrap shrink-0 tabular-nums">{{ app.date }}</span>
                  </div>
                  <div class="grid grid-cols-2 gap-2.5">
                    <button
                      type="button"
                      @click="approveRegistration(app)"
                      class="py-2 px-3 min-h-[38px] bg-emerald-600 hover:bg-emerald-700 text-white rounded-xl text-xs font-semibold transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/50 focus-visible:ring-offset-1"
                    >
                      Approve
                    </button>
                    <button
                      type="button"
                      @click="rejectRegistration(app)"
                      class="py-2 px-3 min-h-[38px] bg-white hover:bg-slate-50 text-slate-700 border border-slate-200 hover:border-slate-300 rounded-xl text-xs font-semibold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                    >
                      Reject
                    </button>
                  </div>
                </div>

                <div
                  v-if="pendingRegistrations.length === 0"
                  class="py-16 lg:h-full flex flex-col items-center justify-center text-center text-slate-500"
                >
                  <div class="w-12 h-12 rounded-2xl bg-emerald-50 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center mb-3 text-emerald-600">
                    <CheckCircle class="w-6 h-6" aria-hidden="true" />
                  </div>
                  <p class="text-sm font-medium text-slate-500">No pending registrations.</p>
                </div>
              </div>
            </section>

            <!-- Recent Activities -->
            <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col max-h-[460px] lg:h-[460px] overflow-hidden min-w-0">
              <div class="px-4 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/70 shrink-0">
                <div class="flex items-center gap-2.5 min-w-0">
                  <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <Activity class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight truncate">Recent Activities</h2>
                </div>
              </div>

              <div class="p-4 sm:p-6 flex-1 overflow-y-auto custom-scrollbar">
                <div class="relative border-l-2 border-slate-200/80 ml-2 space-y-5 py-1">
                  <div v-for="activity in recentActivities" :key="activity.id" class="relative pl-5 min-w-0">
                    <span :class="['absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 ring-4 ring-white', activity.color]"></span>
                    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-baseline gap-0.5 sm:gap-3 mb-0.5">
                      <h4 class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ activity.action }}</h4>
                      <span class="text-[11px] font-medium text-slate-400 whitespace-nowrap shrink-0 tabular-nums">{{ activity.time }}</span>
                    </div>
                    <p class="text-xs sm:text-sm text-slate-500 leading-relaxed break-words">{{ activity.desc }}</p>
                    <p class="text-xs font-semibold text-[#2563EB] mt-1 break-words">Admin: {{ activity.admin }}</p>
                  </div>
                </div>
              </div>
            </section>
          </div>
        </template>
      </div>
    </main>
  </div>

  <!-- Officer Details Drawer -->
  <Teleport to="body">
    <Transition name="drawer" :duration="260">
      <div
        v-if="isDrawerOpen && selectedOfficer"
        class="fixed inset-0 z-50 flex justify-end overflow-hidden font-sans"
        aria-labelledby="slide-over-title"
        role="dialog"
        aria-modal="true"
      >
        <div
          class="drawer-backdrop fixed inset-0 bg-slate-900/45 backdrop-blur-[2px]"
          @click="closeDrawer"
        ></div>

        <div class="drawer-panel relative max-w-md w-full bg-white h-full shadow-2xl flex flex-col border-l border-slate-200/80">
          <!-- Drawer Header -->
          <div class="p-5 sm:p-6 border-b border-slate-100 flex justify-between items-start gap-3 bg-slate-50/70 relative overflow-hidden shrink-0">
            <div class="absolute -top-2 -right-2 p-2 opacity-[0.04] text-slate-900 pointer-events-none select-none" aria-hidden="true">
              <Building2 class="w-32 h-32" />
            </div>
            <div class="relative z-10 flex items-center gap-3.5 min-w-0">
              <img
                :src="selectedOfficer.avatar"
                :alt="selectedOfficer.name"
                class="w-14 h-14 sm:w-16 sm:h-16 rounded-2xl ring-2 ring-white shadow-sm bg-slate-200 object-cover shrink-0"
              />
              <div class="min-w-0">
                <h2 id="slide-over-title" class="text-lg sm:text-xl font-bold text-slate-900 leading-snug break-words">
                  {{ selectedOfficer.name }}
                </h2>
                <p class="text-xs sm:text-sm font-semibold text-[#2563EB] mt-0.5 break-words">
                  {{ selectedOfficer.designation }}
                </p>
                <span :class="['mt-1.5 inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide', getStatusBadge(selectedOfficer.status)]">
                  <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                  {{ selectedOfficer.status }}
                </span>
              </div>
            </div>
            <button
              type="button"
              @click="closeDrawer"
              aria-label="Close officer details"
              class="relative z-10 p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-5 h-5" />
            </button>
          </div>

          <!-- Drawer Content -->
          <div class="flex-1 overflow-y-auto p-5 sm:p-6 custom-scrollbar space-y-6">
            <!-- Identity -->
            <div>
              <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-3">Identity &amp; Contact</h3>
              <div class="bg-slate-50/80 rounded-xl p-4 border border-slate-200/70 space-y-3 text-sm">
                <div class="flex items-start gap-2.5 min-w-0">
                  <BadgeCheck class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="text-slate-500 w-16 shrink-0">Emp ID:</span>
                  <span class="font-mono text-xs font-semibold text-slate-900 bg-white border border-slate-200/80 px-1.5 py-0.5 rounded break-all">
                    {{ selectedOfficer.empId }}
                  </span>
                </div>
                <div class="flex items-start gap-2.5 min-w-0">
                  <Building2 class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="text-slate-500 w-16 shrink-0">Dept:</span>
                  <span class="font-semibold text-slate-900 break-words min-w-0">{{ selectedOfficer.department }}</span>
                </div>
                <div class="flex items-start gap-2.5 min-w-0">
                  <Mail class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="text-slate-500 w-16 shrink-0">Email:</span>
                  <a href="#" class="font-medium text-[#2563EB] hover:underline break-all min-w-0">{{ selectedOfficer.email }}</a>
                </div>
                <div class="flex items-start gap-2.5 min-w-0">
                  <Phone class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="text-slate-500 w-16 shrink-0">Phone:</span>
                  <span class="font-medium text-slate-900 tabular-nums break-words min-w-0">{{ selectedOfficer.phone }}</span>
                </div>
                <div class="flex items-start gap-2.5 min-w-0">
                  <Calendar class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="text-slate-500 w-16 shrink-0">Joined:</span>
                  <span class="font-medium text-slate-900 tabular-nums break-words min-w-0">
                    {{ selectedOfficer.joined }} ({{ selectedOfficer.experience }})
                  </span>
                </div>
              </div>
            </div>

            <!-- Performance -->
            <div>
              <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-3">Performance Overview</h3>
              <div class="grid grid-cols-2 gap-3 mb-4">
                <div class="p-3.5 bg-slate-50/80 border border-slate-200/70 rounded-xl text-center">
                  <p class="text-[10px] sm:text-[11px] text-slate-500 uppercase font-semibold tracking-wider mb-1">Total Assigned</p>
                  <p class="text-xl font-bold text-slate-900 tabular-nums">{{ selectedOfficer.resolved + selectedOfficer.pending }}</p>
                </div>
                <div class="p-3.5 bg-slate-50/80 border border-slate-200/70 rounded-xl text-center">
                  <p class="text-[10px] sm:text-[11px] text-slate-500 uppercase font-semibold tracking-wider mb-1">Avg Res. Time</p>
                  <p class="text-xl font-bold text-slate-900 tabular-nums">{{ selectedOfficer.avgTime }}</p>
                </div>
                <div class="p-3.5 bg-emerald-50/75 border border-emerald-200/70 rounded-xl text-center">
                  <p class="text-[10px] sm:text-[11px] text-emerald-700 uppercase font-semibold tracking-wider mb-1">Resolved</p>
                  <p class="text-xl font-bold text-emerald-700 tabular-nums">{{ selectedOfficer.resolved }}</p>
                </div>
                <div class="p-3.5 bg-red-50/75 border border-red-200/70 rounded-xl text-center">
                  <p class="text-[10px] sm:text-[11px] text-red-700 uppercase font-semibold tracking-wider mb-1">Pending</p>
                  <p class="text-xl font-bold text-red-700 tabular-nums">{{ selectedOfficer.pending }}</p>
                </div>
              </div>

              <!-- Score Bar -->
              <div class="bg-slate-50/80 rounded-xl p-4 border border-slate-200/70">
                <div class="flex justify-between items-baseline mb-2">
                  <span class="text-sm font-semibold text-slate-700">Overall Score</span>
                  <span :class="['text-lg font-bold tabular-nums', getScoreColor(selectedOfficer.score)]">{{ selectedOfficer.score }}%</span>
                </div>
                <div class="w-full h-2 bg-slate-200/80 rounded-full overflow-hidden">
                  <div
                    :class="['h-full rounded-full transition-all duration-500', getScoreBg(selectedOfficer.score)]"
                    :style="{ width: `${Math.min(100, Math.max(0, Number(selectedOfficer.score) || 0))}%` }"
                  ></div>
                </div>
                <p class="text-xs font-medium text-slate-500 mt-2.5 flex items-center gap-1.5 tabular-nums">
                  <Award class="w-3.5 h-3.5 text-amber-500 shrink-0" aria-hidden="true" />
                  <span>Citizen Rating: {{ selectedOfficer.citizenRating }}/5.0</span>
                </p>
              </div>
            </div>
          </div>

          <!-- Drawer Actions -->
          <div class="p-4 border-t border-slate-100 bg-slate-50/70 grid grid-cols-1 min-[340px]:grid-cols-2 gap-2.5 shrink-0">
            <button
              type="button"
              @click="router.push(`/admin/officerdetails/${selectedOfficer.id}`)"
              class="min-[340px]:col-span-2 py-2.5 px-4 min-h-[42px] bg-blue-50/90 text-[#2563EB] font-semibold text-sm rounded-xl hover:bg-blue-100/80 transition-colors ring-1 ring-inset ring-blue-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              View Full Details
            </button>
            <button
              type="button"
              @click="openModal('edit', selectedOfficer)"
              class="py-2.5 px-4 min-h-[42px] bg-white border border-slate-200 text-slate-700 font-semibold text-sm rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Edit Profile
            </button>
            <button
              type="button"
              @click="openModal('transfer', selectedOfficer)"
              class="py-2.5 px-4 min-h-[42px] bg-[#2563EB] text-white font-semibold text-sm rounded-xl hover:bg-[#1E40AF] transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              Transfer Dept
            </button>
            <button
              type="button"
              @click="openModal('reset', selectedOfficer)"
              class="py-2.5 px-4 min-h-[42px] bg-white border border-slate-200 text-slate-700 font-semibold text-sm rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Reset Auth
            </button>
            <button
              v-if="selectedOfficer.status === 'Active'"
              type="button"
              @click="openModal('suspend', selectedOfficer)"
              class="py-2.5 px-4 min-h-[42px] bg-red-50 text-red-700 font-semibold text-sm rounded-xl hover:bg-red-100/80 transition-colors ring-1 ring-inset ring-red-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
            >
              Suspend
            </button>
            <button
              v-else
              type="button"
              @click="submitReactivate(selectedOfficer)"
              :disabled="isSubmitting"
              class="py-2.5 px-4 min-h-[42px] bg-emerald-50 text-emerald-700 font-semibold text-sm rounded-xl hover:bg-emerald-100/80 transition-colors ring-1 ring-inset ring-emerald-600/20 inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
            >
              <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-emerald-600/30 border-t-emerald-600 animate-spin" aria-hidden="true"></span>
              <span>Reactivate</span>
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>

  <!-- Modals Container -->
  <Teleport to="body">
    <Transition name="modal" :duration="220">
      <div
        v-if="activeModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-3.5 sm:p-4 font-sans"
        role="dialog"
        aria-modal="true"
      >
        <div
          class="modal-backdrop fixed inset-0 bg-slate-900/55 backdrop-blur-[2px]"
          @click="handleBackdropClose"
        ></div>

        <!-- 1. Create / Edit Officer Modal -->
        <div
          v-if="activeModal === 'create' || activeModal === 'edit'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-2xl max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="p-4 sm:p-6 border-b border-slate-100 bg-slate-50/80 flex justify-between items-start gap-3">
            <div class="flex items-start gap-3 min-w-0">
              <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 mt-0.5">
                <UserPlus v-if="activeModal === 'create'" class="w-5 h-5" aria-hidden="true" />
                <Pencil v-else class="w-5 h-5" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <h2 class="text-lg sm:text-xl font-bold text-slate-900 leading-snug">
                  {{ activeModal === 'create' ? 'Create Officer Account' : 'Edit Officer Profile' }}
                </h2>
                <p class="text-xs sm:text-sm text-slate-500 mt-0.5">
                  Fill in the official details to manage system access.
                </p>
              </div>
            </div>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="p-2 text-slate-400 rounded-lg hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <form @submit.prevent="handleActionClose" class="p-4 sm:p-6 space-y-5">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 sm:gap-5">
              <div>
                <label for="officer-fullname" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Full Name</label>
                <input
                  id="officer-fullname"
                  type="text"
                  class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
                  placeholder="e.g. Ramesh Kumar"
                />
              </div>
              <div>
                <label for="officer-empid" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Employee ID</label>
                <input
                  id="officer-empid"
                  type="text"
                  class="w-full px-3.5 py-2.5 min-h-[42px] border border-slate-200 rounded-xl text-sm font-mono text-slate-800 placeholder:text-slate-400 placeholder:font-sans focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none bg-slate-50/80 disabled:opacity-60 disabled:cursor-not-allowed transition-all"
                  placeholder="e.g. OFC-1045"
                  :disabled="activeModal === 'edit'"
                />
              </div>
              <div>
                <label for="officer-email" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Email Address</label>
                <input
                  id="officer-email"
                  type="email"
                  class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
                  placeholder="name@civicdesk.gov"
                />
              </div>
              <div>
                <label for="officer-phone" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Phone Number</label>
                <input
                  id="officer-phone"
                  type="text"
                  class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all tabular-nums"
                  placeholder="+91 98765 43210"
                />
              </div>
              <div>
                <label for="officer-dept" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Department Assignment</label>
                <select
                  id="officer-dept"
                  class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
                >
                  <option v-for="dept in departmentList" :key="dept">{{ dept }}</option>
                </select>
              </div>
              <div>
                <label for="officer-designation" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Designation</label>
                <select
                  id="officer-designation"
                  class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
                >
                  <option>Senior Civic Officer</option>
                  <option>Field Officer</option>
                  <option>Department Head</option>
                  <option>Inspector</option>
                </select>
              </div>

              <div v-if="activeModal === 'create'" class="md:col-span-2 grid grid-cols-1 md:grid-cols-2 gap-4 sm:gap-5 pt-4 border-t border-slate-100">
                <div>
                  <label for="officer-password" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Temporary Password</label>
                  <input
                    id="officer-password"
                    type="password"
                    class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
                    placeholder="••••••••"
                  />
                </div>
                <div>
                  <label for="officer-confirm-password" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Confirm Password</label>
                  <input
                    id="officer-confirm-password"
                    type="password"
                    class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
                    placeholder="••••••••"
                  />
                </div>
              </div>

              <div v-if="activeModal === 'edit'">
                <label for="officer-status" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Account Status</label>
                <select
                  id="officer-status"
                  class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
                >
                  <option>Active</option>
                  <option>Suspended</option>
                </select>
              </div>
            </div>

            <div class="pt-4 border-t border-slate-100 flex flex-col-reverse min-[360px]:flex-row justify-end gap-2.5">
              <button
                type="button"
                @click="closeModal"
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 hover:border-slate-300 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                class="px-6 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                {{ activeModal === 'create' ? 'Create Account' : 'Save Changes' }}
              </button>
            </div>
          </form>
        </div>

        <!-- 2. Transfer Officer Modal -->
        <div
          v-if="activeModal === 'transfer'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-md max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="p-4 sm:p-5 border-b border-slate-100 bg-slate-50/80 flex items-start justify-between gap-3">
            <div class="flex items-start gap-3 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0 mt-0.5">
                <RefreshCw class="w-4 h-4" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <h2 class="text-lg sm:text-xl font-bold text-slate-900 leading-snug">Transfer Department</h2>
                <p class="text-xs sm:text-sm text-slate-500 mt-0.5 break-words">
                  Reassign <strong class="font-semibold text-slate-900">{{ targetOfficer?.name || 'Officer' }}</strong> to a new department.
                </p>
              </div>
            </div>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="p-2 text-slate-400 rounded-lg hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <form @submit.prevent="submitTransfer" class="p-4 sm:p-6 space-y-4">
            <div class="p-3.5 bg-slate-50/80 border border-slate-200/70 rounded-xl text-sm">
              <span class="text-slate-500 block text-[11px] uppercase font-semibold tracking-wider mb-0.5">Current Department</span>
              <span class="font-semibold text-slate-900 break-words">{{ targetOfficer?.department || 'Select from table first' }}</span>
            </div>
            <div>
              <label for="transfer-dept" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">New Department</label>
              <select
                id="transfer-dept"
                v-model="transferForm.departmentId"
                required
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
              >
                <option value="" disabled>Select a department</option>
                <option v-for="dept in departmentOptions" :key="dept.id" :value="dept.id">{{ dept.name }}</option>
              </select>
            </div>
            <div>
              <label for="transfer-date" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Effective Date</label>
              <input
                id="transfer-date"
                type="date"
                class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
              />
            </div>
            <div>
              <label for="transfer-reason" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Reason for Transfer</label>
              <textarea
                id="transfer-reason"
                rows="2"
                class="w-full px-3.5 py-2.5 bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none resize-y min-h-[76px] transition-all"
              ></textarea>
            </div>
            <div class="pt-4 flex flex-col-reverse min-[360px]:flex-row justify-end gap-2.5 border-t border-slate-100">
              <button
                type="button"
                @click="closeModal"
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 hover:border-slate-300 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="isSubmitting"
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-amber-500 hover:bg-amber-600 rounded-xl transition-colors shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/50 focus-visible:ring-offset-1"
              >
                <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                <span>Process Transfer</span>
              </button>
            </div>
          </form>
        </div>

        <!-- 3. Suspend Officer Modal -->
        <div
          v-if="activeModal === 'suspend'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-md max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="p-4 sm:p-5 border-b border-slate-100 bg-slate-50/80 flex items-center justify-between gap-3">
            <div class="flex items-center gap-3 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
                <AlertTriangle class="w-5 h-5" aria-hidden="true" />
              </div>
              <h2 class="text-lg sm:text-xl font-bold text-slate-900 leading-snug truncate">Suspend Account</h2>
            </div>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="p-2 text-slate-400 rounded-lg hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <form @submit.prevent="submitSuspend" class="p-4 sm:p-6 space-y-4">
            <div class="p-3.5 bg-red-50/90 border border-red-200/80 rounded-xl">
              <p class="text-xs sm:text-sm text-red-700 font-medium leading-relaxed break-words">
                Warning: Suspending <strong class="font-bold text-red-900">{{ targetOfficer?.name }}</strong> will immediately revoke their platform access.
              </p>
            </div>
            <div>
              <label for="suspend-reason" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Reason for Suspension</label>
              <select
                id="suspend-reason"
                v-model="suspendForm.reason"
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-red-500/10 focus:border-red-500 outline-none transition-all cursor-pointer"
              >
                <option>Policy Violation</option>
                <option>Poor Performance Review</option>
                <option>Administrative Leave</option>
                <option>Other</option>
              </select>
            </div>
            <div class="pt-4 flex flex-col-reverse min-[360px]:flex-row justify-end gap-2.5 border-t border-slate-100">
              <button
                type="button"
                @click="closeModal"
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 hover:border-slate-300 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="isSubmitting"
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-red-600 hover:bg-red-700 rounded-xl shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/50 focus-visible:ring-offset-1"
              >
                <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                <span>Confirm Suspension</span>
              </button>
            </div>
          </form>
        </div>

        <!-- 4. Reset Account / Delete Modals (Simplified) -->
        <div
          v-if="activeModal === 'reset'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-sm p-5 sm:p-6 text-center max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="w-14 h-14 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <Key class="w-7 h-7" aria-hidden="true" />
          </div>
          <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-1.5">Reset Account Credentials</h2>
          <p class="text-sm text-slate-500 leading-relaxed mb-6 break-words">
            Send a password reset link to <strong class="font-semibold text-slate-900 break-all">{{ targetOfficer?.email }}</strong>.
          </p>
          <div class="flex flex-col gap-2.5">
            <button
              type="button"
              @click="handleActionClose"
              class="w-full py-2.5 px-4 min-h-[42px] text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              Send Reset Link
            </button>
            <button
              type="button"
              @click="closeModal"
              class="w-full py-2.5 px-4 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 hover:border-slate-300 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Cancel
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, reactive, nextTick } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  Users, UserPlus, UserCheck, UserMinus, Building2,
  ClipboardList, BarChart3, TrendingUp, Award,
  Search, Eye, Pencil, RefreshCw, Clock, Calendar,
  Mail, Phone, BadgeCheck, Activity, AlertTriangle, Key, X,
  Lightbulb, CheckCircle, Zap, ChevronRight, RotateCcw
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

// View State
const isDrawerOpen = ref(false);
const activeModal = ref(null);
const selectedOfficer = ref(null);
const targetOfficer = ref(null);
const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
const isLoading = ref(true);
const errorMessage = ref('');
const isSubmitting = ref(false);
let drawerCloseTimer = null;

// --- Live data — populated from the backend ---
const STAT_META = {
  total_officers:    { label: 'Total Officers',    icon: Users,      colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  active_officers:   { label: 'Active Officers',   icon: UserCheck,  colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  pending_approvals: { label: 'Pending Approvals', icon: Clock,      colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-amber-600' },
  suspended:         { label: 'Suspended',         icon: UserMinus,  colorClass: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         textClass: 'text-red-600' },
  departments:       { label: 'Departments',       icon: Building2,  colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   textClass: 'text-purple-600' },
  avg_rating:        { label: 'Avg Rating',        icon: Award,      colorClass: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',   textClass: 'text-[#1E40AF]' },
};
const STAT_ORDER = ['total_officers', 'active_officers', 'pending_approvals', 'suspended', 'departments', 'avg_rating'];
const INSIGHT_ICONS = { 'Top Performer': Award, 'Most Active Dept': TrendingUp, 'Highest Workload': Activity };
const ACTIVITY_COLORS = {
  officer_approved: 'border-emerald-500', officer_rejected: 'border-red-500',
  officer_suspended: 'border-red-500', officer_reactivated: 'border-emerald-500',
  officer_transferred: 'border-amber-500', officer_updated: 'border-blue-500',
};

const topStats = ref([]);
const quickInsights = ref([]);
const officers = ref([]);
const pendingRegistrations = ref([]);
const recentActivities = ref([]);
const departmentList = ref([]);        // department names, for filters/legacy selects
const departmentOptions = ref([]);     // [{id, name}], needed for the transfer modal

const timeAgo = (iso) => {
  if (!iso) return '';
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

const fetchOfficers = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/officers`, authHeaders());

    topStats.value = STAT_ORDER
      .filter(key => key in data.top_stats)
      .map(key => ({
        ...STAT_META[key],
        value: key === 'avg_rating'
          ? (data.top_stats[key] != null ? `${data.top_stats[key]}/5` : 'N/A')
          : data.top_stats[key],
      }));

    quickInsights.value = data.quick_insights.map(i => ({ ...i, icon: INSIGHT_ICONS[i.label] || Lightbulb }));
    officers.value = data.officers;
    pendingRegistrations.value = data.pending_registrations;
    recentActivities.value = data.recent_activities.map(a => ({
      id: a.id,
      action: a.action,
      desc: a.description,
      time: timeAgo(a.created_at),
      admin: a.admin,
      color: 'border-blue-500',
    }));
    departmentList.value = data.departments;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    errorMessage.value = err.response?.data?.message || 'Failed to load officers.';
  } finally {
    isLoading.value = false;
  }

  // Charts live behind v-else="isLoading" — wait for that flip to reach
  // the DOM before the <canvas> elements exist, otherwise renderCharts()'s
  // own ref guard silently no-ops and the charts never draw.
  if (officers.value.length) {
    await nextTick();
    renderCharts();
  }
};

const fetchDepartmentOptions = async () => {
  try {
    const { data } = await axios.get(`${API_BASE}/departments`, authHeaders());
    departmentOptions.value = data.departments.map(d => ({ id: d.id, name: d.name }));
  } catch (err) {
    // Non-fatal — the transfer modal just won't have options if this fails.
  }
};

// --- Filters & Sorting ---
const filters = reactive({
  search: '',
  status: 'All',
  department: 'All',
  performance: 'All',
  sort: 'Name'
});

const filteredOfficers = computed(() => {
  let result = officers.value;

  if (filters.search) {
    const q = filters.search.toLowerCase();
    result = result.filter(o => o.name.toLowerCase().includes(q) || o.empId.toLowerCase().includes(q) || o.email.toLowerCase().includes(q));
  }
  if (filters.status !== 'All') result = result.filter(o => o.status === filters.status);
  if (filters.department !== 'All') result = result.filter(o => o.department === filters.department);
  if (filters.performance !== 'All') {
    result = result.filter(o => {
      if (filters.performance === 'Excellent') return o.score >= 90;
      if (filters.performance === 'Good') return o.score >= 80 && o.score < 90;
      if (filters.performance === 'Average') return o.score >= 60 && o.score < 80;
      return o.score < 60;
    });
  }

  result = [...result].sort((a, b) => {
    if (filters.sort === 'Name') return a.name.localeCompare(b.name);
    if (filters.sort === 'Complaints') return (b.resolved + b.pending) - (a.resolved + a.pending);
    if (filters.sort === 'Score') return b.score - a.score;
    return 0;
  });

  return result;
});

const resetFilters = () => {
  filters.search = '';
  filters.status = 'All';
  filters.department = 'All';
  filters.performance = 'All';
  filters.sort = 'Name';
};

// --- UI Logic ---
const getStatusBadge = (status) => {
  switch (status) {
    case 'Active': return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
    case 'Suspended': return 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
    case 'Pending': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    default: return 'bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/20';
  }
};
const getScoreColor = (score) => {
  if (score >= 90) return 'text-emerald-600';
  if (score >= 80) return 'text-[#2563EB]';
  if (score >= 60) return 'text-amber-600';
  return 'text-red-600';
};
const getScoreBg = (score) => {
  if (score >= 90) return 'bg-emerald-500';
  if (score >= 80) return 'bg-[#2563EB]';
  if (score >= 60) return 'bg-amber-500';
  return 'bg-red-500';
};

const scrollTo = (id) => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });

// Modal / Drawer interactions
const openDrawer = (officer) => {
  if (drawerCloseTimer) {
    clearTimeout(drawerCloseTimer);
    drawerCloseTimer = null;
  }
  selectedOfficer.value = officer;
  isDrawerOpen.value = true;
};
const closeDrawer = () => {
  isDrawerOpen.value = false;
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  drawerCloseTimer = setTimeout(() => {
    selectedOfficer.value = null;
    drawerCloseTimer = null;
  }, 260);
};
const openModal = (type, officer = null) => {
  activeModal.value = type;
  if (officer) targetOfficer.value = officer;
  if (type === 'suspend') suspendForm.reason = 'Policy Violation';
  if (type === 'transfer') transferForm.departmentId = '';
};
const closeModal = () => {
  activeModal.value = null;
  targetOfficer.value = null;
};
const handleBackdropClose = () => {
  if (!isSubmitting.value) closeModal();
};
const handleActionClose = () => {
  closeModal();
  closeDrawer();
};

const handleKeydown = (e) => {
  if (e.key !== 'Escape') return;
  if (activeModal.value) {
    if (!isSubmitting.value) closeModal();
  } else if (isDrawerOpen.value) {
    closeDrawer();
  }
};

// --- Backend-wired actions ---
const suspendForm = reactive({ reason: 'Policy Violation' });
const transferForm = reactive({ departmentId: '' });

const approveRegistration = async (reg) => {
  try {
    await axios.patch(`${API_BASE}/users/${reg.id}/approve`, {}, authHeaders());
    await fetchOfficers();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to approve registration.';
  }
};

const rejectRegistration = async (reg) => {
  try {
    await axios.patch(`${API_BASE}/users/${reg.id}/reject`, {}, authHeaders());
    await fetchOfficers();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to reject registration.';
  }
};

const submitSuspend = async () => {
  if (!targetOfficer.value) return;
  isSubmitting.value = true;
  try {
    await axios.patch(
      `${API_BASE}/officers/${targetOfficer.value.id}/suspend`,
      { reason: suspendForm.reason },
      authHeaders()
    );
    handleActionClose();
    await fetchOfficers();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to suspend officer.';
  } finally {
    isSubmitting.value = false;
  }
};

const submitReactivate = async (officer) => {
  if (!officer) return;
  isSubmitting.value = true;
  try {
    await axios.patch(`${API_BASE}/officers/${officer.id}/reactivate`, {}, authHeaders());
    handleActionClose();
    await fetchOfficers();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to reactivate officer.';
  } finally {
    isSubmitting.value = false;
  }
};

const submitTransfer = async () => {
  if (!targetOfficer.value || !transferForm.departmentId) return;
  isSubmitting.value = true;
  try {
    await axios.patch(
      `${API_BASE}/officers/${targetOfficer.value.id}/transfer`,
      { departmentId: transferForm.departmentId },
      authHeaders()
    );
    handleActionClose();
    await fetchOfficers();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to transfer officer.';
  } finally {
    isSubmitting.value = false;
  }
};

// --- Charts — driven by the officers list once it loads ---
const barChartRef = ref(null);
const pieChartRef = ref(null);
let barChart = null;
let pieChart = null;
const CHART_COLORS = ['#2563EB', '#1E40AF', '#3B82F6', '#60A5FA', '#93C5FD', '#BFDBFE', '#DBEAFE'];

const destroyCharts = () => {
  barChart?.destroy();
  barChart = null;
  pieChart?.destroy();
  pieChart = null;
};

const renderCharts = () => {
  if (!barChartRef.value || !pieChartRef.value) return;

  const topFive = [...officers.value]
    .sort((a, b) => (b.resolved + b.pending) - (a.resolved + a.pending))
    .slice(0, 5);

  barChart?.destroy();
  barChart = new Chart(barChartRef.value, {
    type: 'bar',
    data: {
      labels: topFive.map(o => o.name.split(' ')[0]),
      datasets: [
        { label: 'Resolved', data: topFive.map(o => o.resolved), backgroundColor: '#22C55E', borderRadius: 6, maxBarThickness: 44 },
        { label: 'Pending', data: topFive.map(o => o.pending), backgroundColor: '#EF4444', borderRadius: 6, maxBarThickness: 44 }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: 'index', intersect: false },
      plugins: {
        legend: {
          position: 'top',
          align: 'end',
          labels: {
            usePointStyle: true,
            boxWidth: 8,
            padding: 16,
            color: '#475569',
            font: { family: 'Inter, sans-serif', size: 12, weight: '500' }
          }
        },
        tooltip: {
          backgroundColor: '#0F172A',
          padding: 10,
          cornerRadius: 8,
          titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
          bodyFont: { family: 'Inter, sans-serif', size: 12 }
        }
      },
      scales: {
        x: {
          stacked: true,
          grid: { display: false },
          border: { display: false },
          ticks: {
            color: '#64748B',
            font: { family: 'Inter, sans-serif', size: 11 }
          }
        },
        y: {
          stacked: true,
          beginAtZero: true,
          grid: { color: '#E2E8F0' },
          border: { display: false },
          ticks: {
            precision: 0,
            color: '#64748B',
            font: { family: 'Inter, sans-serif', size: 11 }
          }
        }
      }
    }
  });

  const byDept = {};
  officers.value.forEach(o => { const d = o.department || 'Unassigned'; byDept[d] = (byDept[d] || 0) + 1; });
  const deptLabels = Object.keys(byDept);

  pieChart?.destroy();
  pieChart = new Chart(pieChartRef.value, {
    type: 'doughnut',
    data: {
      labels: deptLabels,
      datasets: [{
        data: deptLabels.map(l => byDept[l]),
        backgroundColor: deptLabels.map((_, i) => CHART_COLORS[i % CHART_COLORS.length]),
        borderWidth: 2,
        borderColor: '#FFFFFF',
        hoverOffset: 5
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '68%',
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            usePointStyle: true,
            boxWidth: 8,
            padding: 12,
            color: '#475569',
            font: { family: 'Inter, sans-serif', size: 11, weight: '500' }
          }
        },
        tooltip: {
          backgroundColor: '#0F172A',
          padding: 10,
          cornerRadius: 8,
          titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
          bodyFont: { family: 'Inter, sans-serif', size: 12 }
        }
      }
    }
  });
};

onMounted(() => {
  window.addEventListener('keydown', handleKeydown);
  fetchOfficers();
  fetchDepartmentOptions();
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  destroyCharts();
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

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
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

/* Drawer Enter / Leave Transition */
.drawer-enter-active .drawer-backdrop,
.drawer-leave-active .drawer-backdrop { transition: opacity 0.22s ease; }
.drawer-enter-from .drawer-backdrop,
.drawer-leave-to .drawer-backdrop { opacity: 0; }

.drawer-enter-active .drawer-panel,
.drawer-leave-active .drawer-panel { transition: transform 0.26s cubic-bezier(0.16, 1, 0.3, 1); }
.drawer-enter-from .drawer-panel,
.drawer-leave-to .drawer-panel { transform: translateX(100%); }

/* Modal Enter / Leave Transition */
.modal-enter-active .modal-backdrop,
.modal-leave-active .modal-backdrop { transition: opacity 0.18s ease; }
.modal-enter-from .modal-backdrop,
.modal-leave-to .modal-backdrop { opacity: 0; }

.modal-enter-active .modal-panel,
.modal-leave-active .modal-panel { transition: opacity 0.2s ease, transform 0.22s cubic-bezier(0.16, 1, 0.3, 1); }
.modal-enter-from .modal-panel,
.modal-leave-to .modal-panel { opacity: 0; transform: scale(0.96) translateY(6px); }
</style>