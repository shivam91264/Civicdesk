<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Page Header -->
    <header class="flex flex-col gap-2 min-w-0">
      <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-1.5 text-xs sm:text-[13px] font-medium text-slate-500">
        <router-link
          to="/officer/dashboard"
          class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
        >
          Dashboard
        </router-link>
        <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
        <span class="text-slate-900 font-semibold" aria-current="page">Analytics &amp; Reports</span>
      </nav>

      <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
        <div
          class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
          aria-hidden="true"
        >
          <BarChart3 class="w-5 h-5" />
        </div>
        <div class="min-w-0">
          <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
            Analytics &amp; Reports
          </h1>
          <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
            Trends and performance across the complaints assigned to you.
          </p>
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
        @click="fetchAnalytics"
        class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Global Filters -->
    <section
      aria-label="Filters"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] p-4 sm:p-5"
    >
      <div class="flex flex-col xl:flex-row xl:items-center gap-3.5 xl:gap-4">
        <!-- Filters Label (and compact Reset on tablet/laptop header row) -->
        <div class="flex items-center justify-between xl:justify-start gap-3 shrink-0">
          <div class="flex items-center gap-2.5 text-sm font-bold text-slate-800">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
              <Filter class="w-4 h-4" aria-hidden="true" />
            </span>
            <span>Filters</span>
          </div>

          <button
            type="button"
            @click="resetFilters"
            :class="[
              'hidden sm:inline-flex xl:hidden items-center justify-center gap-1.5 min-h-[38px] px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold border transition-all duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
              hasActiveFilters
                ? 'bg-blue-50/70 text-[#2563EB] border-blue-200 hover:bg-blue-100/70'
                : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
            ]"
          >
            <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Reset</span>
          </button>
        </div>

        <div class="hidden xl:block w-px h-8 bg-slate-200/90 shrink-0" aria-hidden="true"></div>

        <!-- Filter Selects -->
        <div class="grid grid-cols-1 sm:grid-cols-3 xl:flex xl:flex-wrap xl:items-center gap-2.5 sm:gap-3 flex-1 min-w-0">
          <!-- Date -->
          <div class="relative min-w-0 xl:min-w-[165px]">
            <Calendar class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            <select
              v-model="filters.date"
              aria-label="Date range"
              class="w-full h-10 pl-9 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm font-medium text-slate-700 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
            >
              <option value="today">Today</option>
              <option value="week">This Week</option>
              <option value="month">This Month</option>
              <option value="quarter">Last 3 Months</option>
              <option value="year">This Year</option>
            </select>
            <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          </div>

          <!-- Category -->
          <div class="relative min-w-0 xl:min-w-[185px]">
            <Tag class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            <select
              v-model="filters.category"
              aria-label="Category"
              class="w-full h-10 pl-9 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm font-medium text-slate-700 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all truncate"
            >
              <option value="all">All Categories</option>
              <option v-for="c in categoryOptions" :key="c" :value="c">{{ c }}</option>
            </select>
            <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          </div>

          <!-- Ward -->
          <div class="relative min-w-0 xl:min-w-[170px]">
            <MapPin class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            <select
              v-model="filters.ward"
              aria-label="Ward"
              class="w-full h-10 pl-9 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm font-medium text-slate-700 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all truncate"
            >
              <option value="all">All Wards</option>
              <option v-for="w in wardOptions" :key="w" :value="w">{{ w }}</option>
            </select>
            <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          </div>
        </div>

        <!-- Reset Button (mobile + xl desktop) -->
        <button
          type="button"
          @click="resetFilters"
          :class="[
            'sm:hidden xl:inline-flex items-center justify-center gap-1.5 min-h-[40px] w-full xl:w-auto px-4 py-2 rounded-xl text-sm font-semibold border shrink-0 transition-all duration-150 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
            hasActiveFilters
              ? 'bg-blue-50/75 text-[#2563EB] border-blue-200 hover:bg-blue-100/75'
              : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
          ]"
        >
          <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
          <span>Reset</span>
        </button>
      </div>
    </section>

    <!-- Loading State -->
    <div
      v-if="isLoading"
      role="status"
      aria-live="polite"
      class="space-y-5 sm:space-y-6"
    >
      <div class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-10 flex flex-col items-center justify-center text-center">
        <div class="w-12 h-12 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3">
          <Loader2 class="w-6 h-6 animate-spin motion-reduce:animate-none" aria-hidden="true" />
        </div>
        <p class="text-sm font-medium text-slate-500">Loading analytics…</p>
      </div>

      <!-- Subtle Skeleton Grid -->
      <div class="kpi-grid grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-4 lg:gap-5" aria-hidden="true">
        <div
          v-for="n in 4"
          :key="n"
          class="bg-white rounded-2xl border border-slate-200/80 p-4 sm:p-5 space-y-3 animate-pulse motion-reduce:animate-none"
        >
          <div class="w-10 h-10 rounded-xl bg-slate-200/80"></div>
          <div class="h-7 w-20 rounded-lg bg-slate-200/80"></div>
          <div class="h-3.5 w-28 max-w-full rounded bg-slate-100"></div>
        </div>
      </div>

      <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6" aria-hidden="true">
        <div class="xl:col-span-2 h-[320px] bg-white rounded-2xl border border-slate-200/80 p-6 animate-pulse motion-reduce:animate-none">
          <div class="h-4 w-44 rounded bg-slate-200/80 mb-2"></div>
          <div class="h-3 w-64 max-w-full rounded bg-slate-100 mb-6"></div>
          <div class="h-[210px] w-full rounded-xl bg-slate-100/80"></div>
        </div>
        <div class="h-[320px] bg-white rounded-2xl border border-slate-200/80 p-6 animate-pulse motion-reduce:animate-none">
          <div class="h-4 w-36 rounded bg-slate-200/80 mb-2"></div>
          <div class="h-3 w-48 max-w-full rounded bg-slate-100 mb-6"></div>
          <div class="w-40 h-40 mx-auto rounded-full bg-slate-100/90"></div>
        </div>
      </div>
    </div>

    <template v-else>
      <!-- Executive KPIs -->
      <section aria-label="Key Performance Indicators" class="kpi-grid grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-4 lg:gap-5">
        <article
          v-for="kpi in kpiCards"
          :key="kpi.title"
          class="group relative flex flex-col h-full min-w-0 overflow-hidden bg-white p-3.5 sm:p-4 lg:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] hover:border-blue-300/75 hover:shadow-[0_14px_30px_-14px_rgba(15,23,42,0.16)] hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200"
        >
          <!-- Subtle Hover Top Hairline -->
          <div
            class="absolute top-0 inset-x-0 h-[2.5px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
            aria-hidden="true"
          ></div>
          <!-- Ambient Corner Glow -->
          <div
            class="absolute -top-10 -right-10 w-24 h-24 rounded-full bg-slate-100/70 group-hover:bg-blue-50/90 blur-2xl transition-colors duration-300 pointer-events-none"
            aria-hidden="true"
          ></div>

          <div
            :class="[
              'relative z-10 w-9 h-9 sm:w-10 sm:h-10 xl:w-11 xl:h-11 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center mb-3 sm:mb-4 shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200',
              kpi.iconBg,
              kpi.iconColor
            ]"
            aria-hidden="true"
          >
            <component :is="kpi.icon" class="w-4 h-4 sm:w-5 sm:h-5" />
          </div>

          <div class="relative z-10 min-w-0 flex-1 flex flex-col">
            <p class="text-xl sm:text-2xl xl:text-[32px] font-extrabold text-slate-900 tracking-[-0.025em] leading-[1.1] tabular-nums break-words">
              {{ kpi.value }}
            </p>
            <p class="text-xs sm:text-sm font-semibold text-slate-600 mt-1.5 leading-snug break-words">
              {{ kpi.title }}
            </p>
            <p class="text-[11px] font-medium text-slate-400 mt-auto pt-1 leading-snug break-words">
              {{ kpi.desc }}
            </p>
          </div>
        </article>
      </section>

      <!-- Charts Grid 1: Trends & Categories -->
      <section class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6">
        <!-- Volume Trend -->
        <article class="xl:col-span-2 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden flex flex-col min-w-0">
          <div class="px-4 py-4 sm:px-6 sm:py-5 border-b border-slate-100 flex items-start gap-3 min-w-0">
            <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 mt-0.5" aria-hidden="true">
              <TrendingUp class="w-4 h-4" />
            </div>
            <div class="min-w-0">
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                Complaint Volume Trend
              </h3>
              <p class="text-xs text-slate-500 mt-0.5 leading-relaxed break-words">
                Received vs. resolved, day by day, over the selected period
              </p>
            </div>
          </div>

          <div class="p-4 sm:p-6 flex-1 min-w-0">
            <div class="h-[250px] sm:h-[300px] w-full relative min-w-0">
              <canvas v-if="trend.length" ref="trendChartRef"></canvas>
              <div v-else class="h-full flex flex-col items-center justify-center text-center px-4">
                <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-3">
                  <Inbox class="w-5 h-5 text-slate-400" aria-hidden="true" />
                </div>
                <p class="text-sm font-medium text-slate-500">No complaints in this period.</p>
              </div>
            </div>
          </div>
        </article>

        <!-- Categories Doughnut -->
        <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden flex flex-col min-w-0">
          <div class="px-4 py-4 sm:px-6 sm:py-5 border-b border-slate-100 flex items-start gap-3 min-w-0">
            <div class="w-9 h-9 rounded-xl bg-violet-50 text-violet-600 ring-1 ring-inset ring-violet-600/15 flex items-center justify-center shrink-0 mt-0.5" aria-hidden="true">
              <PieChart class="w-4 h-4" />
            </div>
            <div class="min-w-0">
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                Complaint Categories
              </h3>
              <p class="text-xs text-slate-500 mt-0.5 leading-relaxed break-words">
                Distribution within this period
              </p>
            </div>
          </div>

          <div class="p-4 sm:p-6 flex-1 flex items-center min-w-0">
            <div class="h-[260px] sm:h-[300px] w-full relative min-w-0">
              <canvas v-if="categoryBreakdown.length" ref="categoryChartRef"></canvas>
              <div v-else class="h-full flex flex-col items-center justify-center text-center px-4">
                <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-3">
                  <Inbox class="w-5 h-5 text-slate-400" aria-hidden="true" />
                </div>
                <p class="text-sm font-medium text-slate-500">No data yet.</p>
              </div>
            </div>
          </div>
        </article>
      </section>

      <!-- Charts Grid 2: Category Performance & Ward Status -->
      <section class="grid grid-cols-1 xl:grid-cols-2 gap-5 sm:gap-6">
        <!-- Resolution Rate by Category -->
        <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden flex flex-col min-w-0">
          <div class="px-4 py-4 sm:px-6 sm:py-5 border-b border-slate-100 flex items-start gap-3 min-w-0">
            <div class="w-9 h-9 rounded-xl bg-teal-50 text-teal-600 ring-1 ring-inset ring-teal-600/15 flex items-center justify-center shrink-0 mt-0.5" aria-hidden="true">
              <CheckCircle class="w-4 h-4" />
            </div>
            <div class="min-w-0">
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                Resolution Rate by Category
              </h3>
              <p class="text-xs text-slate-500 mt-0.5 leading-relaxed break-words">
                % of complaints resolved, per category
              </p>
            </div>
          </div>

          <div class="p-4 sm:p-6 flex-1 min-w-0">
            <div class="h-[250px] sm:h-[280px] w-full relative min-w-0">
              <canvas v-if="categoryPerformance.length" ref="categoryPerfChartRef"></canvas>
              <div v-else class="h-full flex flex-col items-center justify-center text-center px-4">
                <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-3">
                  <Inbox class="w-5 h-5 text-slate-400" aria-hidden="true" />
                </div>
                <p class="text-sm font-medium text-slate-500">No data yet.</p>
              </div>
            </div>
          </div>
        </article>

        <!-- Complaint Status by Ward -->
        <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden flex flex-col min-w-0">
          <div class="px-4 py-4 sm:px-6 sm:py-5 border-b border-slate-100 flex items-start gap-3 min-w-0">
            <div class="w-9 h-9 rounded-xl bg-indigo-50 text-indigo-600 ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0 mt-0.5" aria-hidden="true">
              <MapPin class="w-4 h-4" />
            </div>
            <div class="min-w-0">
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                Complaint Status by Ward
              </h3>
              <p class="text-xs text-slate-500 mt-0.5 leading-relaxed break-words">
                Current lifecycle stage, grouped by ward
              </p>
            </div>
          </div>

          <div class="p-4 sm:p-6 flex-1 min-w-0">
            <div class="h-[250px] sm:h-[280px] w-full relative min-w-0">
              <canvas v-if="wardStatus.length" ref="wardChartRef"></canvas>
              <div v-else class="h-full flex flex-col items-center justify-center text-center px-4">
                <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-3">
                  <Inbox class="w-5 h-5 text-slate-400" aria-hidden="true" />
                </div>
                <p class="text-sm font-medium text-slate-500">No ward data yet.</p>
              </div>
            </div>
          </div>
        </article>
      </section>

      <!-- Operational Insights & Aging -->
      <section class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

        <!-- Left Column: Emergency Monitor & Worker Leaderboard -->
        <div class="xl:col-span-8 space-y-5 sm:space-y-6 min-w-0">

          <!-- Emergency Complaint Monitor -->
          <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden min-w-0">
            <div class="h-1 w-full bg-gradient-to-r from-red-500 via-orange-400 to-red-400" aria-hidden="true"></div>
            <div class="px-4 py-4 sm:px-6 sm:py-4 border-b border-red-100/80 bg-red-50/40 flex flex-wrap items-center justify-between gap-2.5">
              <div class="flex items-center gap-2.5 min-w-0">
                <span class="w-9 h-9 rounded-xl bg-red-100/80 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
                  <AlertTriangle class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                </span>
                <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug break-words">
                  Emergency Complaint Monitor
                </h3>
              </div>
              <span class="inline-flex items-center gap-1.5 px-2.5 py-1 bg-red-100/90 text-red-700 ring-1 ring-inset ring-red-600/20 text-[11px] font-bold rounded-full whitespace-nowrap shrink-0 tabular-nums">
                <span
                  v-if="emergencyComplaints.length > 0"
                  class="w-1.5 h-1.5 rounded-full bg-red-500 animate-pulse motion-reduce:animate-none"
                  aria-hidden="true"
                ></span>
                {{ emergencyComplaints.length }} Active
              </span>
            </div>

            <!-- Desktop & Tablet Table -->
            <div class="hidden md:block table-scroll overflow-x-auto">
              <table class="w-full min-w-[560px] text-left text-sm whitespace-nowrap border-collapse">
                <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold uppercase text-[11px] tracking-[0.06em]">
                  <tr>
                    <th scope="col" class="px-5 py-3.5">ID</th>
                    <th scope="col" class="px-5 py-3.5">Category</th>
                    <th scope="col" class="px-5 py-3.5">Area</th>
                    <th scope="col" class="px-5 py-3.5">Assigned Worker</th>
                    <th scope="col" class="px-5 py-3.5 text-right">Time Pending</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 bg-white">
                  <tr
                    v-for="emp in emergencyComplaints"
                    :key="emp.id"
                    class="hover:bg-red-50/25 transition-colors duration-150"
                  >
                    <td class="px-5 py-3.5 align-middle">
                      <span class="inline-flex items-center px-2.5 py-1 rounded-lg bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums">
                        {{ emp.id }}
                      </span>
                    </td>
                    <td class="px-5 py-3.5 font-semibold text-slate-800 align-middle">{{ emp.category }}</td>
                    <td class="px-5 py-3.5 text-slate-600 align-middle">{{ emp.area }}</td>
                    <td class="px-5 py-3.5 align-middle">
                      <span
                        :class="[
                          'inline-flex items-center text-sm',
                          emp.worker ? 'text-slate-700 font-medium' : 'text-slate-400 italic'
                        ]"
                      >
                        {{ emp.worker || 'Unassigned' }}
                      </span>
                    </td>
                    <td class="px-5 py-3.5 text-right align-middle">
                      <span class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20 text-xs font-bold tabular-nums">
                        <Clock class="w-3 h-3 shrink-0" aria-hidden="true" />
                        {{ emp.hoursPending }}h
                      </span>
                    </td>
                  </tr>
                  <tr v-if="emergencyComplaints.length === 0">
                    <td colspan="5" class="px-5 py-10 text-center text-sm font-medium text-slate-500">
                      No active emergencies right now.
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Mobile Cards -->
            <div class="md:hidden divide-y divide-slate-100">
              <div
                v-for="emp in emergencyComplaints"
                :key="emp.id"
                class="p-4 space-y-2.5 hover:bg-red-50/20 transition-colors min-w-0"
              >
                <div class="flex items-start justify-between gap-2 min-w-0">
                  <span class="inline-flex items-center px-2 py-0.5 rounded-lg bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums break-all">
                    {{ emp.id }}
                  </span>
                  <span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20 text-xs font-bold tabular-nums shrink-0">
                    <Clock class="w-3 h-3 shrink-0" aria-hidden="true" />
                    {{ emp.hoursPending }}h
                  </span>
                </div>
                <p class="text-sm font-bold text-slate-900 leading-snug break-words">{{ emp.category }}</p>
                <div class="grid grid-cols-1 gap-1.5 text-xs text-slate-600">
                  <p class="flex items-center gap-1.5 min-w-0">
                    <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="truncate">{{ emp.area }}</span>
                  </p>
                  <p class="flex items-center gap-1.5 min-w-0">
                    <Users class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span :class="['truncate', emp.worker ? 'font-medium text-slate-700' : 'italic text-slate-400']">
                      {{ emp.worker || 'Unassigned' }}
                    </span>
                  </p>
                </div>
              </div>
              <div v-if="emergencyComplaints.length === 0" class="px-4 py-10 text-center text-sm font-medium text-slate-500">
                No active emergencies right now.
              </div>
            </div>
          </article>

          <!-- Worker Leaderboard -->
          <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden min-w-0">
            <div class="px-4 py-4 sm:px-6 sm:py-4 border-b border-slate-100 flex items-center gap-2.5 min-w-0">
              <span class="w-9 h-9 rounded-xl bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0">
                <Award class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
              </span>
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                Worker Leaderboard
              </h3>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 sm:gap-4 p-4 sm:p-5">
              <div
                v-for="(worker, idx) in topWorkers"
                :key="worker.id"
                class="group flex items-center gap-3 sm:gap-3.5 p-3 sm:p-3.5 rounded-xl bg-slate-50/60 hover:bg-white border border-slate-200/75 hover:border-blue-200/90 hover:shadow-md hover:shadow-slate-900/5 transition-all duration-200 min-w-0"
              >
                <div
                  :class="[
                    'w-7 h-7 sm:w-8 sm:h-8 rounded-full font-extrabold flex items-center justify-center text-xs shrink-0 ring-1 ring-inset tabular-nums',
                    rankBadgeClass(idx)
                  ]"
                >
                  #{{ idx + 1 }}
                </div>
                <img
                  :src="workerAvatar(worker)"
                  :alt="worker.name"
                  @error="onAvatarError"
                  class="w-10 h-10 sm:w-11 sm:h-11 rounded-full object-cover bg-slate-100 border border-slate-200 ring-2 ring-white shadow-sm shrink-0"
                />
                <div class="flex-1 min-w-0">
                  <p class="font-bold text-slate-900 group-hover:text-[#1E40AF] text-sm leading-snug truncate transition-colors">
                    {{ worker.name }}
                  </p>
                  <p class="text-xs text-slate-500 mt-0.5 truncate">
                    {{ worker.avgRating ? worker.avgRating + ' ★ avg rating' : 'No ratings yet' }}
                  </p>
                </div>
                <div class="text-right shrink-0 pl-1">
                  <p class="font-extrabold text-[#16A34A] text-base leading-none tabular-nums">
                    {{ worker.completedTasks }}
                  </p>
                  <p class="text-[10px] text-slate-400 font-semibold uppercase tracking-wide mt-1">Tasks</p>
                </div>
              </div>

              <div v-if="topWorkers.length === 0" class="md:col-span-2 py-8 flex flex-col items-center justify-center text-center">
                <div class="w-11 h-11 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-2.5">
                  <Users class="w-5 h-5 text-slate-400" aria-hidden="true" />
                </div>
                <p class="text-sm font-medium text-slate-500">No workers in your department yet.</p>
              </div>
            </div>
          </article>
        </div>

        <!-- Right Column: Open Complaint Aging & Citizen Satisfaction -->
        <div class="xl:col-span-4 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-5 sm:gap-6 min-w-0">

          <!-- Complaint Aging -->
          <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden min-w-0">
            <div class="px-4 py-4 sm:px-5 sm:py-4 border-b border-slate-100 flex items-start gap-2.5 min-w-0">
              <span class="w-9 h-9 rounded-xl bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0 mt-0.5">
                <Clock class="w-4 h-4" aria-hidden="true" />
              </span>
              <div class="min-w-0">
                <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                  Open Complaint Aging
                </h3>
                <p class="text-xs text-slate-500 mt-0.5 leading-relaxed break-words">
                  Snapshot of currently open complaints, right now
                </p>
              </div>
            </div>

            <div class="p-4 sm:p-5 space-y-2.5 sm:space-y-3">
              <div
                v-for="bucket in agingBuckets"
                :key="bucket.key"
                :class="['p-3 rounded-xl border transition-colors', bucket.containerClass]"
              >
                <div class="flex items-center justify-between gap-2 mb-2">
                  <span :class="['text-xs sm:text-sm font-bold leading-snug break-words', bucket.textClass]">
                    {{ bucket.label }}
                  </span>
                  <span :class="['text-sm sm:text-base font-extrabold tabular-nums shrink-0', bucket.textClass]">
                    {{ aging[bucket.key] ?? 0 }}
                  </span>
                </div>
                <div class="h-1.5 w-full rounded-full bg-white/75 overflow-hidden" aria-hidden="true">
                  <div
                    :class="['h-full rounded-full transition-all duration-500 ease-out', bucket.barClass]"
                    :style="{ width: `${agingBarWidth(bucket.key)}%` }"
                  ></div>
                </div>
              </div>
            </div>
          </article>

          <!-- Citizen Satisfaction -->
          <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden flex flex-col min-w-0">
            <div class="px-4 py-4 sm:px-5 sm:py-4 border-b border-slate-100 flex items-center gap-2.5 min-w-0">
              <span class="w-9 h-9 rounded-xl bg-amber-50 text-amber-500 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0">
                <Star class="w-4 h-4 fill-amber-400" aria-hidden="true" />
              </span>
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight leading-snug">
                Citizen Satisfaction
              </h3>
            </div>

            <div class="p-4 sm:p-5 flex-1 flex flex-col items-center justify-center text-center">
              <template v-if="ratingDistribution.total > 0">
                <div class="mt-1 mb-1 flex items-baseline justify-center gap-1">
                  <span class="text-4xl sm:text-5xl font-extrabold text-slate-900 tracking-[-0.03em] tabular-nums">
                    {{ kpis.citizenSatisfaction ?? '—' }}
                  </span>
                  <span class="text-lg sm:text-xl text-slate-400 font-bold">/5</span>
                </div>
                <p class="text-xs sm:text-sm text-slate-500 font-medium mb-5">
                  Based on {{ ratingDistribution.total }} review{{ ratingDistribution.total === 1 ? '' : 's' }}
                </p>

                <div class="w-full space-y-2.5">
                  <div
                    v-for="star in [5, 4, 3, 2, 1]"
                    :key="star"
                    class="flex items-center gap-2.5 text-xs"
                  >
                    <span class="w-9 inline-flex items-center justify-end gap-1 font-semibold text-slate-600 tabular-nums shrink-0">
                      {{ star }}
                      <Star class="w-3 h-3 text-amber-400 fill-amber-400 shrink-0" aria-hidden="true" />
                    </span>
                    <div class="flex-1 h-2 bg-slate-100 rounded-full overflow-hidden">
                      <div
                        class="h-full rounded-full bg-gradient-to-r from-[#16A34A] to-[#22C55E] transition-all duration-500 ease-out"
                        :style="{ width: `${ratingPct(star)}%` }"
                      ></div>
                    </div>
                    <span class="w-9 text-left font-medium text-slate-500 tabular-nums shrink-0">
                      {{ ratingPct(star) }}%
                    </span>
                  </div>
                </div>
              </template>

              <div v-else class="py-8 flex flex-col items-center justify-center text-center">
                <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-3">
                  <Star class="w-5 h-5 text-slate-300" aria-hidden="true" />
                </div>
                <p class="text-sm font-medium text-slate-500">No feedback submitted yet this period.</p>
              </div>
            </div>
          </article>

        </div>
      </section>
    </template>

  </div>
