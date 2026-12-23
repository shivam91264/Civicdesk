<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <!-- Header & Breadcrumbs -->
      <header class="mb-6 sm:mb-8 flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div class="min-w-0">
          <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
            <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
            <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="text-slate-900 font-semibold">Department Management</span>
          </nav>
          <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
            Department Management
          </h1>
          <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
            Manage civic departments, assign department heads, and monitor departmental performance.
          </p>
        </div>
        <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 self-start md:self-auto max-w-full sm:shrink-0">
          <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
            <Calendar class="w-3.5 h-3.5" aria-hidden="true" />
          </div>
          <span class="text-xs sm:text-sm font-medium text-slate-700 leading-snug tabular-nums">{{ currentDate }}</span>
        </div>
      </header>

      <!-- Loading / Error Banners -->
      <div
        v-if="isLoading"
        class="mb-6 px-4 py-3 bg-white border border-slate-200/80 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] flex items-center gap-3 text-sm font-medium text-slate-600"
      >
        <div class="w-4 h-4 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin shrink-0" aria-hidden="true"></div>
        <span>Loading departments...</span>
      </div>
      <div
        v-else-if="errorMessage && !activeModal"
        role="alert"
        class="mb-6 px-4 py-3 text-sm font-medium text-red-700 bg-red-50/90 border border-red-200/90 rounded-2xl shadow-[0_1px_2px_rgba(220,38,38,0.05)] flex items-start sm:items-center gap-2.5"
      >
        <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5 sm:mt-0" aria-hidden="true" />
        <span class="break-words">{{ errorMessage }}</span>
      </div>

      <!-- Top Statistics Grid -->
      <section class="mb-6 sm:mb-8 grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-6 gap-3 sm:gap-4" aria-label="Department Statistics">
        <div
          v-for="(stat, index) in topStats"
          :key="index"
          class="bg-white p-3.5 sm:p-4 lg:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-slate-300/90 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 flex flex-col min-w-0 group"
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

      <!-- Quick Actions & Insights -->
      <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-6 sm:mb-8">
        <!-- Quick Actions -->
        <section class="xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
          <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
            <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
              <Zap class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Quick Actions</h2>
          </div>
          <div class="grid grid-cols-2 sm:grid-cols-4 xl:grid-cols-2 gap-3 flex-1">
            <button
              type="button"
              @click="openModal('add')"
              class="group flex flex-col items-center justify-center gap-2.5 p-3.5 sm:p-4 min-h-[96px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
            >
              <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-600 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                <Plus class="w-5 h-5" aria-hidden="true" />
              </span>
              <span class="text-xs font-semibold text-center leading-snug break-words">Add Dept</span>
            </button>
            <button
              type="button"
              @click="openModal('assign')"
              class="group flex flex-col items-center justify-center gap-2.5 p-3.5 sm:p-4 min-h-[96px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
            >
              <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-600 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                <UserCog class="w-5 h-5" aria-hidden="true" />
              </span>
              <span class="text-xs font-semibold text-center leading-snug break-words">Assign Head</span>
            </button>
            <button
              type="button"
              class="group flex flex-col items-center justify-center gap-2.5 p-3.5 sm:p-4 min-h-[96px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
            >
              <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-600 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                <BarChart3 class="w-5 h-5" aria-hidden="true" />
              </span>
              <span class="text-xs font-semibold text-center leading-snug break-words">Analytics</span>
            </button>
            <button
              type="button"
              class="group flex flex-col items-center justify-center gap-2.5 p-3.5 sm:p-4 min-h-[96px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
            >
              <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-600 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                <ClipboardList class="w-5 h-5" aria-hidden="true" />
              </span>
              <span class="text-xs font-semibold text-center leading-snug break-words">Reports</span>
            </button>
          </div>
        </section>

        <!-- Quick Insights -->
        <section class="xl:col-span-2 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
          <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
            <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
              <Lightbulb class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Quick Insights</h2>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 flex-1">
            <div
              v-for="(insight, index) in quickInsights"
              :key="index"
              class="p-4 rounded-xl border border-slate-200/70 bg-slate-50/70 hover:bg-slate-50 hover:border-slate-300/80 transition-colors flex items-center justify-between gap-3 min-w-0"
            >
              <div class="min-w-0">
                <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-1 leading-snug break-words">
                  {{ insight.label }}
                </p>
                <p class="text-sm font-semibold text-slate-900 leading-snug break-words">
                  {{ insight.department }}
                </p>
              </div>
              <div class="text-right shrink-0">
                <span class="inline-block text-base sm:text-lg font-bold text-[#2563EB] bg-blue-50/90 border border-blue-100 px-2.5 py-1 rounded-lg tabular-nums">
                  {{ insight.value }}
                </span>
              </div>
            </div>
          </div>
        </section>
      </div>

      <!-- Charts Section -->
      <section class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-6 sm:mb-8">
        <div class="xl:col-span-2 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
          <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
            <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
              <TrendingUp class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Complaints by Department</h2>
          </div>
          <div class="relative h-64 sm:h-72 w-full min-w-0">
            <canvas ref="barChartRef"></canvas>
          </div>
        </div>
        <div class="xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
          <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
            <div class="w-8 h-8 rounded-lg bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
              <Target class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Performance Metrics</h2>
          </div>
          <div class="relative h-64 sm:h-72 w-full min-w-0 flex justify-center">
            <canvas ref="radarChartRef"></canvas>
          </div>
        </div>
      </section>

      <!-- Search & Filter Section -->
      <section class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 flex flex-col xl:flex-row gap-3 xl:items-center">
        <div class="w-full xl:flex-1 xl:min-w-[260px] relative min-w-0">
          <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search departments, heads, IDs..."
            class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
          />
        </div>
        <div class="w-full xl:w-auto xl:shrink-0 grid grid-cols-1 sm:grid-cols-[1fr_1fr_auto] gap-3">
          <select
            v-model="filterStatus"
            aria-label="Filter by status"
            class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] xl:min-w-[164px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
          >
            <option value="All">All Statuses</option>
            <option value="Active">Active</option>
            <option value="Inactive">Inactive</option>
            <option value="High Workload">High Workload</option>
          </select>
          <select
            v-model="sortBy"
            aria-label="Sort departments"
            class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] xl:min-w-[186px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
          >
            <option value="Name">Sort by Name</option>
            <option value="Score">Sort by Performance</option>
            <option value="Complaints">Sort by Complaints</option>
          </select>
          <button
            type="button"
            @click="resetFilters"
            class="inline-flex items-center justify-center gap-1.5 px-4 py-2.5 min-h-[42px] text-sm font-semibold text-slate-600 bg-slate-50/80 border border-slate-200 hover:bg-slate-100 hover:text-slate-900 hover:border-slate-300 rounded-xl transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Reset</span>
          </button>
        </div>
      </section>

      <!-- Department Table (Tablet & Desktop) -->
      <section class="hidden md:block bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden mb-6 sm:mb-8 min-w-0">
        <div class="overflow-x-auto custom-scrollbar">
          <table class="w-full text-left border-collapse min-w-[820px]">
            <thead>
              <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                <th class="px-5 py-3.5 whitespace-nowrap">ID &amp; Department</th>
                <th class="px-4 py-3.5 whitespace-nowrap">Dept. Head</th>
                <th class="px-4 py-3.5 text-center whitespace-nowrap">Officers</th>
                <th class="px-4 py-3.5 text-center whitespace-nowrap">Complaints (P/R)</th>
                <th class="px-4 py-3.5 text-center whitespace-nowrap">Score</th>
                <th class="px-4 py-3.5 whitespace-nowrap">Status</th>
                <th class="px-5 py-3.5 text-right whitespace-nowrap">Actions</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 text-sm">
              <tr
                v-for="dept in sortedAndFilteredDepartments"
                :key="dept.id"
                class="hover:bg-slate-50/80 transition-colors group"
              >
                <td class="px-5 py-3.5">
                  <div class="flex items-center gap-3 min-w-0">
                    <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                      <Building2 class="w-5 h-5" aria-hidden="true" />
                    </div>
                    <div class="min-w-0">
                      <p class="font-semibold text-slate-900 leading-snug">{{ dept.name }}</p>
                      <span class="inline-block font-mono text-[11px] font-semibold text-slate-500 bg-slate-100 px-1.5 py-0.5 rounded mt-0.5">
                        {{ dept.code }}
                      </span>
                    </div>
                  </div>
                </td>
                <td class="px-4 py-3.5 text-slate-700 font-medium">{{ dept.head }}</td>
                <td class="px-4 py-3.5 text-center text-slate-700 font-medium tabular-nums">{{ dept.officers }}</td>
                <td class="px-4 py-3.5 text-center whitespace-nowrap tabular-nums">
                  <span class="text-red-600 font-semibold">{{ dept.pending }}</span>
                  <span class="text-slate-300 mx-1">/</span>
                  <span class="text-emerald-600 font-semibold">{{ dept.resolved }}</span>
                </td>
                <td class="px-4 py-3.5 text-center whitespace-nowrap">
                  <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold tabular-nums', getScoreClass(dept.score)]">
                    {{ dept.score }}%
                  </span>
                </td>
                <td class="px-4 py-3.5 whitespace-nowrap">
                  <span :class="['px-2.5 py-1 rounded-full text-[11px] font-semibold inline-flex items-center gap-1.5 w-max', getStatusClass(dept.status)]">
                    <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                    {{ dept.status }}
                  </span>
                </td>
                <td class="px-5 py-3.5 text-right whitespace-nowrap">
                  <div class="flex items-center justify-end gap-1">
                    <button
                      type="button"
                      @click="openDrawer(dept)"
                      class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                      title="View Details"
                      aria-label="View Details"
                    >
                      <Eye class="w-4 h-4" />
                    </button>
                    <button
                      type="button"
                      @click="openModal('edit', dept)"
                      class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-amber-600 hover:bg-amber-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
                      title="Edit"
                      aria-label="Edit"
                    >
                      <Pencil class="w-4 h-4" />
                    </button>
                    <button
                      type="button"
                      @click="openModal('delete', dept)"
                      class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                      title="Delete"
                      aria-label="Delete"
                    >
                      <Trash2 class="w-4 h-4" />
                    </button>
                  </div>
                </td>
              </tr>
              <tr v-if="sortedAndFilteredDepartments.length === 0">
                <td colspan="7" class="px-6 py-12 text-center">
                  <div class="w-11 h-11 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-3">
                    <Search class="w-5 h-5" aria-hidden="true" />
                  </div>
                  <p class="text-sm font-medium text-slate-500">No departments found matching your criteria.</p>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- Department Cards (Mobile only) -->
      <section class="md:hidden space-y-3.5 mb-6">
        <article
          v-for="dept in sortedAndFilteredDepartments"
          :key="dept.id"
          class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 space-y-3.5 min-w-0"
        >
          <div class="flex justify-between items-start gap-2.5">
            <div class="flex items-center gap-3 min-w-0">
              <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Building2 class="w-5 h-5" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <h3 class="font-semibold text-sm text-slate-900 leading-snug break-words">{{ dept.name }}</h3>
                <span class="inline-block font-mono text-[10px] font-semibold text-slate-500 bg-slate-100 px-1.5 py-0.5 rounded mt-0.5 break-all">
                  {{ dept.code }}
                </span>
              </div>
            </div>
            <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold inline-flex items-center gap-1 shrink-0', getStatusClass(dept.status)]">
              <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
              {{ dept.status }}
            </span>
          </div>

          <div class="grid grid-cols-2 gap-2.5 text-sm">
            <div class="bg-slate-50/80 border border-slate-200/70 p-2.5 rounded-xl min-w-0">
              <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Head</p>
              <p class="text-xs font-semibold text-slate-900 truncate">{{ dept.head }}</p>
            </div>
            <div class="bg-slate-50/80 border border-slate-200/70 p-2.5 rounded-xl min-w-0">
              <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Score</p>
              <p :class="['text-xs font-bold tabular-nums', getScoreTextClass(dept.score)]">{{ dept.score }}%</p>
            </div>
            <div class="bg-slate-50/80 border border-slate-200/70 p-2.5 rounded-xl min-w-0">
              <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Officers</p>
              <p class="text-xs font-semibold text-slate-900 tabular-nums">{{ dept.officers }}</p>
            </div>
            <div class="bg-slate-50/80 border border-slate-200/70 p-2.5 rounded-xl min-w-0">
              <p class="text-[10px] font-semibold text-slate-400 uppercase tracking-wider mb-0.5">Complaints</p>
              <p class="text-xs font-semibold text-slate-900 tabular-nums">
                <span class="text-red-600">{{ dept.pending }}</span>
                <span class="text-slate-300 mx-1">/</span>
                <span class="text-emerald-600">{{ dept.resolved }}</span>
              </p>
            </div>
          </div>

          <div class="flex gap-2 pt-1">
            <button
              type="button"
              @click="openDrawer(dept)"
              class="flex-1 py-2 px-3 min-h-[38px] bg-blue-50/80 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 rounded-xl text-xs font-semibold hover:bg-blue-100/80 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              View
            </button>
            <button
              type="button"
              @click="openModal('edit', dept)"
              class="flex-1 py-2 px-3 min-h-[38px] bg-white text-slate-700 border border-slate-200 rounded-xl text-xs font-semibold hover:bg-slate-50 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Edit
            </button>
            <button
              type="button"
              @click="openModal('delete', dept)"
              class="px-3 py-2 min-h-[38px] min-w-[40px] inline-flex items-center justify-center bg-white text-red-600 border border-red-200/90 rounded-xl hover:bg-red-50 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
              title="Delete"
              aria-label="Delete"
            >
              <Trash2 class="w-4 h-4" />
            </button>
          </div>
        </article>

        <div
          v-if="sortedAndFilteredDepartments.length === 0"
          class="bg-white rounded-2xl border border-slate-200/80 px-4 py-12 text-center"
        >
          <div class="w-10 h-10 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-2.5">
            <Search class="w-5 h-5" aria-hidden="true" />
          </div>
          <p class="text-sm font-medium text-slate-500">No departments found matching your criteria.</p>
        </div>
      </section>

      <!-- Bottom Grid: Performance Bars & Timeline -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-2">
        <!-- Department Performance Bars -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-4 sm:p-6 min-w-0">
          <div class="flex items-center gap-2.5 mb-5">
            <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
              <BarChart3 class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Performance Breakdown</h2>
          </div>
          <div class="space-y-4">
            <div v-for="dept in departments.slice(0, 5)" :key="dept.id" class="min-w-0">
              <div class="flex justify-between items-baseline gap-3 text-sm mb-1.5">
                <span class="font-medium text-slate-700 truncate">{{ dept.name }}</span>
                <span class="font-bold text-slate-900 tabular-nums shrink-0">{{ dept.score }}%</span>
              </div>
              <div class="w-full bg-slate-100 rounded-full h-2 overflow-hidden">
                <div
                  class="bg-[#2563EB] h-2 rounded-full transition-all duration-500 ease-out"
                  :style="{ width: `${Math.min(100, Math.max(0, Number(dept.score) || 0))}%` }"
                ></div>
              </div>
            </div>
          </div>
        </section>

        <!-- Recent Activities Timeline -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-4 sm:p-6 min-w-0">
          <div class="flex items-center gap-2.5 mb-5">
            <div class="w-8 h-8 rounded-lg bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
              <Activity class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Recent Activities</h2>
          </div>
          <div class="relative border-l-2 border-slate-200/80 ml-2 space-y-5 py-1">
            <div v-for="activity in recentActivities" :key="activity.id" class="relative pl-5 min-w-0">
              <span class="absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 border-[#2563EB] ring-4 ring-white"></span>
              <div class="flex flex-col sm:flex-row sm:justify-between sm:items-baseline gap-0.5 sm:gap-3 mb-0.5">
                <h4 class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ activity.action }}</h4>
                <span class="text-[11px] font-medium text-slate-400 whitespace-nowrap shrink-0 tabular-nums">{{ activity.date }}</span>
              </div>
              <p class="text-xs sm:text-sm text-slate-500 leading-relaxed break-words">{{ activity.description }}</p>
              <p class="text-xs text-[#2563EB] mt-1 font-semibold">By {{ activity.admin }}</p>
            </div>
          </div>
        </section>
      </div>
    </main>
  </div>

  <!-- Department Details Drawer -->
  <Teleport to="body">
    <Transition name="drawer" :duration="260">
      <div
        v-if="isDrawerOpen && selectedDept"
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
          <div class="p-5 sm:p-6 border-b border-slate-100 flex justify-between items-start gap-3 bg-slate-50/70 shrink-0">
            <div class="flex items-center gap-3.5 min-w-0">
              <div class="w-11 h-11 rounded-xl bg-[#2563EB] text-white shadow-sm flex items-center justify-center shrink-0">
                <Building2 class="w-5 h-5" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <h2 id="slide-over-title" class="text-lg sm:text-xl font-bold text-slate-900 leading-snug break-words">
                  {{ selectedDept.name }}
                </h2>
                <span class="inline-block font-mono text-[11px] font-semibold text-[#2563EB] bg-blue-50 border border-blue-100 px-2 py-0.5 rounded-md mt-1 break-all">
                  {{ selectedDept.code }}
                </span>
              </div>
            </div>
            <button
              type="button"
              @click="closeDrawer"
              aria-label="Close department details"
              class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-5 h-5" />
            </button>
          </div>

          <!-- Drawer Body -->
          <div class="flex-1 overflow-y-auto p-5 sm:p-6 custom-scrollbar space-y-6">
            <!-- Department Head Section -->
            <div>
              <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-3">Department Head</h3>
              <div class="flex items-center gap-3.5 p-4 rounded-xl border border-slate-200/70 bg-slate-50/70 min-w-0">
                <img
                  :src="selectedDept.headAvatar"
                  alt="Avatar"
                  class="w-14 h-14 rounded-full object-cover ring-2 ring-white shadow-sm bg-slate-200 shrink-0"
                />
                <div class="min-w-0">
                  <p class="font-semibold text-slate-900 leading-snug break-words">{{ selectedDept.head }}</p>
                  <p class="text-xs sm:text-sm text-slate-500 flex items-start gap-1.5 mt-1 min-w-0">
                    <Mail class="w-3.5 h-3.5 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                    <span class="break-all">{{ selectedDept.headEmail }}</span>
                  </p>
                  <p class="text-xs sm:text-sm text-slate-500 flex items-center gap-1.5 mt-1 tabular-nums">
                    <Phone class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="break-words">{{ selectedDept.headPhone }}</span>
                  </p>
                </div>
              </div>
            </div>

            <!-- Quick Stats -->
            <div>
              <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-3">Department Metrics</h3>
              <div class="grid grid-cols-2 gap-3">
                <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/70 text-center">
                  <p class="text-[11px] font-medium text-slate-500 mb-1">Assigned Officers</p>
                  <p class="text-lg font-bold text-slate-900 tabular-nums">{{ selectedDept.officers }}</p>
                </div>
                <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/70 text-center">
                  <p class="text-[11px] font-medium text-slate-500 mb-1">Field Workers</p>
                  <p class="text-lg font-bold text-slate-900 tabular-nums">{{ selectedDept.workers }}</p>
                </div>
                <div class="p-3.5 bg-red-50/80 rounded-xl border border-red-200/70 text-center">
                  <p class="text-[11px] font-medium text-red-600 mb-1">Pending Complaints</p>
                  <p class="text-lg font-bold text-red-700 tabular-nums">{{ selectedDept.pending }}</p>
                </div>
                <div class="p-3.5 bg-emerald-50/80 rounded-xl border border-emerald-200/70 text-center">
                  <p class="text-[11px] font-medium text-emerald-600 mb-1">Resolved (Total)</p>
                  <p class="text-lg font-bold text-emerald-700 tabular-nums">{{ selectedDept.resolved }}</p>
                </div>
              </div>
            </div>

            <!-- Additional Info -->
            <div>
              <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-3">Details</h3>
              <ul class="divide-y divide-slate-100 rounded-xl border border-slate-200/70 bg-white px-4 text-sm">
                <li class="flex justify-between items-center gap-3 py-3">
                  <span class="text-slate-500">Status</span>
                  <span :class="['font-semibold text-right', getStatusTextClass(selectedDept.status)]">{{ selectedDept.status }}</span>
                </li>
                <li class="flex justify-between items-center gap-3 py-3">
                  <span class="text-slate-500">Performance Score</span>
                  <span class="font-bold text-slate-900 tabular-nums">{{ selectedDept.score }}%</span>
                </li>
                <li class="flex justify-between items-center gap-3 py-3">
                  <span class="text-slate-500">Avg Resolution Time</span>
                  <span class="font-medium text-slate-900 tabular-nums text-right">{{ selectedDept.avgTime }}</span>
                </li>
                <li class="flex justify-between items-center gap-3 py-3">
                  <span class="text-slate-500">Created Date</span>
                  <span class="font-medium text-slate-900 tabular-nums text-right">{{ selectedDept.created }}</span>
                </li>
              </ul>
            </div>
          </div>

          <!-- Drawer Footer -->
          <div class="p-4 border-t border-slate-100 bg-slate-50/70 grid grid-cols-1 min-[340px]:grid-cols-2 gap-2.5 shrink-0">
            <button
              type="button"
              @click="openModal('edit', selectedDept)"
              class="py-2.5 px-4 min-h-[42px] bg-white border border-slate-200 text-slate-700 font-semibold text-sm rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Edit Details
            </button>
            <button
              type="button"
              @click="openModal('assign')"
              class="py-2.5 px-4 min-h-[42px] bg-[#2563EB] text-white font-semibold text-sm rounded-xl hover:bg-[#1E40AF] transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              Reassign Head
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>

  <!-- Modals Overlay Container -->
  <Teleport to="body">
    <Transition name="modal" :duration="220">
      <div
        v-if="activeModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-3.5 sm:p-4 font-sans"
        role="dialog"
        aria-modal="true"
      >
        <div
          class="modal-backdrop fixed inset-0 bg-slate-900/50 backdrop-blur-[2px]"
          @click="closeModal"
        ></div>

        <!-- 1. Add/Edit Department Modal -->
        <div
          v-if="activeModal === 'add' || activeModal === 'edit'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-lg max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="p-4 sm:p-5 border-b border-slate-100 bg-slate-50/80 flex items-center justify-between gap-3">
            <div class="flex items-center gap-3 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Building2 class="w-5 h-5" aria-hidden="true" />
              </div>
              <h2 class="text-lg sm:text-xl font-bold text-slate-900 leading-snug truncate">
                {{ activeModal === 'add' ? 'Create New Department' : 'Edit Department' }}
              </h2>
            </div>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <form @submit.prevent="saveDepartment" class="p-4 sm:p-6 space-y-4">
            <div
              v-if="errorMessage"
              role="alert"
              class="flex items-start gap-2 text-xs sm:text-sm font-medium text-red-700 bg-red-50/90 border border-red-200/90 rounded-xl px-3.5 py-2.5"
            >
              <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="break-words">{{ errorMessage }}</span>
            </div>

            <div>
              <label for="dept-name" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">
                Department Name
              </label>
              <input
                id="dept-name"
                v-model="deptForm.name"
                type="text"
                required
                class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
                placeholder="e.g. Garbage Management"
              />
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label for="dept-code" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">
                  Department Code
                </label>
                <input
                  id="dept-code"
                  v-model="deptForm.code"
                  type="text"
                  required
                  class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-mono text-slate-800 placeholder:text-slate-400 placeholder:font-sans focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
                  placeholder="e.g. DEPT-GM"
                />
              </div>
              <div>
                <label for="dept-status" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">
                  Status
                </label>
                <select
                  id="dept-status"
                  v-model="deptForm.status"
                  class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
                >
                  <option>Active</option>
                  <option>Inactive</option>
                  <option>Under Maintenance</option>
                </select>
              </div>
            </div>
            <div>
              <label for="dept-desc" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">
                Description
              </label>
              <textarea
                id="dept-desc"
                v-model="deptForm.description"
                rows="3"
                class="w-full px-3.5 py-2.5 bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none resize-y min-h-[90px] custom-scrollbar transition-all"
                placeholder="Brief description of responsibilities..."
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
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl transition-colors shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                <span>{{ isSubmitting ? 'Saving...' : (activeModal === 'add' ? 'Create Department' : 'Save Changes') }}</span>
              </button>
            </div>
          </form>
        </div>

        <!-- 2. Assign Head Modal -->
        <div
          v-if="activeModal === 'assign'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-md max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="p-4 sm:p-5 border-b border-slate-100 bg-slate-50/80 flex items-center justify-between gap-3">
            <div class="flex items-center gap-3 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <UserCog class="w-5 h-5" aria-hidden="true" />
              </div>
              <h2 class="text-lg sm:text-xl font-bold text-slate-900 leading-snug truncate">
                Assign Department Head
              </h2>
            </div>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <form @submit.prevent="assignHead" class="p-4 sm:p-6 space-y-4">
            <div
              v-if="errorMessage"
              role="alert"
              class="flex items-start gap-2 text-xs sm:text-sm font-medium text-red-700 bg-red-50/90 border border-red-200/90 rounded-xl px-3.5 py-2.5"
            >
              <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="break-words">{{ errorMessage }}</span>
            </div>

            <div>
              <label for="assign-dept" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">
                Select Department
              </label>
              <select
                id="assign-dept"
                v-model="assignForm.departmentId"
                required
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
              >
                <option value="" disabled>Choose a department</option>
                <option v-for="dept in departments" :key="dept.id" :value="dept.id">{{ dept.name }}</option>
              </select>
            </div>
            <div>
              <label for="assign-officer" class="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-1.5">
                Select Officer
              </label>
              <select
                id="assign-officer"
                v-model="assignForm.officerId"
                required
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm font-medium text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
              >
                <option value="" disabled>Choose an officer</option>
                <option v-for="officer in eligibleHeads" :key="officer.id" :value="officer.id">
                  {{ officer.name }}{{ officer.currentDepartment ? ` (Current: ${officer.currentDepartment})` : '' }}
                </option>
              </select>
              <p v-if="eligibleHeads.length === 0" class="text-xs text-slate-500 mt-1.5">
                No active officers available to assign.
              </p>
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
                class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl transition-colors shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                <span>{{ isSubmitting ? 'Assigning...' : 'Assign Head' }}</span>
              </button>
            </div>
          </form>
        </div>

        <!-- 3. Delete Confirmation Modal -->
        <div
          v-if="activeModal === 'delete'"
          class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-sm p-5 sm:p-6 text-center max-h-[90vh] overflow-y-auto custom-scrollbar"
        >
          <div class="w-14 h-14 bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <AlertTriangle class="w-7 h-7" aria-hidden="true" />
          </div>
          <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-2">Delete Department?</h2>
          <p class="text-sm text-slate-600 leading-relaxed mb-4 break-words">
            Are you sure you want to delete <strong class="font-semibold text-slate-900">{{ targetDept?.name }}</strong>?
          </p>
          <div class="text-xs font-medium text-red-700 bg-red-50/90 border border-red-200/80 rounded-xl p-3 mb-5 leading-relaxed">
            Warning: Departments with active complaints or assigned officers cannot be deleted.
          </div>
          <div
            v-if="errorMessage"
            role="alert"
            class="mb-4 text-xs sm:text-sm font-medium text-red-700 bg-red-50/90 border border-red-200/90 rounded-xl px-3.5 py-2.5 text-left flex items-start gap-2"
          >
            <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
            <span class="break-words">{{ errorMessage }}</span>
          </div>
          <div class="flex flex-col-reverse min-[340px]:flex-row justify-center gap-2.5">
            <button
              type="button"
              @click="closeModal"
              class="flex-1 px-5 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 hover:border-slate-300 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Cancel
            </button>
            <button
              type="button"
              @click="confirmDeleteDepartment"
              :disabled="isSubmitting"
              class="flex-1 px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-red-600 hover:bg-red-700 rounded-xl transition-colors shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/50 focus-visible:ring-offset-1"
            >
              <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
              <span>{{ isSubmitting ? 'Deleting...' : 'Delete' }}</span>
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  Building2, Users, UserCog, ClipboardList, BarChart3,
  Calendar, Zap, Plus, Search, Eye, Pencil, Trash2,
  X, Mail, Phone, AlertTriangle, Lightbulb, Activity, CheckCircle,
  ChevronRight, RotateCcw, TrendingUp, Target
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

