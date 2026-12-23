<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Header Section -->
    <header class="flex flex-col lg:flex-row justify-between lg:items-end gap-4 min-w-0">
      <div class="min-w-0">
        <h1 class="text-2xl sm:text-[28px] lg:text-3xl font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
          {{ greeting }}, {{ officerName }}
        </h1>
        <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
          Here's what's happening in your department today.
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-2.5 sm:gap-3 min-w-0">
        <div class="bg-white px-3.5 py-2 rounded-xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-2.5 min-w-0 max-w-full">
          <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <MapPin class="w-3.5 h-3.5" />
          </span>
          <span class="text-xs sm:text-sm font-semibold text-slate-700 truncate">
            {{ officerDepartment || 'No department assigned' }}
          </span>
        </div>

        <div class="bg-white px-3.5 py-2 rounded-xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-2.5 min-w-0 max-w-full">
          <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <Calendar class="w-3.5 h-3.5" />
          </span>
          <span class="text-xs sm:text-sm font-semibold text-slate-700 tabular-nums truncate">
            {{ todayLabel }}
          </span>
        </div>
      </div>
    </header>

    <!-- Top KPI Cards -->
    <section aria-label="Key Performance Indicators" class="kpi-grid grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 xl:grid-cols-7 gap-3 sm:gap-4">
      <article
        v-for="(kpi, idx) in kpiCards"
        :key="idx"
        class="group relative flex flex-col min-w-0 overflow-hidden bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200"
      >
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="flex justify-between items-start mb-3">
          <div
            :class="[
              'w-9 h-9 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200',
              kpi.bg,
              kpi.color
            ]"
            aria-hidden="true"
          >
            <component :is="kpi.icon" class="w-4 h-4" />
          </div>
        </div>
        <div class="min-w-0">
          <p class="text-xl lg:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
            {{ kpi.value }}
          </p>
          <p class="text-[11px] sm:text-xs font-medium text-slate-500 mt-1.5 leading-tight truncate">
            {{ kpi.title }}
          </p>
        </div>
      </article>
    </section>

    <!-- Main Dashboard Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Main Column (8 cols) -->
      <div class="lg:col-span-8 space-y-5 sm:space-y-6 min-w-0">

        <!-- Today's Overview Banner -->
        <section class="bg-gradient-to-br from-[#1E3A8A] via-[#1E40AF] to-[#2563EB] rounded-2xl p-5 sm:p-6 text-white shadow-[0_8px_30px_-12px_rgba(37,99,235,0.45)] relative overflow-hidden">
          <div class="absolute top-0 right-0 w-72 h-72 bg-white opacity-[0.07] rounded-full blur-3xl -translate-y-1/2 translate-x-1/3 pointer-events-none" aria-hidden="true"></div>
          <div class="absolute bottom-0 left-0 w-48 h-48 bg-blue-300 opacity-[0.08] rounded-full blur-2xl translate-y-1/2 -translate-x-1/4 pointer-events-none" aria-hidden="true"></div>

          <h2 class="relative z-10 text-base sm:text-lg font-extrabold tracking-tight mb-4 flex items-center gap-2.5">
            <span class="w-8 h-8 rounded-lg bg-white/15 ring-1 ring-inset ring-white/20 flex items-center justify-center shrink-0" aria-hidden="true">
              <Activity class="w-4 h-4" />
            </span>
            <span>Today's Overview</span>
          </h2>

          <div class="relative z-10 overview-grid grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-6 gap-2.5 sm:gap-3">
            <div class="bg-white/10 hover:bg-white/[0.14] transition-colors p-3 sm:p-3.5 rounded-xl backdrop-blur-sm border border-white/15 min-w-0">
              <p class="text-[11px] text-blue-100 font-medium mb-1 truncate">Total Assigned</p>
              <p class="text-xl font-extrabold tabular-nums leading-tight">{{ kpiRaw.total }}</p>
            </div>
            <div class="bg-white/10 hover:bg-white/[0.14] transition-colors p-3 sm:p-3.5 rounded-xl backdrop-blur-sm border border-white/15 min-w-0">
              <p class="text-[11px] text-blue-100 font-medium mb-1 truncate">Resolved</p>
              <p class="text-xl font-extrabold tabular-nums leading-tight">{{ kpiRaw.resolved }}</p>
            </div>
            <div class="bg-white/10 hover:bg-white/[0.14] transition-colors p-3 sm:p-3.5 rounded-xl backdrop-blur-sm border border-white/15 min-w-0">
              <p class="text-[11px] text-blue-100 font-medium mb-1 truncate">Active Workers</p>
              <p class="text-xl font-extrabold tabular-nums leading-tight">{{ kpiRaw.activeWorkers }}/{{ kpiRaw.totalDeptWorkers }}</p>
            </div>
            <div class="bg-white/10 hover:bg-white/[0.14] transition-colors p-3 sm:p-3.5 rounded-xl backdrop-blur-sm border border-white/15 min-w-0">
              <p class="text-[11px] text-blue-100 font-medium mb-1 truncate">Assigned</p>
              <p class="text-xl font-extrabold tabular-nums leading-tight">{{ kpiRaw.assigned }}</p>
            </div>
            <div class="bg-red-500/20 hover:bg-red-500/25 transition-colors p-3 sm:p-3.5 rounded-xl backdrop-blur-sm border border-red-300/40 min-w-0">
              <p class="text-[11px] text-red-100 font-medium mb-1 truncate">Emergencies</p>
              <p class="text-xl font-extrabold text-red-100 tabular-nums leading-tight">{{ kpiRaw.emergency }}</p>
            </div>
            <div class="bg-white/10 hover:bg-white/[0.14] transition-colors p-3 sm:p-3.5 rounded-xl backdrop-blur-sm border border-white/15 min-w-0">
              <p class="text-[11px] text-blue-100 font-medium mb-1 truncate">Feedback Rx</p>
              <p class="text-xl font-extrabold tabular-nums leading-tight">{{ kpiRaw.feedbackTotal }}</p>
            </div>
          </div>
        </section>

        <!-- Quick Actions -->
        <section aria-label="Quick Actions" class="quick-grid grid grid-cols-2 md:grid-cols-4 lg:grid-cols-2 xl:grid-cols-4 gap-3 sm:gap-4">
          <router-link
            v-for="action in quickActions"
            :key="action.title"
            :to="action.to"
            class="group bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 text-left flex flex-col items-start min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <div class="w-full flex items-center justify-between gap-2 mb-3">
              <div class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 text-slate-500 group-hover:text-[#2563EB] flex items-center justify-center transition-colors shrink-0">
                <component :is="action.icon" class="w-5 h-5" aria-hidden="true" />
              </div>
              <ChevronRight class="w-4 h-4 text-slate-300 group-hover:text-[#2563EB] group-hover:translate-x-0.5 transition-all shrink-0" aria-hidden="true" />
            </div>
            <h3 class="font-bold text-slate-900 text-sm leading-snug mb-1 group-hover:text-[#1E40AF] transition-colors">
              {{ action.title }}
            </h3>
            <p class="text-xs text-slate-500 leading-relaxed">{{ action.desc }}</p>
          </router-link>
        </section>

        <!-- Charts: Trend & Status -->
        <section aria-label="Charts" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2 gap-5 sm:gap-6 min-w-0">
          <article class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col min-w-0">
            <div class="flex flex-wrap justify-between items-center gap-2 mb-4">
              <h3 class="font-bold text-sm sm:text-base text-slate-900 tracking-tight">Complaint Trends</h3>
              <div class="relative">
                <select
                  aria-label="Trend timeframe"
                  class="h-8 pl-3 pr-7 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] text-slate-700 text-xs font-semibold rounded-lg appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                >
                  <option>Daily</option>
                  <option>Weekly</option>
                  <option>Monthly</option>
                </select>
                <ChevronDown class="w-3.5 h-3.5 text-slate-400 absolute right-2 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
            </div>
            <div class="flex-1 relative min-h-[240px] sm:min-h-[260px] w-full min-w-0">
              <canvas ref="trendChartRef"></canvas>
            </div>
          </article>

          <article class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col min-w-0">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 tracking-tight mb-4">Status Overview</h3>
            <div class="flex-1 relative min-h-[240px] sm:min-h-[260px] w-full min-w-0 flex items-center justify-center">
              <canvas ref="statusChartRef"></canvas>
            </div>
          </article>
        </section>

        <!-- Emergency Complaints -->
        <section class="bg-white rounded-2xl border border-red-200/90 shadow-[0_1px_3px_rgba(220,38,38,0.06)] overflow-hidden min-w-0">
          <div class="bg-red-50/90 px-5 py-3.5 border-b border-red-100 flex items-center justify-between gap-3">
            <h3 class="font-bold text-sm sm:text-base text-red-700 flex items-center gap-2.5 min-w-0">
              <span class="relative flex h-2.5 w-2.5 shrink-0" aria-hidden="true">
                <span class="animate-ping motion-reduce:animate-none absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                <span class="relative inline-flex rounded-full h-2.5 w-2.5 bg-red-500"></span>
              </span>
              <span class="truncate">Emergency Complaints</span>
            </h3>
            <router-link
              to="/officer/complaints"
              class="inline-flex items-center gap-0.5 text-xs font-bold text-red-600 hover:text-red-800 hover:underline shrink-0 rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
            >
              <span>View All</span>
              <ChevronRight class="w-3.5 h-3.5" aria-hidden="true" />
            </router-link>
          </div>

          <div class="divide-y divide-slate-100">
            <div
              v-for="em in emergencyComplaints"
              :key="em.id"
              class="p-4 sm:px-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-red-50/30 transition-colors min-w-0"
            >
              <div class="flex items-start sm:items-center gap-3.5 min-w-0">
                <div class="w-11 h-11 rounded-xl bg-red-100/90 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
                  <AlertTriangle class="w-5 h-5" aria-hidden="true" />
                </div>
                <div class="min-w-0">
                  <div class="flex flex-wrap items-center gap-2">
                    <p class="font-bold text-sm sm:text-base text-slate-900 break-words">{{ em.category }}</p>
                    <span class="px-2 py-0.5 rounded-md text-[10px] font-bold font-mono bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20 uppercase tracking-wider shrink-0">
                      {{ em.id }}
                    </span>
                  </div>
                  <p class="text-xs sm:text-sm text-slate-600 mt-1 flex items-center gap-1.5 break-words">
                    <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>{{ em.area }}</span>
                  </p>
                  <p class="text-xs text-slate-500 mt-1 sm:hidden tabular-nums">
                    Submitted: <span class="font-semibold text-slate-700">{{ em.date }}</span>
                  </p>
                </div>
              </div>

              <div class="flex items-center justify-between sm:justify-end gap-4 shrink-0">
                <div class="text-right hidden sm:block">
                  <p class="text-[11px] text-slate-500 font-medium">Submitted</p>
                  <p class="text-sm font-bold text-slate-900 tabular-nums">{{ em.date }}</p>
                </div>
                <router-link
                  :to="em.worker ? `/officer/complaintdetails/${em.rawId}` : `/officer/assign/${em.rawId}`"
                  class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center px-4 py-2 bg-red-600 hover:bg-red-700 active:scale-[0.98] text-white text-xs sm:text-sm font-bold rounded-xl shadow-sm transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/50"
                >
                  Open Case
                </router-link>
              </div>
            </div>

            <div v-if="emergencyComplaints.length === 0" class="px-5 py-8 text-center text-sm text-slate-400">
              No active emergencies. Good work.
            </div>
          </div>
        </section>

        <!-- Recent Complaints Table -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
          <div class="px-5 py-4 border-b border-slate-100 flex items-center justify-between gap-3">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 min-w-0">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <ClipboardList class="w-4 h-4" />
              </span>
              <span class="truncate">Recent Complaints</span>
            </h3>
            <router-link
              to="/officer/complaints"
              class="inline-flex items-center gap-0.5 text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline shrink-0 rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span>View Pipeline</span>
              <ChevronRight class="w-4 h-4" aria-hidden="true" />
            </router-link>
          </div>

          <!-- Desktop & Tablet Table -->
          <div class="hidden md:block table-scroll overflow-x-auto">
            <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
              <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold text-[11px] uppercase tracking-[0.06em]">
                <tr>
                  <th scope="col" class="px-5 py-3">ID</th>
                  <th scope="col" class="px-5 py-3">Citizen &amp; Area</th>
                  <th scope="col" class="px-5 py-3">Category</th>
                  <th scope="col" class="px-5 py-3">Priority</th>
                  <th scope="col" class="px-5 py-3">Status</th>
                  <th scope="col" class="px-5 py-3 text-right">Action</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 bg-white">
                <tr v-for="cmp in recentComplaints" :key="cmp.id" class="hover:bg-slate-50/80 transition-colors">
                  <td class="px-5 py-3.5 align-middle">
                    <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums">
                      {{ cmp.id }}
                    </span>
                  </td>
                  <td class="px-5 py-3.5 align-middle max-w-[200px]">
                    <p class="font-bold text-slate-900 truncate">{{ cmp.citizen }}</p>
                    <p class="text-[11px] text-slate-500 truncate mt-0.5">{{ cmp.area }}</p>
                  </td>
                  <td class="px-5 py-3.5 text-slate-700 font-medium align-middle">{{ cmp.category }}</td>
                  <td class="px-5 py-3.5 align-middle">
                    <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset ${priorityBadge(cmp.priority)}`">
                      {{ cmp.priority }}
                    </span>
                  </td>
                  <td class="px-5 py-3.5 align-middle">
                    <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset ${statusBadge(cmp.status)}`">
                      {{ cmp.status }}
                    </span>
                  </td>
                  <td class="px-5 py-3.5 text-right align-middle">
                    <div class="flex items-center justify-end gap-1.5">
                      <router-link
                        :to="`/officer/complaintdetails/${cmp.rawId}`"
                        aria-label="View complaint details"
                        class="w-8 h-8 inline-flex items-center justify-center text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                      >
                        <Eye class="w-4 h-4" aria-hidden="true" />
                      </router-link>
                      <router-link
                        v-if="cmp.status === 'Assigned'"
                        :to="`/officer/assign/${cmp.rawId}`"
                        class="min-h-[30px] inline-flex items-center text-[11px] font-bold bg-[#2563EB] text-white px-3 py-1.5 rounded-lg hover:bg-[#1E40AF] shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
                      >
                        Assign
                      </router-link>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Mobile Complaint Cards -->
          <div class="md:hidden divide-y divide-slate-100">
            <article v-for="cmp in recentComplaints" :key="cmp.id" class="p-4 space-y-2.5 min-w-0">
              <div class="flex items-center justify-between gap-2">
                <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums">
                  {{ cmp.id }}
                </span>
                <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset shrink-0 ${statusBadge(cmp.status)}`">
                  {{ cmp.status }}
                </span>
              </div>

              <div class="min-w-0">
                <p class="font-bold text-sm text-slate-900 break-words">{{ cmp.citizen }}</p>
                <p class="text-xs text-slate-500 mt-0.5 break-words">{{ cmp.area }}</p>
              </div>

              <div class="flex flex-wrap items-center gap-2 text-xs">
                <span class="px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600 font-medium">{{ cmp.category }}</span>
                <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset ${priorityBadge(cmp.priority)}`">
                  {{ cmp.priority }}
                </span>
              </div>

              <div class="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
                <router-link
                  :to="`/officer/complaintdetails/${cmp.rawId}`"
                  aria-label="View complaint details"
                  class="min-h-[36px] min-w-[36px] inline-flex items-center justify-center text-slate-500 bg-slate-100/80 hover:text-[#2563EB] hover:bg-blue-50 rounded-xl transition-colors"
                >
                  <Eye class="w-4 h-4" aria-hidden="true" />
                </router-link>
                <router-link
                  v-if="cmp.status === 'Assigned'"
                  :to="`/officer/assign/${cmp.rawId}`"
                  class="min-h-[36px] inline-flex items-center justify-center text-xs font-bold bg-[#2563EB] text-white px-4 py-1.5 rounded-xl hover:bg-[#1E40AF] shadow-sm transition-colors"
                >
                  Assign
                </router-link>
              </div>
            </article>
          </div>
        </section>

        <!-- Worker Availability & Leaderboard -->
        <section class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2 gap-5 sm:gap-6 min-w-0">
          <!-- Worker Availability -->
          <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden flex flex-col min-w-0">
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5 bg-slate-50/60">
              <span class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <UserCheck class="w-4 h-4" />
              </span>
              <h3 class="font-bold text-sm sm:text-base text-slate-900 tracking-tight">Worker Availability</h3>
            </div>
            <div class="p-4 sm:p-5 space-y-3 flex-1">
              <div
                v-for="worker in workerAvailability"
                :key="worker.id"
                class="flex items-center justify-between gap-3 p-3 border border-slate-200/70 rounded-xl hover:border-slate-300/80 hover:bg-slate-50/60 transition-all min-w-0"
              >
                <div class="flex items-center gap-3 min-w-0">
                  <div class="w-10 h-10 rounded-full bg-slate-100 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center font-bold text-slate-600 text-xs shrink-0">
                    {{ initials(worker.name) }}
                  </div>
                  <p class="text-sm font-bold text-slate-900 truncate">{{ worker.name }}</p>
                </div>
                <div class="text-right shrink-0">
                  <span
                    :class="[
                      'inline-flex px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset',
                      worker.status === 'Available'
                        ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                        : 'bg-amber-50 text-amber-700 ring-amber-600/20'
                    ]"
                  >
                    {{ worker.status }}
                  </span>
                  <p class="text-[11px] text-slate-500 font-medium mt-1 tabular-nums">{{ worker.activeTasks }} Active Tasks</p>
                </div>
              </div>
              <div v-if="workerAvailability.length === 0" class="text-center text-sm text-slate-400 py-6">
                No workers in your department yet.
              </div>
            </div>
          </article>

          <!-- Top Performers -->
          <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden flex flex-col min-w-0">
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5 bg-slate-50/60">
              <span class="w-8 h-8 rounded-lg bg-amber-50 text-amber-500 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0" aria-hidden="true">
                <Award class="w-4 h-4" />
              </span>
              <h3 class="font-bold text-sm sm:text-base text-slate-900 tracking-tight">Top Performers</h3>
            </div>
            <div class="p-4 sm:p-5 space-y-3 flex-1">
              <div
                v-for="(leader, idx) in topWorkers"
                :key="leader.id"
                class="flex items-center gap-3 p-3 border border-slate-200/70 rounded-xl bg-gradient-to-r from-white to-slate-50/80 hover:border-amber-200/80 transition-colors min-w-0"
              >
                <div
                  :class="[
                    'w-7 h-7 rounded-lg flex items-center justify-center font-extrabold text-xs tabular-nums shrink-0',
                    idx === 0
                      ? 'bg-amber-100 text-amber-700'
                      : idx === 1
                        ? 'bg-slate-200/80 text-slate-700'
                        : 'bg-slate-100 text-slate-500'
                  ]"
                >
                  #{{ idx + 1 }}
                </div>
                <div class="w-10 h-10 rounded-full bg-slate-100 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center font-bold text-slate-600 text-xs shrink-0">
                  {{ initials(leader.name) }}
                </div>
                <div class="flex-1 min-w-0">
                  <p class="text-sm font-bold text-slate-900 truncate">{{ leader.name }}</p>
                  <p class="text-[11px] text-slate-500 font-medium tabular-nums">{{ leader.completedTasks }} Resolved</p>
                </div>
              </div>
              <div v-if="topWorkers.length === 0" class="text-center text-sm text-slate-400 py-6">
                No completed tasks yet.
              </div>
            </div>
          </article>
        </section>

      </div>

      <!-- Right Sidebar Column (4 cols) -->
      <aside class="lg:col-span-4 space-y-5 sm:space-y-6 min-w-0">

        <!-- Weather & Calendar Combo -->
        <div class="grid grid-cols-1 min-[360px]:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2 gap-3 sm:gap-4">
          <div class="bg-gradient-to-br from-[#3B82F6] via-[#2563EB] to-[#1D4ED8] p-4 rounded-2xl text-white shadow-[0_8px_24px_-12px_rgba(37,99,235,0.45)] flex flex-col justify-between min-w-0 relative overflow-hidden">
            <div class="absolute -right-4 -top-4 w-20 h-20 bg-white/10 rounded-full blur-xl pointer-events-none" aria-hidden="true"></div>
            <div class="flex justify-between items-start relative z-10">
              <MapPin class="w-4 h-4 text-blue-100 shrink-0" aria-hidden="true" />
              <span class="text-2xl leading-none" aria-hidden="true">🌤️</span>
            </div>
            <div class="mt-4 relative z-10">
              <p class="text-3xl font-extrabold tracking-tight tabular-nums leading-none">29°C</p>
              <p class="text-xs text-blue-50 font-semibold mt-1.5">Partly Cloudy</p>
              <p class="text-[11px] text-blue-100/90 mt-0.5 tabular-nums">Humidity: 65%</p>
            </div>
          </div>

          <div class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0">
            <div class="flex justify-between items-center mb-3">
              <h3 class="font-bold text-slate-900 text-sm">Today</h3>
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <Calendar class="w-3.5 h-3.5" />
              </span>
            </div>
            <div class="space-y-2.5">
              <div class="border-l-2 border-[#2563EB] pl-2.5 py-0.5">
                <p class="text-xs font-bold text-slate-900 tabular-nums">11:00 AM</p>
                <p class="text-[11px] text-slate-500 leading-snug">Dept Review Sync</p>
              </div>
              <div class="border-l-2 border-amber-500 pl-2.5 py-0.5">
                <p class="text-xs font-bold text-slate-900 tabular-nums">02:30 PM</p>
                <p class="text-[11px] text-slate-500 leading-snug">Site Insp. Ward 4</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Operational Insights -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 min-w-0">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <Activity class="w-4 h-4" />
            </span>
            <span>Operational Insights</span>
          </h3>
          <div class="space-y-2.5">
            <div v-if="kpiRaw.emergency > 0" class="flex items-start gap-3 p-3 bg-red-50/70 rounded-xl border border-red-100/90">
              <AlertTriangle class="w-4 h-4 mt-0.5 shrink-0 text-red-500" aria-hidden="true" />
              <p class="text-xs sm:text-sm text-slate-700 leading-snug">
                <span class="font-bold text-red-700 tabular-nums">{{ kpiRaw.emergency }}</span> emergency complaint{{ kpiRaw.emergency === 1 ? '' : 's' }} still need attention.
              </p>
            </div>
            <div v-if="kpiRaw.assigned > 0" class="flex items-start gap-3 p-3 bg-amber-50/70 rounded-xl border border-amber-100/90">
              <Clock class="w-4 h-4 mt-0.5 shrink-0 text-amber-500" aria-hidden="true" />
              <p class="text-xs sm:text-sm text-slate-700 leading-snug">
                <span class="font-bold text-amber-700 tabular-nums">{{ kpiRaw.assigned }}</span> complaint{{ kpiRaw.assigned === 1 ? '' : 's' }} awaiting a worker assignment.
              </p>
            </div>
            <div v-if="kpiRaw.avgRating != null" class="flex items-start gap-3 p-3 bg-emerald-50/70 rounded-xl border border-emerald-100/90">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-emerald-500" aria-hidden="true" />
              <p class="text-xs sm:text-sm text-slate-700 leading-snug">
                Citizens are rating your resolved complaints <span class="font-bold text-emerald-700 tabular-nums">{{ kpiRaw.avgRating }}/5</span> on average.
              </p>
            </div>
            <div v-if="!kpiRaw.emergency && !kpiRaw.assigned && kpiRaw.avgRating == null" class="text-sm text-slate-400 text-center py-3">
              Nothing needs your attention right now.
            </div>
          </div>
        </section>

        <!-- Upcoming Tasks -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
          <div class="px-5 py-3.5 border-b border-slate-100 bg-slate-50/60">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0" aria-hidden="true">
                <CheckCircle class="w-3.5 h-3.5" />
              </span>
              <span>Upcoming Tasks</span>
            </h3>
          </div>
          <div class="p-2.5 space-y-0.5">
            <label class="flex items-start gap-3 p-2.5 hover:bg-slate-50 rounded-xl cursor-pointer transition-colors">
              <input type="checkbox" class="w-4 h-4 mt-0.5 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB] shrink-0" />
              <span class="text-sm text-slate-700 leading-snug">Approve pending worker leaves</span>
            </label>
            <label class="flex items-start gap-3 p-2.5 hover:bg-slate-50 rounded-xl cursor-pointer transition-colors">
              <input type="checkbox" class="w-4 h-4 mt-0.5 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB] shrink-0" />
              <span class="text-sm text-slate-700 leading-snug">Review Weekly Analytics Report</span>
            </label>
            <label class="flex items-start gap-3 p-2.5 hover:bg-slate-50 rounded-xl cursor-pointer transition-colors">
              <input type="checkbox" class="w-4 h-4 mt-0.5 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB] shrink-0" />
              <span class="text-sm text-slate-700 leading-snug">Dispatch sanitation team to Sector 12</span>
            </label>
          </div>
        </section>

        <!-- Citizen Feedback Overview -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 text-center flex flex-col items-center min-w-0">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 w-full text-left mb-4">Citizen Feedback</h3>
          <template v-if="kpiRaw.avgRating != null">
            <div class="flex items-baseline justify-center gap-1.5 mb-2">
              <span class="text-4xl font-extrabold text-slate-900 tracking-tight tabular-nums leading-none">{{ kpiRaw.avgRating }}</span>
              <span class="text-base text-slate-400 font-bold tabular-nums">/ 5</span>
            </div>
            <div class="flex gap-1 mb-5" :aria-label="`${kpiRaw.avgRating} out of 5 stars`">
              <Star
                v-for="i in 5"
                :key="i"
                class="w-5 h-5"
                :class="i <= Math.round(kpiRaw.avgRating) ? 'text-amber-400 fill-amber-400' : 'text-slate-200 fill-slate-200'"
                aria-hidden="true"
              />
            </div>
            <div class="w-full grid grid-cols-2 gap-2.5">
              <div class="bg-emerald-50/80 p-3 rounded-xl border border-emerald-100/90">
                <p class="text-[11px] text-emerald-700 font-bold uppercase tracking-wider">Positive</p>
                <p class="text-xl font-extrabold text-emerald-600 tabular-nums mt-0.5">{{ kpiRaw.feedbackPositivePct }}%</p>
              </div>
              <div class="bg-red-50/80 p-3 rounded-xl border border-red-100/90">
                <p class="text-[11px] text-red-700 font-bold uppercase tracking-wider">Negative</p>
                <p class="text-xl font-extrabold text-red-500 tabular-nums mt-0.5">{{ kpiRaw.feedbackNegativePct }}%</p>
              </div>
            </div>
            <div v-if="kpiRaw.recentFeedbackComment" class="w-full mt-4 text-left border-t border-slate-100 pt-4">
              <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-2">Recent Comment</p>
              <p class="text-sm text-slate-700 italic bg-slate-50/90 p-3 rounded-xl border border-slate-200/70 leading-relaxed break-words">
                "{{ kpiRaw.recentFeedbackComment }}"
              </p>
            </div>
          </template>
          <p v-else class="text-sm text-slate-400 py-5">No feedback received yet.</p>
        </section>

        <!-- Recent Notifications -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden flex flex-col max-h-[400px] min-w-0">
          <div class="px-5 py-3.5 border-b border-slate-100 bg-slate-50/60 flex justify-between items-center gap-3 shrink-0">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 min-w-0">
              <span class="w-7 h-7 rounded-lg bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0" aria-hidden="true">
                <Bell class="w-3.5 h-3.5" />
              </span>
              <span class="truncate">Recent Alerts</span>
            </h3>
            <router-link
              to="/officer/notifications"
              class="inline-flex items-center gap-0.5 text-xs font-bold text-[#2563EB] hover:text-[#1E40AF] hover:underline shrink-0 rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span>View All</span>
              <ChevronRight class="w-3.5 h-3.5" aria-hidden="true" />
            </router-link>
          </div>
          <div class="flex-1 overflow-y-auto custom-scrollbar p-4 space-y-3.5">
            <div v-for="notif in recentNotifications" :key="notif.id" class="flex items-start gap-3 min-w-0">
              <div class="w-8 h-8 rounded-full flex items-center justify-center shrink-0 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15" aria-hidden="true">
                <Bell class="w-3.5 h-3.5" />
              </div>
              <div class="min-w-0">
                <p class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ notif.title }}</p>
                <p class="text-[11px] text-slate-500 mt-0.5 tabular-nums">{{ notif.time }}</p>
              </div>
            </div>
            <div v-if="recentNotifications.length === 0" class="text-center text-sm text-slate-400 py-6">
              No notifications yet.
            </div>
          </div>
        </section>

      </aside>
    </div>

  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import Chart from 'chart.js/auto'
