<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Dashboard Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <div class="max-w-[1400px] mx-auto">
        <!-- Header & Breadcrumbs -->
        <header class="mb-6 sm:mb-7 flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div class="min-w-0">
            <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
              <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
              <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
              <span class="text-slate-900 font-semibold">System Analytics</span>
            </nav>
            <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
              Platform Analytics
            </h1>
            <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
              Monitor platform performance, complaint trends, department productivity, and overall system health.
            </p>
          </div>

          <div class="flex flex-col items-start md:items-end gap-1.5 self-start md:self-auto max-w-full sm:shrink-0">
            <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 max-w-full">
              <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
                <Calendar class="w-3.5 h-3.5" aria-hidden="true" />
              </div>
              <span class="text-xs sm:text-sm font-medium text-slate-700 leading-snug tabular-nums">{{ currentDate }}</span>
            </div>
            <span class="text-[11px] text-slate-400 font-medium px-1">Last Updated: Just now</span>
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
            @click="fetchAnalytics"
            class="self-start sm:self-auto inline-flex items-center gap-1.5 px-3.5 py-2 min-h-[36px] bg-white border border-red-200/90 text-red-700 hover:bg-red-100/70 rounded-xl text-xs sm:text-sm font-semibold transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
          >
            <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Retry</span>
          </button>
        </div>

        <!-- Loading -->
        <div
          v-if="isLoading"
          class="mb-8 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-20 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
        >
          <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
          <p class="text-sm font-medium">Loading analytics…</p>
        </div>

        <template v-else-if="analytics">
          <!-- Analytics Filter Panel -->
          <section class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-5 sm:mb-6">
            <div class="flex flex-col min-[1360px]:flex-row min-[1360px]:items-center justify-between gap-3.5 sm:gap-4">
              <div class="flex items-center gap-2.5 text-slate-900 font-bold text-xs sm:text-sm uppercase tracking-wider shrink-0">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Filter class="w-4 h-4" aria-hidden="true" />
                </div>
                <span>Global Filters</span>
              </div>

              <div class="flex-1 grid grid-cols-1 min-[440px]:grid-cols-2 lg:grid-cols-4 min-[1360px]:flex min-[1360px]:flex-nowrap gap-2.5 sm:gap-3 w-full min-w-0">
                <select
                  aria-label="Time range"
                  class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all w-full min-[1360px]:w-auto cursor-pointer"
                >
                  <option>Last 30 Days</option>
                  <option>This Quarter</option>
                  <option>Year to Date</option>
                </select>
                <select
                  aria-label="Department"
                  class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all w-full min-[1360px]:w-auto cursor-pointer"
                >
                  <option>All Departments</option>
                  <option>Garbage Management</option>
                  <option>Road Maintenance</option>
                </select>
                <select
                  aria-label="Category"
                  class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all w-full min-[1360px]:w-auto cursor-pointer"
                >
                  <option>All Categories</option>
                  <option>Infrastructure</option>
                  <option>Utilities</option>
                </select>
                <select
                  aria-label="Status"
                  class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all w-full min-[1360px]:w-auto cursor-pointer"
                >
                  <option>All Statuses</option>
                  <option>Pending</option>
                  <option>Resolved</option>
                </select>
              </div>

              <div class="flex flex-col min-[340px]:flex-row gap-2.5 shrink-0 w-full min-[1360px]:w-auto">
                <button
                  type="button"
                  class="flex-1 min-[1360px]:flex-none px-5 py-2.5 min-h-[42px] bg-[#2563EB] text-white text-sm font-semibold rounded-xl hover:bg-[#1E40AF] transition-colors shadow-sm whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                >
                  Apply
                </button>
                <button
                  type="button"
                  class="flex-1 min-[1360px]:flex-none px-5 py-2.5 min-h-[42px] bg-white text-slate-700 text-sm font-semibold border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                >
                  Reset
                </button>
              </div>
            </div>
          </section>

          <!-- Top KPI Cards -->
          <section class="grid grid-cols-2 sm:grid-cols-4 min-[1360px]:grid-cols-8 gap-3 sm:gap-3.5 mb-5 sm:mb-6" aria-label="Key performance indicators">
            <div
              v-for="kpi in kpis"
              :key="kpi.key"
              class="bg-white p-3.5 sm:p-4 min-[1360px]:p-3.5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col group hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 min-w-0"
            >
              <div class="flex flex-wrap justify-between items-start gap-1.5 mb-2.5">
                <div :class="['w-8 h-8 rounded-lg flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200', kpi.colorClass]">
                  <component :is="kpi.icon" class="w-4 h-4" :class="kpi.textClass" aria-hidden="true" />
                </div>
                <span
                  v-if="kpi.hasTrend"
                  :class="[
                    'text-[10px] font-semibold px-1.5 py-0.5 rounded-full inline-flex items-center gap-0.5 tabular-nums shrink-0',
                    kpi.trend >= 0
                      ? 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20'
                      : 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20'
                  ]"
                >
                  <TrendingUp v-if="kpi.trend >= 0" class="w-3 h-3 shrink-0" aria-hidden="true" />
                  <TrendingDown v-else class="w-3 h-3 shrink-0" aria-hidden="true" />
                  {{ Math.abs(kpi.trend) }}%
                </span>
              </div>
              <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight leading-none tabular-nums mb-1.5">
                {{ kpi.value }}
              </h3>
              <span class="text-[10px] text-slate-500 font-semibold uppercase tracking-wide leading-snug break-words">
                {{ kpi.label }}
              </span>
            </div>
          </section>

          <!-- Quick Actions & Insights Split -->
          <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Quick Insights -->
            <section class="md:order-1 xl:order-none xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                  <Activity class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Platform Insights</h2>
              </div>
              <div class="flex-1 space-y-2.5">
                <div
                  v-for="(insight, index) in insights"
                  :key="index"
                  class="p-3 bg-slate-50/75 hover:bg-slate-50 rounded-xl border border-slate-200/70 flex justify-between items-center gap-3 transition-colors min-w-0"
                >
                  <div class="min-w-0">
                    <p class="text-[10px] font-semibold text-slate-500 uppercase tracking-wider leading-snug">
                      {{ insight.label }}
                    </p>
                    <p class="font-bold text-[#2563EB] text-xs sm:text-sm mt-0.5 leading-snug break-words tabular-nums">
                      {{ insight.value }}
                    </p>
                  </div>
                  <div class="w-8 h-8 rounded-lg bg-white border border-slate-200/80 text-slate-400 flex items-center justify-center shrink-0">
                    <component :is="insight.icon" class="w-4 h-4" aria-hidden="true" />
                  </div>
                </div>
              </div>
            </section>

            <!-- Emergency Analytics & Announcements -->
            <section class="md:col-span-2 md:order-3 xl:order-none xl:col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-5 sm:gap-6 min-w-0">
              <!-- Emergency Handling -->
              <div class="bg-gradient-to-br from-red-50/95 via-red-50/50 to-white p-5 sm:p-6 rounded-2xl border border-red-200/80 shadow-[0_1px_2px_rgba(220,38,38,0.05)] flex flex-col min-w-0">
                <div class="flex items-center gap-2.5 mb-4">
                  <div class="w-8 h-8 rounded-lg bg-red-100 text-red-600 ring-1 ring-inset ring-red-600/20 flex items-center justify-center shrink-0">
                    <AlertTriangle class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h2 class="text-xs sm:text-sm font-bold text-red-700 uppercase tracking-wider">Emergency Handling</h2>
                </div>

                <div class="grid grid-cols-2 gap-3 mb-4 flex-1">
                  <div class="p-3 bg-white/85 rounded-xl border border-red-100 min-w-0">
                    <p class="text-[11px] text-red-600/90 font-semibold leading-snug">Total Emergencies</p>
                    <p class="text-2xl font-bold text-red-700 tabular-nums mt-1 leading-none">{{ emergency.total }}</p>
                  </div>
                  <div class="p-3 bg-white/85 rounded-xl border border-red-100 min-w-0">
                    <p class="text-[11px] text-red-600/90 font-semibold leading-snug">Avg Response</p>
                    <p class="text-2xl font-bold text-red-700 tabular-nums mt-1 leading-none">{{ emergency.avg_response_minutes }}m</p>
                  </div>
                  <div class="p-3 bg-emerald-50/80 rounded-xl border border-emerald-200/70 min-w-0">
                    <p class="text-[11px] text-emerald-700 font-semibold leading-snug">Resolved</p>
                    <p class="text-lg font-bold text-emerald-700 tabular-nums mt-1 leading-none">{{ emergency.resolved }}</p>
                  </div>
                  <div class="p-3 bg-white/85 rounded-xl border border-red-100 min-w-0">
                    <p class="text-[11px] text-red-600/90 font-semibold leading-snug">Pending</p>
                    <p class="text-lg font-bold text-red-700 tabular-nums mt-1 leading-none">{{ emergency.pending }}</p>
                  </div>
                </div>

                <div class="pt-3 border-t border-red-200/60">
                  <p class="text-xs text-red-700 font-medium break-words">
                    Most Impacted:
                    <strong class="font-bold text-red-800">{{ emergency.most_impacted_ward ? `Ward ${emergency.most_impacted_ward}` : 'None recorded' }}</strong>
                  </p>
                </div>
              </div>

              <!-- Announcements Reach -->
              <div class="bg-gradient-to-br from-[#1E40AF] via-[#2563EB] to-[#3B82F6] p-5 sm:p-6 rounded-2xl shadow-sm text-white relative overflow-hidden flex flex-col min-w-0">
                <div class="absolute inset-0 banner-pattern opacity-15 pointer-events-none" aria-hidden="true"></div>
                <div class="absolute -right-6 -top-6 opacity-10 pointer-events-none select-none" aria-hidden="true">
                  <Bell class="w-36 h-36" />
                </div>

                <div class="relative z-10 flex items-center gap-2.5 mb-5">
                  <div class="w-8 h-8 rounded-lg bg-white/15 ring-1 ring-inset ring-white/25 flex items-center justify-center shrink-0">
                    <Bell class="w-4 h-4 text-white" aria-hidden="true" />
                  </div>
                  <h2 class="text-xs sm:text-sm font-bold text-blue-50 uppercase tracking-wider">Announcements Reach</h2>
                </div>

                <div class="grid grid-cols-2 gap-3 relative z-10 my-auto">
                  <div class="p-3.5 bg-white/10 backdrop-blur-sm border border-white/15 rounded-xl min-w-0">
                    <p class="text-[11px] text-blue-100 font-medium leading-snug">Published</p>
                    <p class="text-2xl sm:text-3xl font-bold text-white tabular-nums mt-1.5 leading-none">{{ announcementsReach.published_count }}</p>
                  </div>
                  <div class="p-3.5 bg-white/10 backdrop-blur-sm border border-white/15 rounded-xl min-w-0">
                    <p class="text-[11px] text-blue-100 font-medium leading-snug">Total Views</p>
                    <p class="text-2xl sm:text-3xl font-bold text-white tabular-nums mt-1.5 leading-none">{{ announcementsReach.total_views }}</p>
                  </div>
                </div>
              </div>
            </section>

            <!-- Quick Actions Grid -->
            <section class="md:order-2 xl:order-none xl:col-span-1 bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col justify-center gap-3 min-w-0">
              <button
                type="button"
                class="flex items-center gap-3 p-3.5 w-full bg-slate-50/75 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/50 active:scale-[0.99] rounded-xl text-left transition-all group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 text-slate-500 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white flex items-center justify-center shrink-0 transition-colors">
                  <Download class="w-4 h-4" aria-hidden="true" />
                </span>
                <div class="min-w-0">
                  <p class="text-sm font-semibold text-slate-900 group-hover:text-[#2563EB] transition-colors leading-snug">Export Master Report</p>
                  <p class="text-[11px] text-slate-500 mt-0.5 leading-snug">Download complete PDF</p>
                </div>
              </button>

              <button
                type="button"
                @click="exportDepartmentCsv"
                class="flex items-center gap-3 p-3.5 w-full bg-slate-50/75 border border-slate-200/70 hover:border-emerald-500/40 hover:bg-emerald-50/50 active:scale-[0.99] rounded-xl text-left transition-all group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
              >
                <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 text-slate-500 group-hover:bg-emerald-600 group-hover:border-emerald-600 group-hover:text-white flex items-center justify-center shrink-0 transition-colors">
                  <FileSpreadsheet class="w-4 h-4" aria-hidden="true" />
                </span>
                <div class="min-w-0">
                  <p class="text-sm font-semibold text-slate-900 group-hover:text-emerald-700 transition-colors leading-snug">Generate CSV</p>
                  <p class="text-[11px] text-slate-500 mt-0.5 leading-snug">Department analytics table</p>
                </div>
              </button>

              <button
                type="button"
                class="flex items-center gap-3 p-3.5 w-full bg-slate-50/75 border border-slate-200/70 hover:border-amber-500/40 hover:bg-amber-50/50 active:scale-[0.99] rounded-xl text-left transition-all group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
              >
                <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 text-slate-500 group-hover:bg-amber-500 group-hover:border-amber-500 group-hover:text-white flex items-center justify-center shrink-0 transition-colors">
                  <FileText class="w-4 h-4" aria-hidden="true" />
                </span>
                <div class="min-w-0">
                  <p class="text-sm font-semibold text-slate-900 group-hover:text-amber-700 transition-colors leading-snug">Dept Performance</p>
                  <p class="text-[11px] text-slate-500 mt-0.5 leading-snug">View standalone reports</p>
                </div>
              </button>
            </section>
          </div>

          <!-- Charts Grid 1: Line & Bar -->
          <section class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <LineChart class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Platform Growth Trends</h2>
              </div>
              <div class="relative h-64 sm:h-72 w-full min-w-0">
                <canvas ref="growthChartRef"></canvas>
              </div>
            </div>

            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <BarChart3 class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Complaints by Department</h2>
              </div>
              <div class="relative h-64 sm:h-72 w-full min-w-0">
                <canvas ref="deptBarChartRef"></canvas>
              </div>
            </div>
          </section>

          <!-- Charts Grid 2: Pie, Doughnut, Radar -->
          <section class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <PieChart class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Category</h2>
              </div>
              <div class="relative h-64 w-full min-w-0 flex justify-center">
                <canvas ref="categoryPieChartRef"></canvas>
              </div>
            </div>

            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                  <PieChart class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Status</h2>
              </div>
              <div class="relative h-64 w-full min-w-0 flex justify-center">
                <canvas ref="statusDoughnutChartRef"></canvas>
              </div>
            </div>

            <div class="md:col-span-2 xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0">
                  <Activity class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Dept Distribution</h2>
              </div>
              <div class="relative h-64 w-full min-w-0 flex justify-center">
                <canvas ref="radarChartRef"></canvas>
              </div>
            </div>
          </section>

          <!-- Department Performance Table -->
          <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden mb-5 sm:mb-6 min-w-0">
            <div class="px-4 sm:px-5 py-4 border-b border-slate-100 flex justify-between items-center gap-3 bg-slate-50/70">
              <div class="flex items-center gap-2.5 min-w-0">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Building2 class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider truncate">Department Analytics</h2>
              </div>
              <button
                type="button"
                @click="exportDepartmentCsv"
                class="text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline shrink-0 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
              >
                Export Table
              </button>
            </div>

            <!-- Tablet & Desktop Table -->
            <div class="hidden md:block overflow-x-auto custom-scrollbar">
              <table class="w-full text-left border-collapse min-w-[760px]">
                <thead>
                  <tr class="bg-slate-50/50 text-slate-500 text-[11px] uppercase tracking-wider font-semibold border-b border-slate-200/80">
                    <th class="px-5 py-3.5 whitespace-nowrap">Department</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Total Managed</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Resolved / Pend.</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Avg Time</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Rating</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Score</th>
                    <th class="px-5 py-3.5 whitespace-nowrap text-right">Action</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-sm">
                  <tr v-for="dept in departmentAnalytics" :key="dept.name" class="hover:bg-slate-50/80 transition-colors">
                    <td class="px-5 py-3.5 font-semibold text-slate-900 whitespace-nowrap">{{ dept.name }}</td>
                    <td class="px-4 py-3.5 text-center font-semibold text-slate-700 tabular-nums whitespace-nowrap">{{ dept.total }}</td>
                    <td class="px-4 py-3.5 text-center tabular-nums whitespace-nowrap">
                      <span class="text-emerald-600 font-semibold">{{ dept.resolved }}</span>
                      <span class="text-slate-300 mx-1">/</span>
                      <span class="text-red-600 font-semibold">{{ dept.pending }}</span>
                    </td>
                    <td class="px-4 py-3.5 text-center text-slate-600 font-medium tabular-nums whitespace-nowrap">{{ dept.avg_time_hours }}h</td>
                    <td class="px-4 py-3.5 text-center font-semibold text-slate-900 tabular-nums whitespace-nowrap">{{ dept.rating ?? '—' }}</td>
                    <td class="px-4 py-3.5 text-center whitespace-nowrap">
                      <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold tabular-nums', getScoreBg(dept.score)]">
                        {{ dept.score }}%
                      </span>
                    </td>
                    <td class="px-5 py-3.5 text-right whitespace-nowrap">
                      <button
                        type="button"
                        class="text-[#2563EB] font-semibold text-xs hover:text-[#1E40AF] hover:underline px-2 py-1 rounded-lg hover:bg-blue-50 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                      >
                        View
                      </button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Mobile Card List -->
            <div class="md:hidden divide-y divide-slate-100">
              <article v-for="dept in departmentAnalytics" :key="dept.name" class="p-4 space-y-3 min-w-0">
                <div class="flex items-start justify-between gap-2.5">
                  <h3 class="font-semibold text-sm text-slate-900 leading-snug break-words">{{ dept.name }}</h3>
                  <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-bold tabular-nums shrink-0', getScoreBg(dept.score)]">
                    {{ dept.score }}%
                  </span>
                </div>

                <div class="grid grid-cols-2 gap-2.5 text-xs">
                  <div class="p-2.5 bg-slate-50/80 border border-slate-200/70 rounded-xl">
                    <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Total Managed</p>
                    <p class="font-bold text-slate-900 tabular-nums">{{ dept.total }}</p>
                  </div>
                  <div class="p-2.5 bg-slate-50/80 border border-slate-200/70 rounded-xl">
                    <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Resolved / Pend.</p>
                    <p class="font-semibold tabular-nums">
                      <span class="text-emerald-600">{{ dept.resolved }}</span>
                      <span class="text-slate-300 mx-0.5">/</span>
                      <span class="text-red-600">{{ dept.pending }}</span>
                    </p>
                  </div>
                  <div class="p-2.5 bg-slate-50/80 border border-slate-200/70 rounded-xl">
                    <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Avg Time</p>
                    <p class="font-semibold text-slate-800 tabular-nums">{{ dept.avg_time_hours }}h</p>
                  </div>
                  <div class="p-2.5 bg-slate-50/80 border border-slate-200/70 rounded-xl">
                    <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Rating</p>
                    <p class="font-semibold text-slate-900 tabular-nums">{{ dept.rating ?? '—' }}</p>
                  </div>
                </div>

                <div class="flex justify-end">
                  <button
                    type="button"
                    class="px-3.5 py-2 min-h-[36px] bg-blue-50/80 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 rounded-xl text-xs font-semibold hover:bg-blue-100/80 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    View
                  </button>
                </div>
              </article>
            </div>
          </section>

          <!-- Top Performers (Officers & Workers) -->
          <section class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Officers -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <UserCog class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Top 5 Officers</h2>
              </div>
              <div class="space-y-2.5 sm:space-y-3">
                <div
                  v-for="officer in topOfficers"
                  :key="officer.name"
                  class="flex items-center justify-between gap-3 p-3 sm:p-3.5 border border-slate-200/70 rounded-xl bg-slate-50/60 hover:bg-white hover:border-slate-300/90 hover:shadow-sm transition-all min-w-0"
                >
                  <div class="flex items-center gap-3 min-w-0">
                    <div class="w-10 h-10 rounded-full bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center font-bold text-sm shrink-0">
                      {{ officer.name.charAt(0) }}
                    </div>
                    <div class="min-w-0">
                      <p class="font-semibold text-slate-900 text-sm truncate">{{ officer.name }}</p>
                      <p class="text-[11px] text-slate-500 font-medium uppercase tracking-wide truncate mt-0.5">{{ officer.dept }}</p>
                    </div>
                  </div>
                  <div class="text-right shrink-0 tabular-nums">
                    <p class="font-bold text-[#2563EB] text-sm">{{ officer.score }}%</p>
                    <p class="text-[11px] text-slate-500 font-medium whitespace-nowrap mt-0.5">{{ officer.managed }} Cmp • {{ officer.rating ?? '—' }}/5</p>
                  </div>
                </div>
              </div>
            </div>

            <!-- Workers -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                  <Users class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Top 5 Workers</h2>
              </div>
              <div class="space-y-2.5 sm:space-y-3">
                <div
                  v-for="worker in topWorkers"
                  :key="worker.name"
                  class="flex items-center justify-between gap-3 p-3 sm:p-3.5 border border-slate-200/70 rounded-xl bg-slate-50/60 hover:bg-white hover:border-slate-300/90 hover:shadow-sm transition-all min-w-0"
                >
                  <div class="flex items-center gap-3 min-w-0">
                    <div class="w-10 h-10 rounded-full bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center font-bold text-sm shrink-0">
                      {{ worker.name.charAt(0) }}
                    </div>
                    <div class="min-w-0">
                      <p class="font-semibold text-slate-900 text-sm truncate">{{ worker.name }}</p>
                      <p class="text-[11px] text-slate-500 font-medium uppercase tracking-wide truncate mt-0.5">{{ worker.dept }}</p>
                    </div>
                  </div>
                  <div class="text-right shrink-0 tabular-nums">
                    <p class="font-bold text-emerald-600 text-sm">{{ worker.completion_rate }}%</p>
                    <p class="text-[11px] text-slate-500 font-medium whitespace-nowrap mt-0.5">{{ worker.tasks }} Tasks • {{ worker.avg_time_hours }}h Avg</p>
                  </div>
                </div>
              </div>
            </div>
          </section>

          <!-- Miscellaneous Row: Gauge, Horizontal Bar, Heatmap Placeholder -->
          <section class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Citizen Satisfaction -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col items-center min-w-0">
              <div class="flex items-center gap-2.5 w-full mb-4">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Gauge class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Citizen Satisfaction</h2>
              </div>
              <div class="relative w-full h-44 min-w-0 mt-auto">
                <canvas ref="gaugeChartRef"></canvas>
                <div class="absolute inset-0 flex flex-col items-center justify-end pb-3 pointer-events-none">
                  <span class="text-3xl font-bold text-slate-900 tracking-tight tabular-nums leading-none">{{ satisfactionPct }}%</span>
                  <span class="text-xs text-slate-500 font-medium mt-1">Overall Positive</span>
                </div>
              </div>
              <div class="flex justify-between w-full mt-4 pt-3 border-t border-slate-100 text-[11px] font-semibold text-slate-500 uppercase tracking-wider tabular-nums">
                <span>0%</span>
                <span class="text-emerald-600">Target: 95%</span>
                <span>100%</span>
              </div>
            </div>

            <!-- Avg Resolution Time -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                  <Clock class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Avg Resolution Time</h2>
              </div>
              <div class="relative h-52 w-full min-w-0 my-auto">
                <canvas ref="horizontalBarChartRef"></canvas>
              </div>
            </div>

            <!-- Complaint Density Map -->
            <div class="md:col-span-2 xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
                  <MapPinned class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Complaint Density Map</h2>
              </div>
              <div class="flex-1 min-h-[210px] bg-slate-100/90 rounded-xl border border-slate-200/80 flex flex-col items-center justify-center relative overflow-hidden">
                <!-- Dummy SVG Map Placeholder -->
                <svg class="w-full h-full text-slate-300 absolute inset-0 opacity-60" fill="currentColor" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
                  <path d="M10,20 Q30,10 50,30 T90,20 L90,80 Q70,90 50,70 T10,80 Z" />
                  <circle cx="30" cy="40" r="15" fill="#EF4444" opacity="0.28" />
                  <circle cx="30" cy="40" r="5" fill="#EF4444" opacity="0.8" />
                  <circle cx="70" cy="60" r="20" fill="#F59E0B" opacity="0.22" />
                  <circle cx="70" cy="60" r="8" fill="#F59E0B" opacity="0.7" />
                </svg>
                <div class="relative z-10 bg-white/95 backdrop-blur-sm px-3.5 py-2 rounded-xl border border-slate-200/80 shadow-sm">
                  <span class="text-xs font-semibold text-slate-700">Map Integration Pending</span>
                </div>
              </div>
            </div>
          </section>

          <!-- Bottom Grid: Timeline, Export -->
          <!-- System Health & Recent Reports were dropped here — there's no
               infra-monitoring or stored-report data source in this schema
               (see the note on dashboard()'s alerts: no fake infra metrics). -->
          <section class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-2">
            <!-- Recent Platform Activity -->
            <div class="xl:col-span-2 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col max-h-[400px] xl:h-[360px] overflow-hidden min-w-0">
              <div class="px-4 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/70 flex items-center gap-2.5 shrink-0">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Activity class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Platform Activity</h2>
              </div>

              <div v-if="!activityTimeline.length" class="flex-1 flex items-center justify-center py-12 px-6 text-sm text-slate-400 font-medium">
                No recent activity.
              </div>
              <div v-else class="flex-1 overflow-y-auto custom-scrollbar p-4 sm:p-6">
                <div class="relative border-l-2 border-slate-200/80 ml-2 space-y-5 py-1">
                  <div v-for="act in activityTimeline" :key="act.id" class="relative pl-5 min-w-0">
                    <span class="absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 border-[#2563EB] ring-4 ring-white"></span>
                    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-baseline gap-0.5 sm:gap-3 mb-0.5">
                      <h4 class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ act.title }}</h4>
                      <span class="text-[11px] text-slate-400 font-medium whitespace-nowrap shrink-0 tabular-nums">{{ timeAgo(act.created_at) }}</span>
                    </div>
                    <p class="text-xs sm:text-sm text-slate-500 leading-relaxed break-words">{{ act.description }}</p>
                    <p class="text-xs text-[#2563EB] font-semibold mt-1 break-words">User: {{ act.user }}</p>
                  </div>
                </div>
              </div>
            </div>

            <!-- Export -->
            <div class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col xl:h-[360px] justify-center gap-4 min-w-0">
              <div class="flex items-center gap-2.5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <FileSpreadsheet class="w-4 h-4" aria-hidden="true" />
                </div>
                <h2 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Export</h2>
              </div>
              <button
                type="button"
                @click="exportDepartmentCsv"
                class="flex items-center gap-3.5 p-4 w-full bg-slate-50/75 border border-slate-200/70 hover:border-emerald-500/40 hover:bg-emerald-50/50 active:scale-[0.99] rounded-xl text-left transition-all group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
              >
                <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 text-slate-500 group-hover:bg-emerald-600 group-hover:border-emerald-600 group-hover:text-white flex items-center justify-center shrink-0 transition-colors">
                  <FileSpreadsheet class="w-5 h-5" aria-hidden="true" />
                </span>
                <div class="min-w-0">
                  <p class="text-sm font-semibold text-slate-900 group-hover:text-emerald-700 transition-colors leading-snug">Department Analytics CSV</p>
                  <p class="text-xs text-slate-500 mt-0.5 leading-snug">Generated from the current data on this page</p>
                </div>
              </button>
            </div>
          </section>
        </template>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, nextTick } from 'vue';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  BarChart3, PieChart, LineChart, TrendingUp, TrendingDown, Gauge,
  Building2, Users, UserCog, ClipboardList,
  ShieldCheck, Clock, Award, Activity, Bell, Calendar, Download,
  FileSpreadsheet, FileText, MapPinned, Filter, AlertTriangle,
  ChevronRight, RotateCcw
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