</template>

<script setup>
import { API_ORIGIN } from '@/config/api'
import { ref, reactive, computed, onMounted, onUnmounted, watch, nextTick } from 'vue'
import axios from 'axios'
import Chart from 'chart.js/auto'
import {
  Filter, AlertTriangle, Award, Star, CheckCircle, Clock, Users,
  BarChart3, Layers, ChevronRight, ChevronDown, RotateCcw,
  RefreshCw, AlertCircle, Loader2, Calendar, Tag, MapPin,
  TrendingUp, PieChart, Inbox
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })
const defaultAvatar = 'https://images.unsplash.com/photo-1607746882042-944635dfe10e?w=200&h=200&fit=crop'
const workerAvatar = (w) => w?.profilePhoto ? `${API_ORIGIN}${w.profilePhoto}` : defaultAvatar

const onAvatarError = (event) => {
  if (event.target.src !== defaultAvatar) {
    event.target.onerror = null
    event.target.src = defaultAvatar
  }
}

const isLoading = ref(true)
const loadError = ref('')

const filters = reactive({ date: 'month', category: 'all', ward: 'all' })
const hasActiveFilters = computed(() => (
  filters.date !== 'month' || filters.category !== 'all' || filters.ward !== 'all'
))

const kpis = ref({})
const categoryOptions = ref([])
const wardOptions = ref([])
const trend = ref([])
const categoryBreakdown = ref([])
const categoryPerformance = ref([])
const wardStatus = ref([])
const emergencyComplaints = ref([])
const topWorkers = ref([])
const aging = ref({})
const ratingDistribution = ref({ counts: {}, total: 0 })