import {
  MapPin, Calendar, Activity, ClipboardList, Users,
  UserCheck, Clock, ShieldCheck, CheckCircle, AlertTriangle,
  BarChart3, Star, FileText, Bell, Award, Settings, Eye,
  ChevronDown, ChevronRight
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })
const router = useRouter()

const officerName = ref('Officer')
const officerDepartment = ref('')
const kpiRaw = reactive({
  total: 0, assigned: 0, inProgress: 0, resolved: 0, emergency: 0,
  activeWorkers: 0, totalDeptWorkers: 0, avgResolutionHours: null, avgRating: null,
  feedbackTotal: 0, feedbackPositivePct: null, feedbackNegativePct: null, recentFeedbackComment: null
})
const statusBreakdown = reactive({ Assigned: 0, 'In Progress': 0, Resolved: 0, Closed: 0 })
const weeklyTrend = ref([])
const emergencyComplaints = ref([])
const recentComplaints = ref([])
const workerAvailability = ref([])
const topWorkers = ref([])
const recentNotifications = ref([])

const greeting = computed(() => {
  const h = new Date().getHours()
  return h < 12 ? 'Good Morning' : h < 17 ? 'Good Afternoon' : 'Good Evening'
})
const todayLabel = computed(() => new Date().toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: '2-digit', year: 'numeric' }))

