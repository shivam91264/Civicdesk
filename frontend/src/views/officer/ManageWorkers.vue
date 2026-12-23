<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Header & Breadcrumbs & Quick Actions -->
    <header class="flex flex-col xl:flex-row xl:items-end justify-between gap-4 min-w-0">
      <div class="min-w-0">
        <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-1.5 text-xs sm:text-[13px] font-medium text-slate-500 mb-2">
          <router-link
            to="/officer/dashboard"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Dashboard
          </router-link>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Manage Workers</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <Users class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Manage Workers
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Monitor workforce, track assignments, and manage field operations efficiently.
            </p>
          </div>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-2 w-full xl:w-auto">
        <button
          type="button"
          @click="openModal('assign')"
          class="min-h-[40px] px-3.5 sm:px-4 py-2 bg-white border border-slate-200/90 text-slate-700 text-xs sm:text-sm font-semibold rounded-xl hover:bg-blue-50/60 hover:border-blue-300/70 hover:text-[#1E40AF] active:scale-[0.98] transition-all flex items-center justify-center gap-2 shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
        >
          <Clipboard class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
          <span>Assign Complaint</span>
        </button>
        <button
          type="button"
          disabled
          title="Not available yet — workers register themselves."
          class="min-h-[40px] px-3.5 sm:px-4 py-2 bg-white border border-slate-200/80 text-slate-400 text-xs sm:text-sm font-semibold rounded-xl flex items-center justify-center gap-2 shadow-sm cursor-not-allowed opacity-65"
        >
          <UserPlus class="w-4 h-4 shrink-0" aria-hidden="true" />
          <span>Add Worker</span>
        </button>
        <button
          type="button"
          disabled
          title="Not available yet."
          class="min-h-[40px] px-3.5 sm:px-4 py-2 bg-white border border-slate-200/80 text-slate-400 text-xs sm:text-sm font-semibold rounded-xl flex items-center justify-center gap-2 shadow-sm cursor-not-allowed opacity-65"
        >
          <Download class="w-4 h-4 shrink-0" aria-hidden="true" />
          <span>Export Workers</span>
        </button>
        <button
          type="button"
          disabled
          title="Not available yet."
          class="min-h-[40px] px-3.5 sm:px-4 py-2 bg-[#2563EB] text-white text-xs sm:text-sm font-semibold rounded-xl flex items-center justify-center gap-2 shadow-sm cursor-not-allowed opacity-55"
        >
          <BarChart class="w-4 h-4 shrink-0" aria-hidden="true" />
          <span>Generate Report</span>
        </button>
      </div>
    </header>

    <!-- Statistics Cards Grid -->
    <section aria-label="Workforce Statistics" class="stats-grid grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-3.5">
      <article
        v-for="stat in statistics"
        :key="stat.title"
        class="group relative bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200"
      >
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="flex justify-between items-start gap-2 mb-3">
          <div
            :class="[
              'w-9 h-9 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200',
              stat.iconBg,
              stat.iconColor
            ]"
            aria-hidden="true"
          >
            <component :is="stat.icon" class="w-4 h-4" />
          </div>
          <span
            v-if="stat.trend"
            :class="[
              'text-[10px] font-bold px-1.5 py-0.5 rounded-full ring-1 ring-inset tabular-nums shrink-0',
              stat.trend > 0
                ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                : 'bg-red-50 text-red-700 ring-red-600/20'
            ]"
          >
            {{ stat.trend > 0 ? '+' : '' }}{{ stat.trend }}%
          </span>
        </div>
        <div class="min-w-0">
          <p class="text-xl font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
            {{ stat.value }}
          </p>
          <p class="text-[11px] font-medium text-slate-500 mt-1.5 leading-snug truncate">
            {{ stat.title }}
          </p>
        </div>
      </article>
    </section>

    <!-- Search & Filters Toolbar -->
    <section
      aria-label="Search and Filters"
      class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] flex flex-col xl:flex-row gap-3 justify-between items-stretch xl:items-center"
    >
      <!-- Search -->
      <div class="relative w-full xl:w-80 shrink-0">
        <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        <input
          v-model="filters.search"
          type="text"
          placeholder="Search by name, ID, dept, or area..."
          aria-label="Search workers"
          class="w-full h-10 pl-10 pr-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
        />
      </div>

      <!-- Filters -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 w-full xl:flex-1 xl:max-w-[780px]">
        <div class="relative min-w-0">
          <select
            v-model="filters.department"
            aria-label="Filter by department"
            class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
          >
            <option value="All">All Departments</option>
            <option v-for="dept in departmentOptions" :key="dept" :value="dept">{{ dept }}</option>
          </select>
          <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        </div>

        <div class="relative min-w-0">
          <select
            v-model="filters.availability"
            aria-label="Filter by availability"
            class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
          >
            <option value="All">All Statuses</option>
            <option value="Available">Available</option>
            <option value="Busy">Busy</option>
            <option value="Offline">Offline</option>
            <option value="On Leave">On Leave</option>
          </select>
          <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        </div>

        <div class="relative min-w-0">
          <select
            v-model="filters.experience"
            title="Not tracked yet — kept for future use"
            aria-label="Filter by experience"
            class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
          >
            <option value="All">Any Experience</option>
            <option value="0-2">0–2 Years</option>
            <option value="2-5">2–5 Years</option>
            <option value="5-10">5–10 Years</option>
            <option value="10+">10+ Years</option>
          </select>
          <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        </div>

        <div class="relative min-w-0">
          <select
            v-model="filters.sort"
            aria-label="Sort workers"
            class="w-full h-10 pl-3.5 pr-9 bg-white hover:bg-slate-50 border border-slate-300/90 focus:border-[#2563EB] text-slate-900 font-semibold text-sm rounded-xl appearance-none cursor-pointer shadow-sm focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
          >
            <option value="Name">Sort by: Name</option>
            <option value="Performance">Sort by: Performance</option>
            <option value="Tasks Completed">Sort by: Tasks Completed</option>
            <option value="Availability">Sort by: Availability</option>
          </select>
          <ChevronDown class="w-4 h-4 text-slate-500 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        </div>
      </div>
    </section>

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
        @click="loadWorkers"
        class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Loading State -->
    <div
      v-if="loading"
      role="status"
      aria-live="polite"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-16 flex flex-col items-center justify-center text-center"
    >
      <div class="w-12 h-12 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3">
        <Loader2 class="w-6 h-6 animate-spin motion-reduce:animate-none" aria-hidden="true" />
      </div>
      <p class="text-sm font-medium text-slate-500">Loading workers…</p>
    </div>

    <!-- Worker Cards Grid -->
    <section
      v-else-if="filteredWorkers.length > 0"
      aria-label="Workers"
      class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 2xl:grid-cols-4 gap-4 sm:gap-5"
    >
      <article
        v-for="worker in filteredWorkers"
        :key="worker.id"
        class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/70 hover:shadow-[0_12px_28px_-14px_rgba(15,23,42,0.16)] hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col overflow-hidden group min-w-0"
      >
        <div class="p-4 sm:p-5 flex-1 min-w-0">
          <!-- Top Row -->
          <div class="flex justify-between items-start gap-2.5 mb-4 min-w-0">
            <div class="flex items-center gap-3 min-w-0">
              <img
                :src="avatarUrl(worker.name)"
                :alt="worker.name"
                class="w-12 h-12 sm:w-14 sm:h-14 rounded-full object-cover ring-2 ring-slate-100 bg-blue-50 shrink-0 shadow-sm"
              />
              <div class="min-w-0">
                <h3 class="font-bold text-slate-900 leading-snug truncate">{{ worker.name }}</h3>
                <p class="text-[11px] font-mono font-semibold text-slate-500 mt-0.5 truncate">{{ worker.id }}</p>
              </div>
            </div>
            <span
              :class="[
                'px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset whitespace-nowrap shrink-0',
                availabilityBadge(worker.status)
              ]"
            >
              {{ worker.status }}
            </span>
          </div>

          <!-- Info Grid -->
          <div class="grid grid-cols-2 gap-y-3 gap-x-2.5 text-xs mb-4 p-3 rounded-xl bg-slate-50/75 border border-slate-100">
            <div class="flex flex-col min-w-0">
              <span class="text-slate-400 font-semibold text-[10px] uppercase tracking-wider">Department</span>
              <span class="text-slate-800 font-semibold truncate mt-0.5">{{ worker.department }}</span>
            </div>
            <div class="flex flex-col min-w-0">
              <span class="text-slate-400 font-semibold text-[10px] uppercase tracking-wider">Area</span>
              <span class="text-slate-700 font-semibold truncate mt-0.5">{{ worker.area || 'Not tracked' }}</span>
            </div>
            <div class="flex flex-col min-w-0">
              <span class="text-slate-400 font-semibold text-[10px] uppercase tracking-wider">Rating</span>
              <span class="text-amber-600 font-bold flex items-center gap-1 mt-0.5 tabular-nums">
                <Star class="w-3 h-3 text-amber-400 fill-amber-400 shrink-0" aria-hidden="true" />
                <span>{{ worker.rating ?? '—' }}</span>
              </span>
            </div>
            <div class="flex flex-col min-w-0">
              <span class="text-slate-400 font-semibold text-[10px] uppercase tracking-wider">Experience</span>
              <span class="text-slate-700 font-semibold mt-0.5 tabular-nums truncate">
                {{ worker.experience != null ? worker.experience + ' Yrs' : 'Not tracked' }}
              </span>
            </div>
          </div>

          <!-- Workload Progress -->
          <div>
            <div class="flex justify-between items-center gap-2 text-xs mb-1.5">
              <span class="font-medium text-slate-500">Today's Workload</span>
              <span class="font-bold text-slate-900 tabular-nums shrink-0">{{ worker.pendingTasks }} Pending / {{ worker.todayTasks }} Total</span>
            </div>
            <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
              <div
                class="h-full rounded-full transition-all duration-500"
                :class="workloadColor(worker.pendingTasks, worker.todayTasks)"
                :style="`width: ${Math.min(100, (worker.pendingTasks / (worker.todayTasks || 1)) * 100)}%`"
              ></div>
            </div>
          </div>
        </div>

        <!-- Bottom Actions -->
        <div class="bg-slate-50/80 border-t border-slate-100 p-3 grid grid-cols-2 gap-2">
          <button
            type="button"
            @click="openDrawer(worker)"
            class="min-h-[36px] py-2 px-2.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl hover:bg-slate-100 hover:border-slate-300 transition-colors flex items-center justify-center gap-1.5 shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <Eye class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Profile</span>
          </button>
          <button
            type="button"
            @click="openModal('assign', worker)"
            :disabled="!worker.isOwnDepartment || worker.accountStatus !== 'active'"
            :title="!worker.isOwnDepartment ? 'Officers can only manage workers in their own department.' : ''"
            class="min-h-[36px] py-2 px-2.5 bg-[#2563EB] text-white text-xs font-bold rounded-xl hover:bg-[#1E40AF] active:scale-[0.98] transition-all flex items-center justify-center gap-1.5 shadow-sm disabled:opacity-40 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
          >
            <Clipboard class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Assign</span>
          </button>
          <button
            type="button"
            @click="openModal('edit', worker)"
            :disabled="!worker.isOwnDepartment"
            :title="!worker.isOwnDepartment ? 'Officers can only manage workers in their own department.' : ''"
            class="min-h-[36px] py-2 px-2.5 bg-white border border-slate-200/90 text-slate-600 text-xs font-bold rounded-xl hover:bg-slate-100 hover:border-slate-300 transition-colors flex items-center justify-center gap-1.5 shadow-sm disabled:opacity-40 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <Edit class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Edit</span>
          </button>
          <button
            v-if="worker.accountStatus === 'active'"
            type="button"
            @click="openModal('deactivate', worker)"
            :disabled="!worker.isOwnDepartment"
            :title="!worker.isOwnDepartment ? 'Officers can only manage workers in their own department.' : ''"
            class="min-h-[36px] py-2 px-2.5 bg-red-50 text-red-600 text-xs font-bold rounded-xl hover:bg-red-100 transition-colors flex items-center justify-center gap-1.5 shadow-sm border border-red-200/70 disabled:opacity-40 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
          >
            <UserX class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Deactivate</span>
          </button>
          <button
            v-else
            type="button"
            @click="openModal('reactivate', worker)"
            :disabled="!worker.isOwnDepartment"
            :title="!worker.isOwnDepartment ? 'Officers can only manage workers in their own department.' : ''"
            class="min-h-[36px] py-2 px-2.5 bg-emerald-50 text-emerald-700 text-xs font-bold rounded-xl hover:bg-emerald-100 transition-colors flex items-center justify-center gap-1.5 shadow-sm border border-emerald-200/70 disabled:opacity-40 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-400/50"
          >
            <UserCheck class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Reactivate</span>
          </button>
        </div>
      </article>
    </section>

    <!-- Empty State -->
    <div
      v-else-if="!loadError"
      class="bg-white p-10 sm:p-14 rounded-2xl border border-slate-200/80 text-center shadow-sm"
    >
      <div class="w-14 h-14 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-4">
        <UserX class="w-7 h-7 text-slate-300" aria-hidden="true" />
      </div>
      <h3 class="text-base sm:text-lg font-extrabold text-slate-900 mb-1">No workers found</h3>
      <p class="text-slate-500 text-sm">Adjust your filters or search query to find workers.</p>
      <button
        type="button"
        @click="resetFilters"
        class="mt-4 min-h-[40px] px-5 py-2 bg-blue-50 text-[#2563EB] text-sm font-bold rounded-xl ring-1 ring-inset ring-blue-600/15 hover:bg-blue-100 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
      >
        Clear Filters
      </button>
    </div>

    <!-- Performance Dashboard & Table -->
    <section class="grid grid-cols-1 lg:grid-cols-3 gap-5 sm:gap-6 pt-1 items-stretch min-w-0">

      <!-- Global Performance Table -->
      <article class="lg:col-span-2 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden flex flex-col min-w-0">
        <div class="px-5 py-4 border-b border-slate-100 flex flex-wrap items-center justify-between gap-2">
          <h2 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <BadgeCheck class="w-4 h-4" />
            </span>
            <span>Top Performers (This Week)</span>
          </h2>
          <button
            type="button"
            class="text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            View Full Report
          </button>
        </div>

        <!-- Desktop & Tablet Table -->
        <div class="hidden sm:block table-scroll overflow-x-auto flex-1">
          <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
            <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold text-[11px] uppercase tracking-[0.06em]">
              <tr>
                <th scope="col" class="px-5 py-3">Worker</th>
                <th scope="col" class="px-5 py-3">Completed</th>
                <th scope="col" class="px-5 py-3">Avg Time</th>
                <th scope="col" class="px-5 py-3">Score</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 bg-white">
              <tr v-for="perf in performanceData" :key="perf.id" class="hover:bg-slate-50/80 transition-colors">
                <td class="px-5 py-3.5">
                  <div class="flex items-center gap-3">
                    <img :src="avatarUrl(perf.name)" :alt="perf.name" class="w-9 h-9 rounded-full object-cover ring-1 ring-slate-200/80 shrink-0" />
                    <div class="min-w-0">
                      <p class="font-bold text-slate-900 leading-tight truncate">{{ perf.name }}</p>
                      <p class="text-[11px] text-slate-500 mt-0.5 truncate">{{ perf.department }}</p>
                    </div>
                  </div>
                </td>
                <td class="px-5 py-3.5 text-slate-700 font-semibold tabular-nums">{{ perf.completed }} Tasks</td>
                <td class="px-5 py-3.5 text-slate-600 tabular-nums">{{ perf.avgTime }}</td>
                <td class="px-5 py-3.5">
                  <span v-if="perf.score != null" class="inline-flex px-2.5 py-0.5 bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20 font-bold text-xs rounded-full tabular-nums">
                    {{ perf.score }}/100
                  </span>
                  <span v-else class="inline-flex px-2.5 py-0.5 bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-500/15 font-bold text-xs rounded-full">
                    No ratings yet
                  </span>
                </td>
              </tr>
              <tr v-if="performanceData.length === 0">
                <td colspan="4" class="px-5 py-10 text-center text-slate-400 font-medium text-sm">
                  No completions in the last 7 days.
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Mobile Performer Cards -->
        <div class="sm:hidden divide-y divide-slate-100 flex-1">
          <div v-for="perf in performanceData" :key="perf.id" class="p-4 space-y-2.5">
            <div class="flex items-center justify-between gap-2.5">
              <div class="flex items-center gap-2.5 min-w-0">
                <img :src="avatarUrl(perf.name)" :alt="perf.name" class="w-9 h-9 rounded-full object-cover ring-1 ring-slate-200/80 shrink-0" />
                <div class="min-w-0">
                  <p class="font-bold text-sm text-slate-900 truncate">{{ perf.name }}</p>
                  <p class="text-[11px] text-slate-500 truncate">{{ perf.department }}</p>
                </div>
              </div>
              <span v-if="perf.score != null" class="inline-flex px-2 py-0.5 bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20 font-bold text-[11px] rounded-full tabular-nums shrink-0">
                {{ perf.score }}/100
              </span>
              <span v-else class="inline-flex px-2 py-0.5 bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-500/15 font-bold text-[10px] rounded-full shrink-0">
                No ratings yet
              </span>
            </div>
            <div class="flex items-center justify-between text-xs text-slate-600 pt-1 border-t border-slate-100">
              <span class="font-semibold tabular-nums">{{ perf.completed }} Tasks</span>
              <span class="tabular-nums">{{ perf.avgTime }}</span>
            </div>
          </div>
          <p v-if="performanceData.length === 0" class="px-4 py-8 text-center text-slate-400 text-sm font-medium">
            No completions in the last 7 days.
          </p>
        </div>
      </article>

      <!-- Global Completion Donut Card -->
      <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 flex flex-col min-w-0">
        <h2 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight mb-6">
          <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <PieChart class="w-4 h-4" />
          </span>
          <span>Overall Task Completion</span>
        </h2>

        <div class="flex-1 flex flex-col items-center justify-center">
          <div
            class="relative w-40 h-40 rounded-full flex items-center justify-center mb-6 shadow-inner"
            :style="`background: conic-gradient(#22C55E 0% ${completionPercent}%, #e2e8f0 ${completionPercent}% 100%);`"
          >
            <div class="w-[124px] h-[124px] bg-white rounded-full flex flex-col items-center justify-center shadow-sm ring-1 ring-slate-100">
              <span class="text-3xl font-extrabold text-slate-900 tracking-tight tabular-nums leading-none">{{ completionPercent }}%</span>
              <span class="text-[11px] text-slate-500 font-semibold mt-1">Completion Rate</span>
            </div>
          </div>

          <div class="w-full space-y-2.5">
            <div class="flex justify-between items-center text-sm p-2.5 rounded-xl bg-emerald-50/60 border border-emerald-100/80">
              <span class="flex items-center gap-2 text-slate-700 font-medium">
                <span class="w-2.5 h-2.5 rounded-full bg-[#22C55E] shrink-0" aria-hidden="true"></span>
                <span>Completed</span>
              </span>
              <span class="font-extrabold text-slate-900 tabular-nums">{{ completionSummary.completed.toLocaleString() }}</span>
            </div>
            <div class="flex justify-between items-center text-sm p-2.5 rounded-xl bg-slate-50/80 border border-slate-200/70">
              <span class="flex items-center gap-2 text-slate-700 font-medium">
                <span class="w-2.5 h-2.5 rounded-full bg-slate-300 shrink-0" aria-hidden="true"></span>
                <span>Pending / Dropped</span>
              </span>
              <span class="font-extrabold text-slate-900 tabular-nums">{{ completionSummary.pending.toLocaleString() }}</span>
            </div>
          </div>
        </div>
      </article>

    </section>

    <!-- Worker Profile Drawer -->
    <Teleport to="body">
      <div
        v-if="drawerOpen"
        class="fixed inset-0 z-50 bg-slate-950/45 backdrop-blur-[2px] flex justify-end animate-fade-in"
        @click="drawerOpen = false"
      >
        <div
          role="dialog"
          aria-modal="true"
          :aria-label="`${activeWorker.name} profile`"
          class="w-full max-w-2xl bg-white h-full shadow-2xl flex flex-col animate-slide-in"
          @click.stop
        >
          <!-- Drawer Header -->
          <div class="p-5 sm:p-6 border-b border-slate-100 flex justify-between items-start gap-3 bg-slate-50/80 shrink-0">
            <div class="flex items-start sm:items-center gap-3.5 sm:gap-5 min-w-0">
              <img
                :src="avatarUrl(activeWorker.name)"
                :alt="activeWorker.name"
                class="w-16 h-16 sm:w-20 sm:h-20 rounded-full object-cover ring-4 ring-white shadow-sm shrink-0 bg-blue-50"
              />
              <div class="min-w-0">
                <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight break-words leading-tight">
                  {{ activeWorker.name }}
                </h2>
                <p class="text-xs sm:text-sm text-slate-600 mt-0.5 mb-2.5 break-words">
                  {{ activeWorker.designation }} • {{ activeWorker.department }}
                </p>
                <div class="flex flex-wrap gap-2">
                  <span
                    :class="[
                      'px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase tracking-wider ring-1 ring-inset',
                      availabilityBadge(activeWorker.status)
                    ]"
                  >
                    {{ activeWorker.status }}
                  </span>
                  <span class="px-2.5 py-0.5 bg-slate-200/80 text-slate-700 rounded-full text-[11px] font-bold font-mono uppercase tracking-wider">
                    {{ activeWorker.id }}
                  </span>
                </div>
              </div>
            </div>
            <button
              type="button"
              @click="drawerOpen = false"
              aria-label="Close profile drawer"
              class="w-9 h-9 rounded-xl inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <!-- Drawer Scrollable Body -->
          <div class="flex-1 overflow-y-auto custom-scrollbar p-5 sm:p-6 space-y-6 sm:space-y-7">
            <div class="drawer-kpi-grid grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-3.5">
              <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 min-w-0">
                <p class="text-[11px] font-semibold text-slate-500 mb-1 truncate">Total Completed</p>
                <p class="text-xl font-extrabold text-slate-900 tabular-nums">{{ activeWorker.totalCompleted }}</p>
              </div>
              <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 min-w-0">
                <p class="text-[11px] font-semibold text-slate-500 mb-1 truncate">Avg Rating</p>
                <p class="text-xl font-extrabold text-slate-900 flex items-center gap-1.5 tabular-nums">
                  <Star class="w-4 h-4 text-amber-400 fill-amber-400 shrink-0" aria-hidden="true" />
                  <span>{{ activeWorker.rating }}</span>
                </p>
              </div>
              <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 min-w-0">
                <p class="text-[11px] font-semibold text-slate-500 mb-1 truncate">Avg Resol. Time</p>
                <p class="text-xl font-extrabold text-slate-900 tabular-nums">{{ activeWorker.avgResTime }}</p>
              </div>
              <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 min-w-0">
                <p class="text-[11px] font-semibold text-slate-500 mb-1 truncate">Perf. Score</p>
                <p class="text-xl font-extrabold text-emerald-600 tabular-nums">{{ activeWorker.perfScore }}/100</p>
              </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <h3 class="font-bold text-sm sm:text-base text-slate-900 mb-3.5 flex items-center gap-2">
                  <User class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                  <span>Contact &amp; Info</span>
                </h3>
                <div class="space-y-3 text-sm">
                  <div class="flex items-center gap-3 text-slate-700 min-w-0">
                    <Phone class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="tabular-nums break-all">{{ activeWorker.phone }}</span>
                  </div>
                  <div class="flex items-center gap-3 text-slate-700 min-w-0">
                    <Mail class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="break-all">{{ activeWorker.email }}</span>
                  </div>
                  <div class="flex items-center gap-3 text-slate-700 min-w-0">
                    <MapPin class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="break-words">{{ activeWorker.address || 'Not provided' }}</span>
                  </div>
                  <div class="flex items-center gap-3 text-slate-700 min-w-0">
                    <Calendar class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>{{ activeWorker.experience }} Years Experience</span>
                  </div>
                </div>
              </div>

              <div>
                <h3 class="font-bold text-sm sm:text-base text-slate-900 mb-3.5 flex items-center gap-2">
                  <Briefcase class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                  <span>Skills &amp; Expertise</span>
                </h3>
                <div class="flex flex-wrap gap-2">
                  <span
                    v-for="skill in activeWorker.skills"
                    :key="skill"
                    class="px-3 py-1 bg-blue-50 text-[#2563EB] text-xs font-bold rounded-full ring-1 ring-inset ring-blue-600/15"
                  >
                    {{ skill }}
                  </span>
                  <span v-if="!activeWorker.skills?.length" class="text-sm text-slate-400">Not tracked yet.</span>
                </div>
              </div>
            </div>

            <div>
              <h3 class="font-bold text-sm sm:text-base text-slate-900 mb-3.5 flex items-center gap-2">
                <Clipboard class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                <span>Current Assignments</span>
              </h3>

              <div class="border border-slate-200/80 rounded-xl overflow-hidden">
                <!-- Desktop Drawer Table -->
                <div class="hidden sm:block overflow-x-auto">
                  <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
                    <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold text-[11px] uppercase tracking-[0.06em]">
                      <tr>
                        <th scope="col" class="px-4 py-2.5">ID</th>
                        <th scope="col" class="px-4 py-2.5">Category</th>
                        <th scope="col" class="px-4 py-2.5">Priority</th>
                        <th scope="col" class="px-4 py-2.5">Status</th>
                      </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100 bg-white">
                      <tr v-for="task in activeWorker.currentAssignments" :key="task.id" class="hover:bg-slate-50/80">
                        <td class="px-4 py-3 font-mono text-xs font-semibold text-slate-900">{{ task.id }}</td>
                        <td class="px-4 py-3 text-slate-700 font-medium">{{ task.category }}</td>
                        <td class="px-4 py-3">
                          <span :class="`inline-flex text-[10px] font-bold px-2 py-0.5 rounded-full ring-1 ring-inset ${priorityBadge(task.priority)}`">
                            {{ task.priority }}
                          </span>
                        </td>
                        <td class="px-4 py-3">
                          <span :class="`inline-flex text-[10px] font-bold px-2 py-0.5 rounded-full uppercase ring-1 ring-inset ${statusBadgeColor(task.status)}`">
                            {{ task.status }}
                          </span>
                        </td>
                      </tr>
                      <tr v-if="!activeWorker.currentAssignments?.length">
                        <td colspan="4" class="px-4 py-6 text-center text-slate-400 text-sm font-medium">No active assignments</td>
                      </tr>
                    </tbody>
                  </table>
                </div>

                <!-- Mobile Drawer Cards -->
                <div class="sm:hidden divide-y divide-slate-100">
                  <div v-for="task in activeWorker.currentAssignments" :key="task.id" class="p-3.5 space-y-2">
                    <div class="flex items-center justify-between gap-2">
                      <span class="font-mono text-xs font-semibold text-slate-900">{{ task.id }}</span>
                      <span :class="`inline-flex text-[10px] font-bold px-2 py-0.5 rounded-full uppercase ring-1 ring-inset ${statusBadgeColor(task.status)}`">
                        {{ task.status }}
                      </span>
                    </div>
                    <div class="flex items-center justify-between gap-2 text-xs">
                      <span class="text-slate-700 font-medium truncate">{{ task.category }}</span>
                      <span :class="`inline-flex text-[10px] font-bold px-2 py-0.5 rounded-full ring-1 ring-inset shrink-0 ${priorityBadge(task.priority)}`">
                        {{ task.priority }}
                      </span>
                    </div>
                  </div>
                  <p v-if="!activeWorker.currentAssignments?.length" class="p-5 text-center text-slate-400 text-sm font-medium">
                    No active assignments
                  </p>
                </div>
              </div>
            </div>

            <div>
              <h3 class="font-bold text-sm sm:text-base text-slate-900 mb-3.5 flex items-center gap-2">
                <Activity class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                <span>Recent Activity</span>
              </h3>
              <div v-if="activeWorker.timeline?.length" class="relative pl-5 border-l-2 border-slate-100 space-y-5">
                <div v-for="(act, idx) in activeWorker.timeline" :key="idx" class="relative">
                  <div class="absolute -left-[25px] top-1 w-2.5 h-2.5 bg-[#2563EB] rounded-full ring-4 ring-white shadow-sm" aria-hidden="true"></div>
                  <p class="text-sm font-bold text-slate-900 leading-snug">{{ act.action }}</p>
                  <p class="text-[11px] text-slate-500 mt-0.5 font-medium tabular-nums">{{ act.date }} • {{ act.id }}</p>
                </div>
              </div>
              <p v-else class="text-sm text-slate-400">No recent activity recorded.</p>
            </div>
          </div>

          <!-- Drawer Footer -->
          <div class="p-4 sm:p-5 border-t border-slate-100 bg-white grid grid-cols-1 min-[340px]:grid-cols-2 gap-2.5 shrink-0">
            <button
              type="button"
              @click="openModal('edit', activeWorker)"
              class="min-h-[44px] py-2.5 px-4 border border-slate-200/90 text-slate-700 text-sm font-bold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Edit Details
            </button>
            <button
              type="button"
              @click="openModal('assign', activeWorker)"
              class="min-h-[44px] py-2.5 px-4 bg-[#2563EB] text-white text-sm font-bold rounded-xl hover:bg-[#1E40AF] active:scale-[0.98] transition-all shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
            >
              Assign New Task
            </button>
          </div>
        </div>
      </div>
    </Teleport>

    <!-- Modals (Teleported) -->
    <Teleport to="body">

      <!-- Edit Worker Modal -->
      <div
        v-if="activeModal === 'edit'"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Edit Worker Profile" class="bg-white rounded-2xl w-full max-w-lg shadow-2xl border border-slate-200/80 overflow-hidden flex flex-col max-h-[90vh]">
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center shrink-0">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Edit Worker Profile</h3>
            <button type="button" @click="closeModal" aria-label="Close modal" class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>
          <div class="p-5 sm:p-6 overflow-y-auto custom-scrollbar space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div class="sm:col-span-2">
                <label for="edit-worker-name" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Worker Name</label>
                <input
                  id="edit-worker-name"
                  v-model="modalForm.name"
                  type="text"
                  class="w-full h-10 px-3.5 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
              <div>
                <label for="edit-worker-dept" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Department</label>
                <div class="relative">
                  <select
                    id="edit-worker-dept"
                    disabled
                    title="Department changes go through the Department Applications approval flow."
                    v-model="modalForm.department"
                    class="w-full h-10 pl-3.5 pr-9 bg-slate-100 border border-slate-200 rounded-xl text-sm text-slate-400 cursor-not-allowed appearance-none"
                  >
                    <option>{{ modalForm.department }}</option>
                  </select>
                  <ChevronDown class="w-4 h-4 text-slate-300 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                </div>
              </div>
              <div>
                <label for="edit-worker-exp" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Experience (Years)</label>
                <input
                  id="edit-worker-exp"
                  disabled
                  title="Not tracked yet."
                  v-model="modalForm.experience"
                  type="text"
                  placeholder="Not tracked"
                  class="w-full h-10 px-3.5 bg-slate-100 border border-slate-200 rounded-xl text-sm text-slate-400 cursor-not-allowed"
                />
              </div>
              <div>
                <label for="edit-worker-phone" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Phone Number</label>
                <input
                  id="edit-worker-phone"
                  v-model="modalForm.phone"
                  type="text"
                  class="w-full h-10 px-3.5 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
              <div>
                <label for="edit-worker-status" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Availability</label>
                <div class="relative">
                  <select
                    id="edit-worker-status"
                    disabled
                    title="Calculated automatically from active tasks and account status."
                    v-model="modalForm.status"
                    class="w-full h-10 pl-3.5 pr-9 bg-slate-100 border border-slate-200 rounded-xl text-sm text-slate-400 cursor-not-allowed appearance-none"
                  >
                    <option>{{ modalForm.status }}</option>
                  </select>
                  <ChevronDown class="w-4 h-4 text-slate-300 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                </div>
              </div>
              <div class="sm:col-span-2">
                <label for="edit-worker-area" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Assigned Area</label>
                <input
                  id="edit-worker-area"
                  disabled
                  title="Not tracked yet."
                  v-model="modalForm.area"
                  type="text"
                  placeholder="Not tracked"
                  class="w-full h-10 px-3.5 bg-slate-100 border border-slate-200 rounded-xl text-sm text-slate-400 cursor-not-allowed"
                />
              </div>
            </div>
          </div>
          <p v-if="editError" class="text-xs sm:text-sm font-medium text-red-600 px-5 sm:px-6 pb-3">{{ editError }}</p>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex justify-end gap-2.5 shrink-0">
            <button type="button" @click="closeModal" class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 hover:bg-slate-200/70 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="submitEdit" :disabled="editSaving" class="min-h-[40px] px-5 py-2 text-sm font-bold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl shadow-sm transition-colors disabled:opacity-60">
              {{ editSaving ? 'Saving…' : 'Save Changes' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Assign Complaint Modal -->
      <div
        v-if="activeModal === 'assign'"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Direct Assignment" class="bg-white rounded-2xl w-full max-w-md shadow-2xl border border-slate-200/80 overflow-hidden flex flex-col max-h-[90vh]">
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center shrink-0">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Direct Assignment</h3>
            <button type="button" @click="closeModal" aria-label="Close modal" class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>
          <div class="p-5 sm:p-6 overflow-y-auto custom-scrollbar space-y-4">
            <div v-if="modalContextWorker" class="flex items-center gap-3 p-3 bg-blue-50/70 border border-blue-100/90 rounded-xl">
              <img :src="avatarUrl(modalContextWorker.name)" :alt="modalContextWorker.name" class="w-10 h-10 rounded-full object-cover ring-2 ring-white shrink-0" />
              <div class="min-w-0">
                <p class="font-bold text-slate-900 text-sm leading-tight truncate">Assigning to: {{ modalContextWorker.name }}</p>
                <p class="text-xs text-slate-600 truncate mt-0.5">{{ modalContextWorker.department }}</p>
              </div>
            </div>
            <div v-else>
              <label for="assign-worker-select" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Worker</label>
              <div class="relative">
                <select
                  id="assign-worker-select"
                  v-model="assignForm.workerId"
                  class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                >
                  <option value="" disabled>Select a worker in your department…</option>
                  <option v-for="w in ownDepartmentWorkers" :key="w.rawId" :value="w.rawId">{{ w.name }} ({{ w.status }})</option>
                </select>
                <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
            </div>
            <div>
              <label for="assign-complaint-id" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Complaint ID</label>
              <div class="relative">
                <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  id="assign-complaint-id"
                  v-model="assignForm.complaintQuery"
                  type="text"
                  placeholder="e.g. CMP-00042 or 42"
                  class="w-full h-10 pl-10 pr-4 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
              <p v-if="assignForm.matchedComplaint" class="text-xs font-medium text-emerald-700 mt-1.5">
                Found: {{ assignForm.matchedComplaint.title }} ({{ assignForm.matchedComplaint.status }})
              </p>
            </div>
            <div>
              <label for="assign-deadline" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Deadline</label>
              <input
                id="assign-deadline"
                v-model="assignForm.deadline"
                type="date"
                class="w-full h-10 px-3.5 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>
            <div>
              <label for="assign-notes" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Assignment Notes</label>
              <textarea
                id="assign-notes"
                v-model="assignForm.notes"
                rows="3"
                placeholder="Add optional instructions..."
                class="w-full p-3 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
              ></textarea>
            </div>
            <p v-if="assignError" class="text-xs sm:text-sm font-medium text-red-600">{{ assignError }}</p>
          </div>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex justify-end gap-2.5 shrink-0">
            <button type="button" @click="closeModal" class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 hover:bg-slate-200/70 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="submitAssignment" :disabled="assignSubmitting" class="min-h-[40px] px-5 py-2 text-sm font-bold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl shadow-sm transition-colors disabled:opacity-60">
              {{ assignSubmitting ? 'Assigning…' : 'Assign Task' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Deactivate Worker Modal -->
      <div
        v-if="activeModal === 'deactivate'"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 bg-slate-950/60 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Deactivate Worker" class="bg-white rounded-2xl w-full max-w-sm shadow-2xl border border-slate-200/80 overflow-hidden">
          <div class="p-6 text-center">
            <div class="w-14 h-14 bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
              <AlertTriangle class="w-7 h-7" aria-hidden="true" />
            </div>
            <h3 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight mb-2">Deactivate Worker?</h3>
            <p class="text-sm text-slate-600 leading-relaxed mb-5">
              Are you sure you want to deactivate <strong class="text-slate-900">{{ modalContextWorker?.name }}</strong>? They will not be able to receive new assignments.
            </p>

            <div class="text-left mb-4">
              <label for="deactivate-reason" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Reason for Deactivation</label>
              <div class="relative">
                <select
                  id="deactivate-reason"
                  v-model="statusReason"
                  class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-red-500 rounded-xl text-sm text-slate-800 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-red-500/10 transition-all"
                >
                  <option value="">Select a reason...</option>
                  <option>Vacation / On Leave</option>
                  <option>Inactive</option>
                  <option>Transferred</option>
                  <option>Other</option>
                </select>
                <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
            </div>
            <p v-if="statusError" class="text-xs sm:text-sm font-medium text-red-600 text-left">{{ statusError }}</p>
          </div>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex gap-2.5">
            <button type="button" @click="closeModal" class="flex-1 min-h-[42px] py-2.5 text-sm font-bold text-slate-700 bg-white border border-slate-300/90 hover:bg-slate-100 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="submitStatusChange('suspended')" :disabled="statusSubmitting" class="flex-1 min-h-[42px] py-2.5 text-sm font-bold text-white bg-red-600 hover:bg-red-700 rounded-xl shadow-sm transition-colors disabled:opacity-60">
              {{ statusSubmitting ? 'Saving…' : 'Deactivate' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Reactivate Worker Modal -->
      <div
        v-if="activeModal === 'reactivate'"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 bg-slate-950/60 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Reactivate Worker" class="bg-white rounded-2xl w-full max-w-sm shadow-2xl border border-slate-200/80 overflow-hidden">
          <div class="p-6 text-center">
            <div class="w-14 h-14 bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
              <UserCheck class="w-7 h-7" aria-hidden="true" />
            </div>
            <h3 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight mb-2">Reactivate Worker?</h3>
            <p class="text-sm text-slate-600 leading-relaxed mb-4">
              <strong class="text-slate-900">{{ modalContextWorker?.name }}</strong> will be able to receive new assignments again.
            </p>
            <p v-if="statusError" class="text-xs sm:text-sm font-medium text-red-600 text-left">{{ statusError }}</p>
          </div>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex gap-2.5">
            <button type="button" @click="closeModal" class="flex-1 min-h-[42px] py-2.5 text-sm font-bold text-slate-700 bg-white border border-slate-300/90 hover:bg-slate-100 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="submitStatusChange('active')" :disabled="statusSubmitting" class="flex-1 min-h-[42px] py-2.5 text-sm font-bold text-white bg-emerald-600 hover:bg-emerald-700 rounded-xl shadow-sm transition-colors disabled:opacity-60">
              {{ statusSubmitting ? 'Saving…' : 'Reactivate' }}
            </button>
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
  Users, User, UserCheck, UserX, BadgeCheck, Briefcase, Clipboard,
  Phone, Mail, MapPin, Calendar, Clock, BarChart, PieChart,
  Star, Edit, Search, Download, UserPlus, Eye, AlertTriangle, X, Activity,
  ChevronRight, ChevronDown, AlertCircle, Loader2, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const loading = ref(true)
const loadError = ref('')

const drawerOpen = ref(false)
const drawerLoading = ref(false)
const activeModal = ref(null)
const activeWorker = ref({})
const modalContextWorker = ref(null)
const modalForm = reactive({})

const filters = reactive({
  search: '',
  department: 'All',
  availability: 'All',
  experience: 'All',
  sort: 'Name'
})

// --- Real data (loaded from the API) ---
const workers = ref([])
const performanceData = ref([])
const completionSummary = ref({ completed: 0, pending: 0 })
const ownDepartmentId = ref(null)
const ownDepartmentName = ref(null)

const statistics = ref([
  { title: 'Total Workers', value: 0, icon: Users, iconBg: 'bg-blue-50', iconColor: 'text-[#2563EB]' },
  { title: 'Available', value: 0, icon: UserCheck, iconBg: 'bg-emerald-50', iconColor: 'text-emerald-600' },
  { title: 'Busy', value: 0, icon: Briefcase, iconBg: 'bg-amber-50', iconColor: 'text-amber-600' },
  { title: 'Offline/Leave', value: 0, icon: UserX, iconBg: 'bg-slate-100', iconColor: 'text-slate-600' },
  { title: 'Completed Today', value: 0, icon: BadgeCheck, iconBg: 'bg-emerald-50', iconColor: 'text-emerald-600' },
  { title: 'Pending Tasks', value: 0, icon: Clipboard, iconBg: 'bg-amber-50', iconColor: 'text-amber-600' },
  { title: 'Avg Rating', value: '—', icon: Star, iconBg: 'bg-amber-50', iconColor: 'text-amber-500' },
  { title: 'Avg Resol. Time', value: '—', icon: Clock, iconBg: 'bg-purple-50', iconColor: 'text-purple-600' }
])

const departmentOptions = computed(() => {
  const names = new Set(workers.value.map(w => w.department).filter(Boolean))
  return [...names].sort()
})

const ownDepartmentWorkers = computed(() =>
  workers.value.filter(w => w.isOwnDepartment && w.accountStatus === 'active')
)

const completionPercent = computed(() => {
  const total = completionSummary.value.completed + completionSummary.value.pending
  return total ? Math.round((completionSummary.value.completed / total) * 100) : 0
})

const avatarUrl = (name) =>
  `https://ui-avatars.com/api/?name=${encodeURIComponent(name || 'Worker')}&background=2563EB&color=fff&size=200`

// --- Load everything from GET /officer/workers ---
async function loadWorkers() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/officer/workers`, { headers: authHeaders() })
    workers.value = data.workers || []
    performanceData.value = data.topPerformers || []
    completionSummary.value = data.completionSummary || { completed: 0, pending: 0 }
    ownDepartmentId.value = data.ownDepartmentId ?? null
    ownDepartmentName.value = data.ownDepartmentName ?? null

    const s = data.statistics || {}
    statistics.value = [
      { title: 'Total Workers', value: s.totalWorkers ?? 0, icon: Users, iconBg: 'bg-blue-50', iconColor: 'text-[#2563EB]' },
      { title: 'Available', value: s.available ?? 0, icon: UserCheck, iconBg: 'bg-emerald-50', iconColor: 'text-emerald-600' },
      { title: 'Busy', value: s.busy ?? 0, icon: Briefcase, iconBg: 'bg-amber-50', iconColor: 'text-amber-600' },
      { title: 'Offline/Leave', value: s.offline ?? 0, icon: UserX, iconBg: 'bg-slate-100', iconColor: 'text-slate-600' },
      { title: 'Completed Today', value: s.completedToday ?? 0, icon: BadgeCheck, iconBg: 'bg-emerald-50', iconColor: 'text-emerald-600' },
      { title: 'Pending Tasks', value: s.pendingTasks ?? 0, icon: Clipboard, iconBg: 'bg-amber-50', iconColor: 'text-amber-600' },
      { title: 'Avg Rating', value: s.avgRating ?? '—', icon: Star, iconBg: 'bg-amber-50', iconColor: 'text-amber-500' },
      { title: 'Avg Resol. Time', value: s.avgResTimeHours != null ? `${s.avgResTimeHours}h` : '—', icon: Clock, iconBg: 'bg-purple-50', iconColor: 'text-purple-600' }
    ]
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load workers.'
  } finally {
    loading.value = false
  }
}

// --- Computed & Methods ---

const filteredWorkers = computed(() => {
  let result = workers.value.filter(w => {
    const q = filters.search.toLowerCase()
    const matchSearch = !filters.search ||
      w.name.toLowerCase().includes(q) ||
      w.id.toLowerCase().includes(q) ||
      (w.department || '').toLowerCase().includes(q)
    const matchDept = filters.department === 'All' || w.department === filters.department
    const matchAvail = filters.availability === 'All' || w.status === filters.availability
    // Experience isn't tracked yet, so this filter never excludes anyone.
    return matchSearch && matchDept && matchAvail
  })

  if (filters.sort === 'Name') result.sort((a, b) => a.name.localeCompare(b.name))
  if (filters.sort === 'Performance') result.sort((a, b) => (b.perfScore ?? -1) - (a.perfScore ?? -1))
  if (filters.sort === 'Tasks Completed') result.sort((a, b) => b.totalCompleted - a.totalCompleted)
  if (filters.sort === 'Availability') {
    const order = { 'Available': 1, 'Busy': 2, 'Offline': 3, 'On Leave': 4 }
    result.sort((a, b) => order[a.status] - order[b.status])
  }

  return result
})

const resetFilters = () => {
  filters.search = ''
  filters.department = 'All'
  filters.availability = 'All'
  filters.experience = 'All'
}

const availabilityBadge = (status) => {
  if (status === 'Available') return 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
  if (status === 'Busy') return 'bg-amber-50 text-amber-700 ring-amber-600/20'
  if (status === 'Offline') return 'bg-slate-100 text-slate-600 ring-slate-500/20'
  return 'bg-red-50 text-red-700 ring-red-600/20'
}

const workloadColor = (pending, total) => {
  if (total === 0) return 'bg-slate-200'
  const ratio = pending / total
  if (ratio > 0.7) return 'bg-red-500'
  if (ratio > 0.3) return 'bg-amber-400'
  return 'bg-emerald-500'
}

const priorityBadge = (priority) => {
  const map = {
    'Emergency': 'bg-red-50 text-red-700 ring-red-600/20',
    'High': 'bg-orange-50 text-orange-700 ring-orange-600/20',
    'Medium': 'bg-blue-50 text-blue-700 ring-blue-600/20',
    'Low': 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
  return map[priority] || 'bg-slate-100 text-slate-600 ring-slate-500/20'
}

const statusBadgeColor = (status) => {
  const map = {
    'Assigned': 'bg-purple-50 text-purple-700 ring-purple-600/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

// --- Drawer (Profile) ---
async function openDrawer(worker) {
  drawerOpen.value = true
  drawerLoading.value = true
  activeWorker.value = worker
  try {
    const { data } = await axios.get(`${API_BASE}/officer/workers/${worker.rawId}`, { headers: authHeaders() })
    activeWorker.value = data.worker
  } catch (err) {
    // Keep the card-level data showing; drawer still usable, just less detail.
  } finally {
    drawerLoading.value = false
  }
}

// --- Edit modal ---
const editSaving = ref(false)
const editError = ref('')

const openModal = (type, worker = null) => {
  modalContextWorker.value = worker
  activeModal.value = type
  editError.value = ''
  assignError.value = ''
  statusError.value = ''
  statusReason.value = ''
  if (type === 'edit' && worker) {
    Object.assign(modalForm, {
      name: worker.name,
      department: worker.department,
      experience: worker.experience,
      phone: worker.phone,
      status: worker.status,
      area: worker.area
    })
  }
  if (type === 'assign') {
    assignForm.workerId = ''
    assignForm.complaintQuery = ''
    assignForm.matchedComplaint = null
    assignForm.deadline = ''
    assignForm.notes = ''
  }
}

const closeModal = () => {
  activeModal.value = null
  modalContextWorker.value = null
}

async function submitEdit() {
  if (!modalContextWorker.value) return
  editSaving.value = true
  editError.value = ''
  try {
    await axios.patch(`${API_BASE}/officer/workers/${modalContextWorker.value.rawId}`, {
      name: modalForm.name,
      phone: modalForm.phone,
    }, { headers: authHeaders() })
    closeModal()
    await loadWorkers()
  } catch (err) {
    editError.value = err.response?.data?.message || 'Failed to save changes.'
  } finally {
    editSaving.value = false
  }
}

// --- Assign modal ---
const assignForm = reactive({ workerId: '', complaintQuery: '', matchedComplaint: null, deadline: '', notes: '' })
const assignSubmitting = ref(false)
const assignError = ref('')

async function resolveComplaint() {
  const query = assignForm.complaintQuery.trim().replace(/^CMP-?0*/i, '')
  if (!query) return null
  try {
    const { data } = await axios.get(`${API_BASE}/officer/complaints/${query}`, { headers: authHeaders() })
    return data.complaint
  } catch (err) {
    return null
  }
}

async function submitAssignment() {
  assignError.value = ''
  const workerId = modalContextWorker.value?.rawId || assignForm.workerId
  if (!workerId) {
    assignError.value = 'Please select a worker.'
    return
  }
  if (!assignForm.complaintQuery.trim()) {
    assignError.value = 'Please enter a complaint ID.'
    return
  }
  assignSubmitting.value = true
  try {
    const complaint = await resolveComplaint()
    if (!complaint) {
      assignError.value = 'Could not find that complaint, or it is not one of your assigned complaints.'
      return
    }
    await axios.patch(`${API_BASE}/officer/complaints/${complaint.rawId || complaint.id}/assign-worker`, {
      worker_id: workerId,
      expectedCompletionDate: assignForm.deadline || undefined,
      notes: assignForm.notes || undefined,
    }, { headers: authHeaders() })
    closeModal()
    await loadWorkers()
  } catch (err) {
    assignError.value = err.response?.data?.message || 'Failed to assign this task.'
  } finally {
    assignSubmitting.value = false
  }
}

// --- Deactivate / Reactivate ---
const statusSubmitting = ref(false)
const statusError = ref('')
const statusReason = ref('')

async function submitStatusChange(targetStatus) {
  if (!modalContextWorker.value) return
  statusSubmitting.value = true
  statusError.value = ''
  try {
    await axios.patch(`${API_BASE}/officer/workers/${modalContextWorker.value.rawId}/status`, {
      status: targetStatus,
      reason: statusReason.value,
    }, { headers: authHeaders() })
    closeModal()
    await loadWorkers()
  } catch (err) {
    statusError.value = err.response?.data?.message || 'Failed to update this worker.'
  } finally {
    statusSubmitting.value = false
  }
}

const handleKeydown = (event) => {
  if (event.key === 'Escape') {
    if (activeModal.value) closeModal()
    else if (drawerOpen.value) drawerOpen.value = false
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  loadWorkers()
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

/* Single-column KPI cards on very small phones (320px), 8-col row on wide desktop (1360px+) */
@media (max-width: 349px) {
  .stats-grid,
  .drawer-kpi-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}

@media (min-width: 1360px) {
  .stats-grid {
    grid-template-columns: repeat(8, minmax(0, 1fr));
  }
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

/* Custom Scrollbar */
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