const agingBuckets = [
  { key: '0-2', label: '0 - 2 Days', containerClass: 'bg-emerald-50/80 border-emerald-200/70', textClass: 'text-emerald-700', barClass: 'bg-emerald-500' },
  { key: '3-5', label: '3 - 5 Days', containerClass: 'bg-amber-50/80 border-amber-200/70', textClass: 'text-amber-700', barClass: 'bg-amber-500' },
  { key: '6-10', label: '6 - 10 Days', containerClass: 'bg-orange-50/80 border-orange-200/70', textClass: 'text-orange-700', barClass: 'bg-orange-500' },
  { key: '10+', label: '10+ Days (Overdue)', containerClass: 'bg-red-50/80 border-red-200/70', textClass: 'text-red-700', barClass: 'bg-red-500' },
]

const agingTotal = computed(() => (
  (aging.value['0-2'] ?? 0) +
  (aging.value['3-5'] ?? 0) +
  (aging.value['6-10'] ?? 0) +
  (aging.value['10+'] ?? 0)
))

const agingBarWidth = (key) => {
  if (!agingTotal.value) return 0
  return Math.round(((aging.value[key] ?? 0) / agingTotal.value) * 100)
}

const rankBadgeClass = (idx) => {
  if (idx === 0) return 'bg-amber-100 text-amber-800 ring-amber-400/50'
  if (idx === 1) return 'bg-slate-200 text-slate-700 ring-slate-400/40'
  if (idx === 2) return 'bg-orange-100 text-orange-800 ring-orange-400/40'
  return 'bg-slate-100 text-slate-500 ring-slate-200'
}