const initials = (name) => {
  if (!name) return '?'
  return name.trim().split(/\s+/).slice(0, 2).map(n => n[0]?.toUpperCase()).join('')
}

const kpiCards = computed(() => [
  { title: 'Total Assigned', value: String(kpiRaw.total), icon: ClipboardList, bg: 'bg-blue-50', color: 'text-[#2563EB]' },
  { title: 'Assigned', value: String(kpiRaw.assigned), icon: ShieldCheck, bg: 'bg-amber-50', color: 'text-amber-600' },
  { title: 'In Progress', value: String(kpiRaw.inProgress), icon: Settings, bg: 'bg-purple-50', color: 'text-purple-600' },
  { title: 'Resolved', value: String(kpiRaw.resolved), icon: CheckCircle, bg: 'bg-emerald-50', color: 'text-emerald-600' },
  { title: 'Emergencies', value: String(kpiRaw.emergency), icon: AlertTriangle, bg: 'bg-red-50', color: 'text-red-600' },
  { title: 'Active Workers', value: `${kpiRaw.activeWorkers}/${kpiRaw.totalDeptWorkers}`, icon: Users, bg: 'bg-teal-50', color: 'text-teal-600' },
  { title: 'Avg Resol. Time', value: kpiRaw.avgResolutionHours != null ? `${kpiRaw.avgResolutionHours}h` : '—', icon: Clock, bg: 'bg-slate-100', color: 'text-slate-600' },
])