// Presentation lookup — backend sends {key: value}, we attach icon/color here.
const STAT_META = {
  total_departments:            { label: 'Total Departments',  icon: Building2,     colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  active_departments:           { label: 'Active Depts',       icon: CheckCircle,   colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  departments_without_officers: { label: 'Depts w/o Officers', icon: AlertTriangle, colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-amber-600' },
  active_complaints:            { label: 'Active Complaints',  icon: ClipboardList, colorClass: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         textClass: 'text-red-600' },
  total_officers:               { label: 'Total Officers',     icon: Users,         colorClass: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',   textClass: 'text-[#1E40AF]' },
  avg_resolution:               { label: 'Avg Resolution',     icon: Activity,      colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   textClass: 'text-purple-600' },
};
const STAT_ORDER = ['total_departments', 'active_departments', 'departments_without_officers', 'active_complaints', 'total_officers', 'avg_resolution'];

// Layout State
const isDrawerOpen = ref(false);
const selectedDept = ref(null);
const activeModal = ref(null);
const targetDept = ref(null);
const isLoading = ref(false);
const isSubmitting = ref(false);
const errorMessage = ref('');
let drawerCloseTimer = null;

const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });

// Live data — populated from the backend
const topStats = ref([]);
const quickInsights = ref([]);
const departments = ref([]);
const recentActivities = ref([]);
const eligibleHeads = ref([]);

// Charts
const barChartRef = ref(null);
const radarChartRef = ref(null);
let barChart = null;
let radarChart = null;

const syncBarChart = () => {
  if (!barChart) return;
  barChart.data.labels = departments.value.map(d => d.name);
  barChart.data.datasets[0].data = departments.value.map(d => d.resolved);
  barChart.data.datasets[1].data = departments.value.map(d => d.pending);
  barChart.update();
};

const fetchDepartments = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/departments`, authHeaders());
    departments.value = data.departments;
    topStats.value = STAT_ORDER
      .filter(key => key in data.top_stats)
      .map(key => ({ ...STAT_META[key], value: data.top_stats[key] }));
    quickInsights.value = data.quick_insights;
    recentActivities.value = data.recent_activities;
    syncBarChart();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to load departments.';
  } finally {
    isLoading.value = false;
  }
};

const fetchEligibleHeads = async () => {
  try {
    const { data } = await axios.get(`${API_BASE}/departments/eligible-heads`, authHeaders());
    eligibleHeads.value = data.officers;
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to load eligible officers.';
  }
};

// Search & Filter State
const searchQuery = ref('');
const filterStatus = ref('All');
const sortBy = ref('Name');

const sortedAndFilteredDepartments = computed(() => {
  let result = departments.value;

  // Filter by Search
  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase();
    result = result.filter(d =>
      d.name.toLowerCase().includes(q) ||
      d.head.toLowerCase().includes(q) ||
      d.code.toLowerCase().includes(q)
    );
  }

  // Filter by Status
  if (filterStatus.value !== 'All') {
    result = result.filter(d => d.status === filterStatus.value);
  }

  // Sort
  result = [...result].sort((a, b) => {
    if (sortBy.value === 'Name') return a.name.localeCompare(b.name);
    if (sortBy.value === 'Score') return b.score - a.score;
    if (sortBy.value === 'Complaints') return (b.pending + b.resolved) - (a.pending + a.resolved);
    return 0;
  });

  return result;
});

const resetFilters = () => {
  searchQuery.value = '';
  filterStatus.value = 'All';
  sortBy.value = 'Name';
};

// UI Helpers
const getScoreClass = (score) => {
  if (score >= 90) return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
  if (score >= 80) return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
  if (score === 0) return 'bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-500/15';
  return 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
};
const getScoreTextClass = (score) => {
  if (score >= 90) return 'text-emerald-600';
  if (score >= 80) return 'text-amber-600';
  if (score === 0) return 'text-slate-400';
  return 'text-red-600';
};
const getStatusClass = (status) => {
  switch (status) {
    case 'Active': return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
    case 'Inactive': return 'bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/20';
    case 'High Workload': return 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
    default: return 'bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20';
  }
};
const getStatusTextClass = (status) => {
  if (status === 'Active') return 'text-emerald-600';
  if (status === 'Inactive') return 'text-slate-500';
  return 'text-red-600';
};

// Actions
const openDrawer = (dept) => {
  if (drawerCloseTimer) {
    clearTimeout(drawerCloseTimer);
    drawerCloseTimer = null;
  }
  selectedDept.value = dept;
  isDrawerOpen.value = true;
};
const closeDrawer = () => {
  isDrawerOpen.value = false;
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  drawerCloseTimer = setTimeout(() => {
    selectedDept.value = null;
    drawerCloseTimer = null;
  }, 260);
};

// Add/Edit form state
const deptForm = ref({ name: '', code: '', description: '', status: 'Active' });
// Assign-head form state
const assignForm = ref({ departmentId: '', officerId: '' });

const openModal = (type, dept = null) => {
  activeModal.value = type;
  if (dept) targetDept.value = dept;

  if (type === 'add') {
    deptForm.value = { name: '', code: '', description: '', status: 'Active' };
  } else if (type === 'edit' && dept) {
    deptForm.value = { name: dept.name, code: dept.code, description: dept.description || '', status: dept.rawStatus };
  } else if (type === 'assign') {
    assignForm.value = { departmentId: dept ? dept.id : '', officerId: '' };
    if (eligibleHeads.value.length === 0) fetchEligibleHeads();
  }
};
const closeModal = () => {
  activeModal.value = null;
  targetDept.value = null;
  errorMessage.value = '';
};

const handleKeydown = (e) => {
  if (e.key !== 'Escape') return;
  if (activeModal.value) {
    if (!isSubmitting.value) closeModal();
  } else if (isDrawerOpen.value) {
    closeDrawer();
  }
};

const saveDepartment = async () => {
  isSubmitting.value = true;
  errorMessage.value = '';
  try {
    if (activeModal.value === 'add') {
      await axios.post(`${API_BASE}/departments`, deptForm.value, authHeaders());
    } else if (activeModal.value === 'edit' && targetDept.value) {
      await axios.put(`${API_BASE}/departments/${targetDept.value.id}`, deptForm.value, authHeaders());
    }
    closeModal();
    await fetchDepartments();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to save department.';
  } finally {
    isSubmitting.value = false;
  }
};

const confirmDeleteDepartment = async () => {
  if (!targetDept.value) return;
  isSubmitting.value = true;
  errorMessage.value = '';
  try {
    await axios.delete(`${API_BASE}/departments/${targetDept.value.id}`, authHeaders());
    closeModal();
    await fetchDepartments();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to delete department.';
  } finally {
    isSubmitting.value = false;
  }
};

const assignHead = async () => {
  if (!assignForm.value.departmentId || !assignForm.value.officerId) {
    errorMessage.value = 'Select both a department and an officer.';
    return;
  }
  isSubmitting.value = true;
  errorMessage.value = '';
  try {
    await axios.patch(
      `${API_BASE}/departments/${assignForm.value.departmentId}/assign-head`,
      { officerId: assignForm.value.officerId },
      authHeaders()
    );
    closeModal();
    await fetchDepartments();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to assign department head.';
  } finally {
    isSubmitting.value = false;
  }
};

onMounted(async () => {
  window.addEventListener('keydown', handleKeydown);
  await fetchDepartments();

  // Bar Chart: Complaints by Dept — built from the live department list
  if (barChartRef.value) {
    barChart = new Chart(barChartRef.value, {
      type: 'bar',
      data: {
        labels: departments.value.map(d => d.name),
        datasets: [
          {
            label: 'Resolved',
            data: departments.value.map(d => d.resolved),
            backgroundColor: '#22C55E',
            borderRadius: 6,
            maxBarThickness: 44,
          },
          {
            label: 'Pending',
            data: departments.value.map(d => d.pending),
            backgroundColor: '#EF4444',
            borderRadius: 6,
            maxBarThickness: 44,
          }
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
              font: { family: 'Inter, sans-serif', size: 11 },
              maxRotation: 25,
              autoSkipPadding: 8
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
  }

  // Radar Chart: Performance — the backend doesn't expose a Speed/Quality/
  // Satisfaction/Efficiency/Response breakdown yet, so this stays illustrative
  // until that endpoint exists. Swap in real data once it's available.
  if (radarChartRef.value) {
    radarChart = new Chart(radarChartRef.value, {
      type: 'radar',
      data: {
        labels: ['Speed', 'Quality', 'Satisfaction', 'Efficiency', 'Response'],
        datasets: [{
          label: 'Platform Average',
          data: [85, 90, 88, 82, 95],
          backgroundColor: 'rgba(37, 99, 235, 0.16)',
          borderColor: '#2563EB',
          pointBackgroundColor: '#FFFFFF',
          pointBorderColor: '#2563EB',
          pointBorderWidth: 2,
          pointRadius: 3.5,
          pointHoverRadius: 5,
          borderWidth: 2,
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          r: {
            min: 40,
            max: 100,
            ticks: { display: false },
            grid: { color: '#E2E8F0' },
            angleLines: { color: '#E2E8F0' },
            pointLabels: {
              color: '#475569',
              font: { family: 'Inter, sans-serif', size: 11, weight: '500' }
            }
          }
        },
        plugins: {
          legend: { display: false },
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
  }
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  if (barChart) barChart.destroy();
  if (radarChart) radarChart.destroy();
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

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