const ratingPct = (star) => {
  if (!ratingDistribution.value.total) return 0
  return Math.round(((ratingDistribution.value.counts[star] || 0) / ratingDistribution.value.total) * 100)
}

const kpiCards = computed(() => [
  { title: 'Total Complaints', value: kpis.value.totalComplaints ?? '—', icon: Layers, iconBg: 'bg-blue-50', iconColor: 'text-[#2563EB]', desc: 'In selected period' },
  { title: 'Active Workers', value: kpis.value.activeWorkers ?? '—', icon: Users, iconBg: 'bg-indigo-50', iconColor: 'text-indigo-600', desc: 'Currently deployed' },
  { title: 'Resolution Rate', value: kpis.value.resolutionRate != null ? kpis.value.resolutionRate + '%' : '—', icon: CheckCircle, iconBg: 'bg-teal-50', iconColor: 'text-teal-600', desc: 'Resolved / total' },
  { title: 'Citizen Satisfaction', value: kpis.value.citizenSatisfaction != null ? kpis.value.citizenSatisfaction + '/5' : '—', icon: Star, iconBg: 'bg-amber-50', iconColor: 'text-amber-500', desc: 'Based on feedback' },
])

const resetFilters = () => {
  filters.date = 'month'
  filters.category = 'all'
  filters.ward = 'all'
}