const quickActions = [
  { title: 'Assign Worker', desc: 'Pick an assigned complaint', icon: UserCheck, to: '/officer/complaints' },
  { title: 'Manage Complaints', desc: 'View your full queue', icon: ClipboardList, to: '/officer/complaints' },
  { title: 'Analytics', desc: 'Department performance', icon: BarChart3, to: '/officer/analytics' },
  { title: 'Generate Report', desc: 'Export complaint data', icon: FileText, to: '/officer/analytics' },
]

const priorityBadge = (priority) => {
  const map = {
    'Emergency': 'bg-red-50 text-red-700 ring-red-600/20',
    'High': 'bg-orange-50 text-orange-700 ring-orange-600/20',
    'Medium': 'bg-blue-50 text-blue-700 ring-blue-600/20',
    'Low': 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
  return map[priority] || 'bg-slate-100 text-slate-600 ring-slate-500/20'
}

const statusBadge = (status) => {
  const map = {
    'Assigned': 'bg-purple-50 text-purple-700 ring-purple-600/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20',
    'Resolved': 'bg-emerald-50 text-emerald-700 ring-emerald-600/20',
    'Closed': 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

const trendChartRef = ref(null)
const statusChartRef = ref(null)
let trendChart, statusChart

const renderCharts = () => {
  if (trendChart) trendChart.destroy()
  if (statusChart) statusChart.destroy()

  if (trendChartRef.value) {
    trendChart = new Chart(trendChartRef.value, {
      type: 'line',
      data: {
        labels: weeklyTrend.value.map(d => d.day),
        datasets: [{
          label: 'Complaints',
          data: weeklyTrend.value.map(d => d.count),
          borderColor: '#2563EB',
          borderWidth: 2.5,
          backgroundColor: (context) => {
            const { ctx, chartArea } = context.chart
            if (!chartArea) return 'rgba(37, 99, 235, 0.12)'
            const gradient = ctx.createLinearGradient(0, chartArea.top, 0, chartArea.bottom)
            gradient.addColorStop(0, 'rgba(37, 99, 235, 0.18)')
            gradient.addColorStop(1, 'rgba(37, 99, 235, 0.0)')
            return gradient
          },
          pointBackgroundColor: '#ffffff',
          pointBorderColor: '#2563EB',
          pointBorderWidth: 2,
          pointRadius: 3,
          pointHoverRadius: 5,
          fill: true,
          tension: 0.4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: '#0f172a',
            titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
            bodyFont: { family: 'Inter, sans-serif', size: 12 },
            padding: 10,
            cornerRadius: 8,
            displayColors: false
          }
        },
        scales: {
          x: {
            grid: { display: false },
            ticks: { color: '#64748b', font: { family: 'Inter, sans-serif', size: 11 } }
          },
          y: {
            beginAtZero: true,
            grid: { color: 'rgba(226, 232, 240, 0.7)' },
            ticks: { color: '#64748b', font: { family: 'Inter, sans-serif', size: 11 }, precision: 0 }
          }
        }
      }
    })
  }

  if (statusChartRef.value) {
    statusChart = new Chart(statusChartRef.value, {
      type: 'doughnut',
      data: {
        labels: Object.keys(statusBreakdown),
        datasets: [{
          data: Object.values(statusBreakdown),
          backgroundColor: ['#8B5CF6', '#F59E0B', '#22C55E', '#94A3B8'],
          borderColor: '#ffffff',
          borderWidth: 2,
          hoverOffset: 4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '72%',
        plugins: {
          legend: {
            position: 'bottom',
            labels: {
              boxWidth: 10,
              boxHeight: 10,
              usePointStyle: true,
              pointStyle: 'circle',
              padding: 14,
              color: '#475569',
              font: { family: 'Inter, sans-serif', size: 11, weight: '600' }
            }
          },
          tooltip: {
            backgroundColor: '#0f172a',
            titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
            bodyFont: { family: 'Inter, sans-serif', size: 12 },
            padding: 10,
            cornerRadius: 8
          }
        }
      }
    })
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

const fetchDashboard = async () => {
  try {
    const { data } = await axios.get(`${API_BASE}/dashboard`, authHeaders())

    officerName.value = data.officer.name
    officerDepartment.value = data.officer.department
    Object.assign(kpiRaw, data.kpi)
    Object.assign(statusBreakdown, data.statusBreakdown)
    weeklyTrend.value = data.weeklyTrend

    emergencyComplaints.value = data.emergencyComplaints
    recentComplaints.value = data.recentComplaints.map(c => ({ ...c, date: c.date }))
    workerAvailability.value = data.workerAvailability
    topWorkers.value = data.topWorkers

    recentNotifications.value = data.recentNotifications.map(n => ({
      id: n.id, title: n.title, time: timeAgo(n.createdAt)
    }))

    renderCharts()
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
  }
}

onMounted(fetchDashboard)

onUnmounted(() => {
  if (trendChart) trendChart.destroy()
  if (statusChart) statusChart.destroy()
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Single-column KPI and overview tiles on very small phones (320px) */
@media (max-width: 349px) {
  .kpi-grid,
  .overview-grid,
  .quick-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(8px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
  }
}

/* Custom Scrollbar for Alerts & Tables */
.custom-scrollbar,
.table-scroll {
  scrollbar-width: thin;
  scrollbar-color: rgba(148, 163, 184, 0.5) transparent;
}

.custom-scrollbar::-webkit-scrollbar,
.table-scroll::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

.custom-scrollbar::-webkit-scrollbar-track,
.table-scroll::-webkit-scrollbar-track {
  background: transparent;
}

.custom-scrollbar::-webkit-scrollbar-thumb,
.table-scroll::-webkit-scrollbar-thumb {
  background-color: rgba(148, 163, 184, 0.5);
  border-radius: 9999px;
}

.custom-scrollbar::-webkit-scrollbar-thumb:hover,
.table-scroll::-webkit-scrollbar-thumb:hover {
  background-color: rgba(100, 116, 139, 0.7);
}
</style>