// View State
const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
const isLoading = ref(true);
const errorMessage = ref('');
const analytics = ref(null);

// --- KPI display config (icons/colors stay client-side; values come from the API) ---
const KPI_META = {
  total_complaints:     { label: 'Total Complaints', icon: ClipboardList, colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  open_complaints:      { label: 'Open Complaints',  icon: Clock,         colorClass: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         textClass: 'text-red-600' },
  resolved_complaints:  { label: 'Resolved',         icon: ShieldCheck,   colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  total_citizens:       { label: 'Total Citizens',   icon: Users,         colorClass: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',   textClass: 'text-[#1E40AF]' },
  total_officers:       { label: 'Total Officers',   icon: UserCog,       colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   textClass: 'text-purple-600' },
  total_workers:        { label: 'Total Workers',    icon: Users,         colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-amber-600' },
  departments:          { label: 'Departments',      icon: Building2,     colorClass: 'bg-pink-50 ring-1 ring-inset ring-pink-600/15',       textClass: 'text-pink-600' },
  avg_resolution_hours: { label: 'Avg Res Time (h)', icon: Clock,         colorClass: 'bg-teal-50 ring-1 ring-inset ring-teal-600/15',       textClass: 'text-teal-600' },
};

const kpis = computed(() => {
  if (!analytics.value) return [];
  return Object.entries(analytics.value.kpis).map(([key, { value, trend_pct }]) => ({
    key, value, trend: trend_pct ?? 0, hasTrend: trend_pct !== null,
    ...KPI_META[key],
  }));
});

const insights = computed(() => {
  if (!analytics.value) return [];
  const i = analytics.value.insights;
  const fmtDept = (d) => d ? `${d.name}${d.rating != null ? ` (${d.rating})` : ''}` : 'Not enough data';
  const fmtFast = (d) => d ? `${d.name} (${d.avg_time_hours}h)` : 'Not enough data';
  return [
    { label: 'Most Active Dept', value: i.most_active_dept || 'Not enough data', icon: Building2 },
    { label: 'Highest Satisfaction', value: fmtDept(i.highest_satisfaction_dept), icon: Award },
    { label: 'Fastest Resolution', value: fmtFast(i.fastest_resolution_dept), icon: Clock },
    { label: 'Top Concern Area', value: i.top_concern_ward ? `Ward ${i.top_concern_ward}` : 'No emergencies logged', icon: AlertTriangle },
  ];
});

const emergency = computed(() => analytics.value?.emergency || { total: 0, resolved: 0, pending: 0, avg_response_minutes: 0, most_impacted_ward: null });
const announcementsReach = computed(() => analytics.value?.announcements_reach || { published_count: 0, total_views: 0 });
const departmentAnalytics = computed(() => analytics.value?.department_analytics || []);
const topOfficers = computed(() => analytics.value?.top_officers || []);
const topWorkers = computed(() => analytics.value?.top_workers || []);
const activityTimeline = computed(() => analytics.value?.activity_timeline || []);

// --- UI Helpers ---
const getScoreBg = (score) => {
  if (score >= 90) return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
  if (score >= 80) return 'bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20';
  if (score >= 60) return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
  return 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
};

const timeAgo = (iso) => {
  if (!iso) return '—';
  const diffMs = Date.now() - new Date(iso).getTime();
  const mins = Math.floor(diffMs / 60000);
  if (mins < 1) return 'Just now';
  if (mins < 60) return `${mins} min ago`;
  const hrs = Math.floor(mins / 60);
  if (hrs < 24) return `${hrs} hr${hrs !== 1 ? 's' : ''} ago`;
  const days = Math.floor(hrs / 24);
  return days === 1 ? 'Yesterday' : `${days} days ago`;
};

// --- Export current department table as a real CSV (client-side, on demand) ---
const exportDepartmentCsv = () => {
  const rows = [['Department', 'Total', 'Resolved', 'Pending', 'Avg Time (h)', 'Rating', 'Score']];
  departmentAnalytics.value.forEach(d => {
    rows.push([d.name, d.total, d.resolved, d.pending, d.avg_time_hours, d.rating ?? '—', d.score]);
  });
  const csv = rows.map(r => r.join(',')).join('\n');
  const blob = new Blob([csv], { type: 'text/csv' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `department_analytics_${new Date().toISOString().slice(0, 10)}.csv`;
  a.click();
  URL.revokeObjectURL(url);
};

// --- Chart Instances ---
const growthChartRef = ref(null);
const deptBarChartRef = ref(null);
const categoryPieChartRef = ref(null);
const statusDoughnutChartRef = ref(null);
const radarChartRef = ref(null);
const horizontalBarChartRef = ref(null);
const gaugeChartRef = ref(null);
let chartInstances = [];

const destroyCharts = () => {
  chartInstances.forEach(c => c.destroy());
  chartInstances = [];
};

const TOOLTIP_STYLE = {
  backgroundColor: '#0F172A',
  padding: 10,
  cornerRadius: 8,
  titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
  bodyFont: { family: 'Inter, sans-serif', size: 12 }
};

const BOTTOM_LEGEND = {
  position: 'bottom',
  labels: {
    usePointStyle: true,
    boxWidth: 8,
    padding: 12,
    color: '#475569',
    font: { family: 'Inter, sans-serif', size: 11, weight: '500' }
  }
};

const renderCharts = () => {
  const data = analytics.value;
  if (!data || !growthChartRef.value) return;
  destroyCharts();

  // 1. Growth Line Chart
  chartInstances.push(new Chart(growthChartRef.value, {
    type: 'line',
    data: {
      labels: data.growth_trend.labels,
      datasets: [
        {
          label: 'Complaints',
          data: data.growth_trend.complaints,
          borderColor: '#EF4444',
          backgroundColor: 'rgba(239, 68, 68, 0.08)',
          pointBackgroundColor: '#FFFFFF',
          pointBorderColor: '#EF4444',
          pointBorderWidth: 2,
          pointRadius: 3.5,
          pointHoverRadius: 5,
          borderWidth: 2,
          tension: 0.4,
          fill: true
        },
        {
          label: 'Citizens',
          data: data.growth_trend.citizens,
          borderColor: '#2563EB',
          backgroundColor: 'rgba(37, 99, 235, 0.08)',
          pointBackgroundColor: '#FFFFFF',
          pointBorderColor: '#2563EB',
          pointBorderWidth: 2,
          pointRadius: 3.5,
          pointHoverRadius: 5,
          borderWidth: 2,
          tension: 0.4,
          fill: true
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: 'index', intersect: false },
      plugins: { legend: BOTTOM_LEGEND, tooltip: TOOLTIP_STYLE },
      scales: {
        y: {
          beginAtZero: true,
          grid: { color: '#E2E8F0' },
          border: { display: false },
          ticks: { color: '#64748B', font: { family: 'Inter, sans-serif', size: 11 } }
        },
        x: {
          grid: { display: false },
          border: { display: false },
          ticks: { color: '#64748B', font: { family: 'Inter, sans-serif', size: 11 }, autoSkipPadding: 8 }
        }
      }
    }
  }));

  // 2. Dept Bar Chart
  if (deptBarChartRef.value) {
    chartInstances.push(new Chart(deptBarChartRef.value, {
      type: 'bar',
      data: {
        labels: departmentAnalytics.value.map(d => d.name),
        datasets: [{
          label: 'Total Complaints',
          data: departmentAnalytics.value.map(d => d.total),
          backgroundColor: '#2563EB',
          borderRadius: 6,
          maxBarThickness: 44
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false }, tooltip: TOOLTIP_STYLE },
        scales: {
          y: {
            beginAtZero: true,
            grid: { color: '#E2E8F0' },
            border: { display: false },
            ticks: { precision: 0, color: '#64748B', font: { family: 'Inter, sans-serif', size: 11 } }
          },
          x: {
            grid: { display: false },
            border: { display: false },
            ticks: { color: '#64748B', font: { family: 'Inter, sans-serif', size: 11 } }
          }
        }
      }
    }));
  }

  // 3. Category Pie Chart
  if (categoryPieChartRef.value) {
    const catLabels = Object.keys(data.category_breakdown);
    chartInstances.push(new Chart(categoryPieChartRef.value, {
      type: 'pie',
      data: {
        labels: catLabels,
        datasets: [{
          data: Object.values(data.category_breakdown),
          backgroundColor: ['#2563EB', '#1E40AF', '#F59E0B', '#22C55E', '#94A3B8', '#EF4444', '#A855F7'],
          borderWidth: 2,
          borderColor: '#FFFFFF',
          hoverOffset: 5
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: BOTTOM_LEGEND, tooltip: TOOLTIP_STYLE }
      }
    }));
  }

  // 4. Status Doughnut Chart
  if (statusDoughnutChartRef.value) {
    chartInstances.push(new Chart(statusDoughnutChartRef.value, {
      type: 'doughnut',
      data: {
        labels: Object.keys(data.status_breakdown),
        datasets: [{
          data: Object.values(data.status_breakdown),
          backgroundColor: ['#22C55E', '#3B82F6', '#F59E0B', '#EF4444', '#64748B'],
          borderWidth: 2,
          borderColor: '#FFFFFF',
          hoverOffset: 5
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '66%',
        plugins: { legend: BOTTOM_LEGEND, tooltip: TOOLTIP_STYLE }
      }
    }));
  }

  // 5. Radar Chart
  if (radarChartRef.value) {
    chartInstances.push(new Chart(radarChartRef.value, {
      type: 'radar',
      data: {
        labels: departmentAnalytics.value.map(d => d.name),
        datasets: [
          {
            label: 'Total Handled',
            data: departmentAnalytics.value.map(d => d.total),
            backgroundColor: 'rgba(37, 99, 235, 0.16)',
            borderColor: '#2563EB',
            borderWidth: 2,
            pointBackgroundColor: '#FFFFFF',
            pointBorderColor: '#2563EB',
            pointBorderWidth: 2,
            pointRadius: 3,
            pointHoverRadius: 5
          },
          {
            label: 'Resolution Score',
            data: departmentAnalytics.value.map(d => d.score),
            backgroundColor: 'rgba(16, 185, 129, 0.16)',
            borderColor: '#10B981',
            borderWidth: 2,
            pointBackgroundColor: '#FFFFFF',
            pointBorderColor: '#10B981',
            pointBorderWidth: 2,
            pointRadius: 3,
            pointHoverRadius: 5
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          r: {
            ticks: { display: false },
            grid: { color: '#E2E8F0' },
            angleLines: { color: '#E2E8F0' },
            pointLabels: { color: '#475569', font: { family: 'Inter, sans-serif', size: 10, weight: '500' } }
          }
        },
        plugins: { legend: BOTTOM_LEGEND, tooltip: TOOLTIP_STYLE }
      }
    }));
  }

  // 6. Horizontal Bar (Resolution Time by Category)
  if (horizontalBarChartRef.value) {
    const resLabels = Object.keys(data.resolution_by_category);
    chartInstances.push(new Chart(horizontalBarChartRef.value, {
      type: 'bar',
      data: {
        labels: resLabels,
        datasets: [{
          label: 'Avg Hours',
          data: Object.values(data.resolution_by_category),
          backgroundColor: '#F59E0B',
          borderRadius: 6,
          maxBarThickness: 28
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false }, tooltip: TOOLTIP_STYLE },
        scales: {
          x: {
            beginAtZero: true,
            grid: { color: '#E2E8F0' },
            border: { display: false },
            ticks: { color: '#64748B', font: { family: 'Inter, sans-serif', size: 11 } }
          },
          y: {
            grid: { display: false },
            border: { display: false },
            ticks: { color: '#475569', font: { family: 'Inter, sans-serif', size: 11, weight: '500' } }
          }
        }
      }
    }));
  }

  // 7. Gauge Chart (Satisfaction) via Half-Doughnut
  if (gaugeChartRef.value) {
    const s = data.satisfaction;
    chartInstances.push(new Chart(gaugeChartRef.value, {
      type: 'doughnut',
      data: {
        labels: ['Satisfied', 'Neutral', 'Dissatisfied'],
        datasets: [{
          data: [s.satisfied_pct, s.neutral_pct, s.dissatisfied_pct],
          backgroundColor: ['#10B981', '#F59E0B', '#EF4444'],
          borderWidth: 2,
          borderColor: '#FFFFFF'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        circumference: 180,
        rotation: -90,
        cutout: '78%',
        plugins: { legend: { display: false }, tooltip: { ...TOOLTIP_STYLE, enabled: true } }
      }
    }));
  }
};

const satisfactionPct = computed(() => analytics.value?.satisfaction?.satisfied_pct ?? 0);

const fetchAnalytics = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/analytics`, authHeaders());
    analytics.value = data;
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to load analytics.';
  } finally {
    isLoading.value = false;
  }

  // Wait for isLoading=false to actually flip the DOM to the v-else-if
  // block that holds the <canvas> elements — only then can Chart.js
  // acquire a real 2D context. Rendering charts from inside the try
  // block (before `finally`) was the bug: the canvases didn't exist
  // yet, Chart.js threw, and that throw was swallowed by the catch
  // above — showing "Failed to load analytics" even on a successful fetch.
  if (analytics.value) {
    await nextTick();
    renderCharts();
  }
};

onMounted(fetchAnalytics);
onBeforeUnmount(destroyCharts);
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Subtle Banner Texture */
.banner-pattern {
  background-image: radial-gradient(rgba(255, 255, 255, 0.45) 1px, transparent 1px);
  background-size: 18px 18px;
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
</style>