const trendChartRef = ref(null)
const categoryChartRef = ref(null)
const categoryPerfChartRef = ref(null)
const wardChartRef = ref(null)
let trendChart, categoryChart, categoryPerfChart, wardChart
let latestRequestId = 0

const chartFont = { family: "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" }

const tooltipDefaults = {
  backgroundColor: '#0F172A',
  titleColor: '#F8FAFC',
  bodyColor: '#E2E8F0',
  borderColor: 'rgba(148, 163, 184, 0.2)',
  borderWidth: 1,
  padding: 10,
  cornerRadius: 10,
  boxPadding: 5,
  usePointStyle: true,
  titleFont: { ...chartFont, size: 12, weight: '700' },
  bodyFont: { ...chartFont, size: 12, weight: '500' },
}

const legendDefaults = {
  position: 'bottom',
  labels: {
    usePointStyle: true,
    pointStyle: 'circle',
    boxWidth: 8,
    boxHeight: 8,
    padding: 16,
    color: '#475569',
    font: { ...chartFont, size: 12, weight: '500' },
  },
}

const destroyCharts = () => {
  [trendChart, categoryChart, categoryPerfChart, wardChart].forEach(c => c?.destroy())
  trendChart = categoryChart = categoryPerfChart = wardChart = null
}

const renderCharts = () => {
  destroyCharts()

  if (trendChartRef.value && trend.value.length) {
    trendChart = new Chart(trendChartRef.value, {
      type: 'line',
      data: {
        labels: trend.value.map(t => t.date.slice(5)),
        datasets: [
          {
            label: 'Received',
            data: trend.value.map(t => t.received),
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37,99,235,0.09)',
            borderWidth: 2.5,
            pointRadius: 2.5,
            pointHoverRadius: 5,
            pointBackgroundColor: '#2563EB',
            pointBorderColor: '#FFFFFF',
            pointBorderWidth: 1.5,
            fill: true,
            tension: 0.38
          },
          {
            label: 'Resolved',
            data: trend.value.map(t => t.resolved),
            borderColor: '#22C55E',
            backgroundColor: 'transparent',
            borderWidth: 2.5,
            borderDash: [5, 5],
            pointRadius: 2.5,
            pointHoverRadius: 5,
            pointBackgroundColor: '#22C55E',
            pointBorderColor: '#FFFFFF',
            pointBorderWidth: 1.5,
            tension: 0.38
          },
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: legendDefaults,
          tooltip: tooltipDefaults,
        },
        scales: {
          y: {
            beginAtZero: true,
            ticks: { precision: 0, color: '#64748B', font: { ...chartFont, size: 11 } },
            grid: { color: '#F1F5F9' },
            border: { display: false },
          },
          x: {
            ticks: { color: '#64748B', maxRotation: 0, autoSkipPadding: 14, font: { ...chartFont, size: 11 } },
            grid: { display: false },
            border: { display: false },
          }
        }
      }
    })
  }

  if (categoryChartRef.value && categoryBreakdown.value.length) {
    categoryChart = new Chart(categoryChartRef.value, {
      type: 'doughnut',
      data: {
        labels: categoryBreakdown.value.map(c => c.category),
        datasets: [{
          data: categoryBreakdown.value.map(c => c.count),
          backgroundColor: ['#2563EB', '#F59E0B', '#22C55E', '#8B5CF6', '#EC4899', '#06B6D4', '#cbd5e1'],
          borderColor: '#FFFFFF',
          borderWidth: 2,
          hoverOffset: 6,
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '70%',
        plugins: {
          legend: legendDefaults,
          tooltip: tooltipDefaults,
        }
      }
    })
  }

  if (categoryPerfChartRef.value && categoryPerformance.value.length) {
    categoryPerfChart = new Chart(categoryPerfChartRef.value, {
      type: 'bar',
      data: {
        labels: categoryPerformance.value.map(c => c.category),
        datasets: [{
          label: 'Resolution Rate (%)',
          data: categoryPerformance.value.map(c => c.resolutionRate),
          backgroundColor: '#2563EB',
          hoverBackgroundColor: '#1E40AF',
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
            ...tooltipDefaults,
            callbacks: {
              label: (ctx) => `${ctx.dataset.label}: ${ctx.parsed.x}%`
            }
          },
        },
        scales: {
          x: {
            beginAtZero: true,
            max: 100,
            ticks: {
              color: '#64748B',
              font: { ...chartFont, size: 11 },
              callback: (v) => `${v}%`
            },
            grid: { color: '#F1F5F9' },
            border: { display: false },
          },
          y: {
            ticks: { color: '#334155', font: { ...chartFont, size: 12, weight: '500' } },
            grid: { display: false },
            border: { display: false },
          }
        }
      }
    })
  }

  if (wardChartRef.value && wardStatus.value.length) {
    wardChart = new Chart(wardChartRef.value, {
      type: 'bar',
      data: {
        labels: wardStatus.value.map(w => w.ward),
        datasets: [
          { label: 'Resolved', data: wardStatus.value.map(w => w.Resolved), backgroundColor: '#22C55E', borderRadius: 4, maxBarThickness: 44 },
          { label: 'In Progress', data: wardStatus.value.map(w => w['In Progress']), backgroundColor: '#F59E0B', borderRadius: 4, maxBarThickness: 44 },
          { label: 'Pending', data: wardStatus.value.map(w => w.Pending), backgroundColor: '#EF4444', borderRadius: 4, maxBarThickness: 44 },
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: legendDefaults,
          tooltip: tooltipDefaults,
        },
        scales: {
          x: {
            stacked: true,
            ticks: { color: '#475569', maxRotation: 30, autoSkipPadding: 8, font: { ...chartFont, size: 11 } },
            grid: { display: false },
            border: { display: false },
          },
          y: {
            stacked: true,
            beginAtZero: true,
            ticks: { precision: 0, color: '#64748B', font: { ...chartFont, size: 11 } },
            grid: { color: '#F1F5F9' },
            border: { display: false },
          }
        }
      }
    })
  }
}

const fetchAnalytics = async () => {
  const requestId = ++latestRequestId
  destroyCharts()
  isLoading.value = true
  loadError.value = ''

  try {
    const { data } = await axios.get(`${API_BASE}/analytics`, {
      ...authHeaders(),
      params: { date: filters.date, category: filters.category, ward: filters.ward }
    })
    if (requestId !== latestRequestId) return

    kpis.value = data.kpis
    categoryOptions.value = data.categoryOptions
    wardOptions.value = data.wardOptions
    trend.value = data.trend
    categoryBreakdown.value = data.categoryBreakdown
    categoryPerformance.value = data.categoryPerformance
    wardStatus.value = data.wardStatus
    emergencyComplaints.value = data.emergencyComplaints
    topWorkers.value = data.topWorkers
    aging.value = data.aging
    ratingDistribution.value = data.ratingDistribution
  } catch (err) {
    if (requestId !== latestRequestId) return
    loadError.value = err.response?.data?.message || 'Failed to load analytics.'
  } finally {
    if (requestId === latestRequestId) {
      isLoading.value = false
    }
  }

  if (requestId === latestRequestId) {
    await nextTick()
    renderCharts()
  }
}

watch(() => [filters.date, filters.category, filters.ward], fetchAnalytics)

onMounted(fetchAnalytics)
onUnmounted(destroyCharts)
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Single-column KPI cards on very small phones (320px) for clean legibility */
@media (max-width: 349px) {
  .kpi-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}

.table-scroll {
  scrollbar-width: thin;
  scrollbar-color: rgba(148, 163, 184, 0.5) transparent;
}

.table-scroll::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

.table-scroll::-webkit-scrollbar-track {
  background: transparent;
}

.table-scroll::-webkit-scrollbar-thumb {
  background-color: rgba(148, 163, 184, 0.5);
  border-radius: 9999px;
}

.table-scroll::-webkit-scrollbar-thumb:hover {
  background-color: rgba(100, 116, 139, 0.7);
}
</style>