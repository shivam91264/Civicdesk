<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Dashboard Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <!-- Header & Breadcrumbs -->
      <header class="mb-6 flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div class="min-w-0">
          <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
            <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
            <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="text-slate-900 font-semibold">Announcements</span>
          </nav>
          <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
            Announcements
          </h1>
          <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
            Create, publish, schedule, and manage platform announcements for all users.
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
          @click="fetchAnnouncements"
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
        <p class="text-sm font-medium">Loading announcements…</p>
      </div>

      <template v-else>
        <!-- Top Statistics Grid -->
        <section class="mb-6 grid grid-cols-2 md:grid-cols-3 xl:grid-cols-6 gap-3 sm:gap-4">
          <div
            v-for="(stat, index) in topStats"
            :key="index"
            class="bg-white p-3.5 sm:p-4 lg:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col justify-between min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200"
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
              <span class="block text-[10px] sm:text-[11px] text-slate-500 font-semibold uppercase tracking-wide leading-snug break-words">
                {{ stat.label }}
              </span>
            </div>
          </div>
        </section>

        <!-- Quick Actions -->
        <section class="mb-6 grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-6 gap-2.5 sm:gap-3">
          <button
            @click="openModal('create')"
            class="flex items-center gap-2.5 sm:gap-3 px-3 sm:px-4 py-3 min-h-[52px] bg-[#2563EB] text-white rounded-xl hover:bg-[#1E40AF] active:scale-[0.98] transition-all shadow-sm font-semibold min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
          >
            <span class="w-8 h-8 rounded-lg bg-white/15 flex items-center justify-center shrink-0">
              <Megaphone class="w-4 h-4" aria-hidden="true" />
            </span>
            <span class="text-xs sm:text-sm leading-tight text-left truncate">Create New</span>
          </button>
          <button
            @click="openModal('create')"
            class="flex items-center gap-2.5 sm:gap-3 px-3 sm:px-4 py-3 min-h-[52px] bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] text-slate-700 rounded-xl hover:border-[#2563EB]/40 hover:bg-blue-50/60 hover:text-[#2563EB] active:scale-[0.98] transition-all font-semibold min-w-0 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="w-8 h-8 rounded-lg bg-slate-50 border border-slate-200/70 group-hover:bg-blue-100/70 group-hover:border-blue-200 flex items-center justify-center shrink-0 transition-colors">
              <Clock class="w-4 h-4 text-slate-500 group-hover:text-[#2563EB] transition-colors" aria-hidden="true" />
            </span>
            <span class="text-xs sm:text-sm leading-tight text-left truncate">Schedule</span>
          </button>
          <button
            @click="filters.status = 'Draft'; scrollTo('table')"
            class="flex items-center gap-2.5 sm:gap-3 px-3 sm:px-4 py-3 min-h-[52px] bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] text-slate-700 rounded-xl hover:border-slate-300 hover:bg-slate-50 active:scale-[0.98] transition-all font-semibold min-w-0 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
          >
            <span class="w-8 h-8 rounded-lg bg-slate-50 border border-slate-200/70 group-hover:bg-white flex items-center justify-center shrink-0 transition-colors">
              <FileText class="w-4 h-4 text-slate-500 group-hover:text-slate-700 transition-colors" aria-hidden="true" />
            </span>
            <span class="text-xs sm:text-sm leading-tight text-left truncate">Drafts</span>
          </button>
          <button
            @click="filters.status = 'Archived'; scrollTo('table')"
            class="flex items-center gap-2.5 sm:gap-3 px-3 sm:px-4 py-3 min-h-[52px] bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] text-slate-700 rounded-xl hover:border-amber-500/40 hover:bg-amber-50/50 hover:text-amber-700 active:scale-[0.98] transition-all font-semibold min-w-0 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
          >
            <span class="w-8 h-8 rounded-lg bg-slate-50 border border-slate-200/70 group-hover:bg-amber-100/70 group-hover:border-amber-200 flex items-center justify-center shrink-0 transition-colors">
              <Archive class="w-4 h-4 text-slate-500 group-hover:text-amber-600 transition-colors" aria-hidden="true" />
            </span>
            <span class="text-xs sm:text-sm leading-tight text-left truncate">Archived</span>
          </button>
          <button
            @click="scrollTo('analytics')"
            class="flex items-center gap-2.5 sm:gap-3 px-3 sm:px-4 py-3 min-h-[52px] bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] text-slate-700 rounded-xl hover:border-[#2563EB]/40 hover:bg-blue-50/60 hover:text-[#2563EB] active:scale-[0.98] transition-all font-semibold min-w-0 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="w-8 h-8 rounded-lg bg-slate-50 border border-slate-200/70 group-hover:bg-blue-100/70 group-hover:border-blue-200 flex items-center justify-center shrink-0 transition-colors">
              <BarChart3 class="w-4 h-4 text-slate-500 group-hover:text-[#2563EB] transition-colors" aria-hidden="true" />
            </span>
            <span class="text-xs sm:text-sm leading-tight text-left truncate">Analytics</span>
          </button>
          <button
            @click="scrollTo('templates')"
            class="flex items-center gap-2.5 sm:gap-3 px-3 sm:px-4 py-3 min-h-[52px] bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] text-slate-700 rounded-xl hover:border-[#2563EB]/40 hover:bg-blue-50/60 hover:text-[#2563EB] active:scale-[0.98] transition-all font-semibold min-w-0 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="w-8 h-8 rounded-lg bg-slate-50 border border-slate-200/70 group-hover:bg-blue-100/70 group-hover:border-blue-200 flex items-center justify-center shrink-0 transition-colors">
              <Copy class="w-4 h-4 text-slate-500 group-hover:text-[#2563EB] transition-colors" aria-hidden="true" />
            </span>
            <span class="text-xs sm:text-sm leading-tight text-left truncate">Templates</span>
          </button>
        </section>

        <!-- Insights & Pinned Split -->
        <section class="grid grid-cols-1 lg:grid-cols-2 gap-5 lg:gap-6 mb-6">
          <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-4 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-amber-50 text-[#F59E0B] ring-1 ring-inset ring-amber-500/15 flex items-center justify-center shrink-0">
                <TrendingUp class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Quick Insights
            </h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 flex-1">
              <div
                v-for="(insight, index) in quickInsights"
                :key="index"
                class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/60 flex flex-col justify-center min-w-0"
              >
                <p class="text-[10px] font-semibold text-slate-500 uppercase tracking-wide mb-1">{{ insight.label }}</p>
                <p class="font-bold text-slate-900 text-sm leading-snug break-words tabular-nums">{{ insight.value }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0">
            <h2 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-4 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-red-50 text-[#EF4444] ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
                <AlertTriangle class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Pinned & Critical
            </h2>
            <div class="flex-1 space-y-2.5 overflow-y-auto max-h-[260px] custom-scrollbar pr-0.5">
              <div
                v-if="pinnedAnnouncements.length === 0"
                class="h-full min-h-[116px] flex flex-col items-center justify-center text-center px-4 py-6 rounded-xl border border-dashed border-slate-200 bg-slate-50/60"
              >
                <Pin class="w-4 h-4 text-slate-300 mb-2" aria-hidden="true" />
                <p class="text-xs sm:text-sm text-slate-500 max-w-xs leading-relaxed">
                  Nothing pinned right now — pin an announcement from its details view.
                </p>
              </div>
              <div
                v-for="pin in pinnedAnnouncements"
                :key="pin.id"
                class="p-3.5 bg-red-50/70 border border-red-200/70 rounded-xl flex items-center justify-between gap-3 group hover:bg-red-50 hover:border-red-200 transition-colors"
              >
                <div class="flex items-start sm:items-center gap-3 min-w-0 flex-1">
                  <span class="relative flex h-2.5 w-2.5 shrink-0 mt-1.5 sm:mt-0" aria-hidden="true">
                    <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-60"></span>
                    <span class="relative inline-flex rounded-full h-2.5 w-2.5 bg-red-500"></span>
                  </span>
                  <div class="min-w-0">
                    <h4 class="font-semibold text-red-950 text-sm leading-snug break-words">{{ pin.title }}</h4>
                    <p class="text-xs text-red-700/90 font-medium mt-0.5 tabular-nums">{{ pin.audience }} • {{ pin.views }} views</p>
                  </div>
                </div>
                <button
                  @click="openDrawerById(pin.id)"
                  class="px-3 py-1.5 min-h-[34px] bg-white border border-red-200 text-red-600 text-xs font-semibold rounded-lg hover:bg-red-600 hover:text-white hover:border-red-600 transition-colors shadow-[0_1px_2px_rgba(220,38,38,0.08)] shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                >
                  Manage
                </button>
              </div>
            </div>
          </div>
        </section>

        <!-- Search & Filter Panel -->
        <section class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 flex flex-col gap-3.5">
          <div class="flex flex-col gap-3 w-full">
            <div class="w-full relative">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="filters.search"
                type="text"
                placeholder="Search title, category, author..."
                class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
              />
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-3">
              <select
                v-model="filters.status"
                aria-label="Filter by status"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Status</option>
                <option value="Published">Published</option>
                <option value="Scheduled">Scheduled</option>
                <option value="Draft">Draft</option>
                <option value="Archived">Archived</option>
              </select>
              <select
                v-model="filters.audience"
                aria-label="Filter by audience"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Audiences</option>
                <option value="All Users">All Users</option>
                <option value="Citizens">Citizens</option>
                <option value="Officers">Officers</option>
                <option value="Workers">Workers</option>
              </select>
              <select
                v-model="filters.priority"
                aria-label="Filter by priority"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Priorities</option>
                <option value="Emergency">Emergency</option>
                <option value="Critical">Critical</option>
                <option value="Important">Important</option>
                <option value="Normal">Normal</option>
              </select>
              <select
                v-model="filters.category"
                aria-label="Filter by category"
                class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="All">All Categories</option>
                <option value="Maintenance">Maintenance</option>
                <option value="Policy">Policy</option>
                <option value="Alert">Alert</option>
                <option value="Holiday">Holiday</option>
                <option value="General">General</option>
              </select>
              <select
                v-model="filters.sort"
                aria-label="Sort announcements"
                class="custom-select sm:col-span-2 md:col-span-2 lg:col-span-1 bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
              >
                <option value="Newest">Newest First</option>
                <option value="Oldest">Oldest First</option>
                <option value="Views">Most Viewed</option>
              </select>
            </div>
          </div>
          <div class="flex justify-end border-t border-slate-100 pt-3.5">
            <button
              @click="resetFilters"
              class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-4 py-2 min-h-[38px] bg-white text-slate-600 hover:text-slate-900 text-sm font-semibold border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/30"
            >
              <RotateCcw class="w-3.5 h-3.5" aria-hidden="true" />
              Reset
            </button>
          </div>
        </section>

        <!-- Announcements List Wrapper (shared scroll anchor for desktop & mobile) -->
        <div id="table" class="scroll-mt-4 mb-6 lg:mb-8">
          <!-- Announcements Data Table (Desktop) -->
          <section class="hidden lg:block bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0">
            <div class="overflow-x-auto custom-scrollbar">
              <table class="w-full text-left border-collapse min-w-[980px]">
                <thead>
                  <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                    <th class="px-5 py-3.5 whitespace-nowrap">ID & Title</th>
                    <th class="px-4 py-3.5 whitespace-nowrap">Category</th>
                    <th class="px-4 py-3.5 whitespace-nowrap">Audience</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Priority</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Status</th>
                    <th class="px-4 py-3.5 whitespace-nowrap">Dates (Pub / Exp)</th>
                    <th class="px-4 py-3.5 whitespace-nowrap text-center">Views</th>
                    <th class="px-5 py-3.5 whitespace-nowrap text-right">Actions</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-sm">
                  <tr
                    v-for="ann in filteredAnnouncements"
                    :key="ann.id"
                    class="hover:bg-slate-50/80 transition-colors group"
                  >
                    <td class="px-5 py-3.5 max-w-[280px]">
                      <p class="font-semibold text-slate-900 leading-snug break-words">{{ ann.title }}</p>
                      <p class="text-xs text-slate-500 mt-1 flex items-center flex-wrap gap-1.5">
                        <span class="font-mono font-medium text-[#2563EB] bg-blue-50/80 border border-blue-100 px-1.5 py-0.5 rounded text-[11px]">{{ ann.id }}</span>
                        <span>• By {{ ann.author }}</span>
                      </p>
                    </td>
                    <td class="px-4 py-3.5 whitespace-nowrap">
                      <span class="font-medium text-slate-700 text-[13px]">{{ ann.category }}</span>
                    </td>
                    <td class="px-4 py-3.5 whitespace-nowrap">
                      <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-md text-xs font-semibold', getAudienceBadge(ann.audience)]">
                        {{ ann.audience }}
                      </span>
                    </td>
                    <td class="px-4 py-3.5 text-center whitespace-nowrap">
                      <span :class="['inline-flex items-center px-2 py-0.5 rounded-md text-[10px] font-semibold uppercase tracking-wide', getPriorityBadge(ann.priority)]">
                        {{ ann.priority }}
                      </span>
                    </td>
                    <td class="px-4 py-3.5 text-center whitespace-nowrap">
                      <span :class="['px-2.5 py-1 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center justify-center gap-1.5', getStatusBadge(ann.status)]">
                        <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                        {{ ann.status }}
                      </span>
                    </td>
                    <td class="px-4 py-3.5 text-xs whitespace-nowrap tabular-nums">
                      <p class="text-slate-700 font-medium">{{ ann.publishDate }}</p>
                      <p class="text-slate-400 mt-0.5">{{ ann.expiryDate }}</p>
                    </td>
                    <td class="px-4 py-3.5 text-center whitespace-nowrap">
                      <span class="font-semibold text-slate-900 tabular-nums">{{ ann.views }}</span>
                    </td>
                    <td class="px-5 py-3.5 text-right whitespace-nowrap">
                      <div class="inline-flex items-center justify-end gap-1 opacity-75 group-hover:opacity-100 focus-within:opacity-100 transition-opacity">
                        <button
                          @click="openDrawer(ann)"
                          class="p-2 text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                          title="View"
                          aria-label="View"
                        >
                          <Eye class="w-4 h-4" />
                        </button>
                        <button
                          @click="openModal('edit', ann)"
                          class="p-2 text-slate-400 hover:text-slate-800 hover:bg-slate-100 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                          title="Edit"
                          aria-label="Edit"
                        >
                          <Pencil class="w-4 h-4" />
                        </button>
                        <button
                          v-if="ann.status !== 'Published'"
                          @click="quickPublish(ann)"
                          class="p-2 text-slate-400 hover:text-emerald-600 hover:bg-emerald-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
                          title="Publish"
                          aria-label="Publish"
                        >
                          <Send class="w-4 h-4" />
                        </button>
                        <button
                          v-if="ann.status !== 'Archived'"
                          @click="openModal('archive', ann)"
                          class="p-2 text-slate-400 hover:text-amber-600 hover:bg-amber-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
                          title="Archive"
                          aria-label="Archive"
                        >
                          <Archive class="w-4 h-4" />
                        </button>
                        <button
                          @click="openModal('delete', ann)"
                          class="p-2 text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                          title="Delete"
                          aria-label="Delete"
                        >
                          <Trash2 class="w-4 h-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                  <tr v-if="filteredAnnouncements.length === 0">
                    <td colspan="8" class="px-6 py-14 text-center">
                      <div class="w-11 h-11 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-3">
                        <Search class="w-5 h-5" aria-hidden="true" />
                      </div>
                      <p class="text-sm font-medium text-slate-500">No announcements match your filters.</p>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
            <!-- Pagination Placeholder -->
            <div class="px-5 py-3.5 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-3 text-sm text-slate-500 bg-slate-50/60">
              <span class="tabular-nums text-[13px]">
                Showing <strong class="font-semibold text-slate-700">1</strong> to <strong class="font-semibold text-slate-700">{{ filteredAnnouncements.length }}</strong> of <strong class="font-semibold text-slate-700">{{ announcements.length }}</strong>
              </span>
              <div class="flex items-center gap-1.5">
                <button class="inline-flex items-center gap-1 px-3 py-1.5 min-h-[34px] text-xs font-semibold text-slate-700 border border-slate-200 bg-white rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors shadow-[0_1px_2px_rgba(15,23,42,0.03)]">
                  Prev
                </button>
                <button class="px-3.5 py-1.5 min-h-[34px] text-xs font-semibold border border-[#2563EB] bg-[#2563EB] text-white rounded-lg shadow-sm tabular-nums">
                  1
                </button>
                <button class="inline-flex items-center gap-1 px-3 py-1.5 min-h-[34px] text-xs font-semibold text-slate-700 border border-slate-200 bg-white rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors shadow-[0_1px_2px_rgba(15,23,42,0.03)]">
                  Next
                </button>
              </div>
            </div>
          </section>

          <!-- Mobile & Tablet Announcement Cards -->
          <section class="lg:hidden grid grid-cols-1 md:grid-cols-2 gap-3.5">
            <div
              v-for="ann in filteredAnnouncements"
              :key="ann.id"
              class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-slate-300 transition-all flex flex-col justify-between min-w-0"
            >
              <div>
                <div class="flex justify-between items-start gap-2.5 mb-2.5">
                  <h3 class="font-semibold text-slate-900 text-sm leading-snug break-words min-w-0">{{ ann.title }}</h3>
                  <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5 shrink-0', getStatusBadge(ann.status)]">
                    <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                    {{ ann.status }}
                  </span>
                </div>
                <div class="flex flex-wrap gap-1.5 mb-3">
                  <span :class="['px-2 py-0.5 rounded-md text-[10px] font-semibold uppercase tracking-wide', getPriorityBadge(ann.priority)]">
                    {{ ann.priority }}
                  </span>
                  <span :class="['px-2 py-0.5 rounded-md text-[10px] font-semibold', getAudienceBadge(ann.audience)]">
                    {{ ann.audience }}
                  </span>
                  <span class="px-2 py-0.5 bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/10 rounded-md text-[10px] font-semibold">
                    {{ ann.category }}
                  </span>
                </div>
              </div>
              <div>
                <div class="text-xs text-slate-500 flex justify-between items-center gap-2 py-2.5 border-t border-slate-100 mb-3 tabular-nums">
                  <span class="truncate">Pub: {{ ann.publishDate }}</span>
                  <span class="font-semibold text-slate-900 flex items-center gap-1 shrink-0">
                    <Eye class="w-3.5 h-3.5 text-slate-400" aria-hidden="true" />
                    {{ ann.views }}
                  </span>
                </div>
                <div class="grid grid-cols-2 gap-2">
                  <button
                    @click="openDrawer(ann)"
                    class="w-full py-2 min-h-[40px] bg-blue-50/80 text-[#2563EB] rounded-xl text-sm font-semibold hover:bg-blue-100 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    View
                  </button>
                  <button
                    @click="openModal('edit', ann)"
                    class="w-full py-2 min-h-[40px] bg-white text-slate-700 border border-slate-200 rounded-xl text-sm font-semibold hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                  >
                    Edit
                  </button>
                </div>
              </div>
            </div>

            <div
              v-if="filteredAnnouncements.length === 0"
              class="md:col-span-2 text-center py-12 px-4 bg-white rounded-2xl border border-slate-200/80 text-slate-500"
            >
              <div class="w-10 h-10 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-2.5">
                <Search class="w-5 h-5" aria-hidden="true" />
              </div>
              <p class="text-sm font-medium">No announcements match your filters.</p>
            </div>
          </section>
        </div>

        <!-- Analytics Charts Grid -->
        <section id="analytics" class="grid grid-cols-1 md:grid-cols-2 2xl:grid-cols-4 gap-5 lg:gap-6 mb-6 lg:mb-8 scroll-mt-4">
          <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-5 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <LineChart class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Created by Month
            </h3>
            <div class="relative h-[220px] sm:h-[240px] w-full min-w-0">
              <canvas ref="viewsChartRef"></canvas>
            </div>
          </div>
          <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-5 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <PieChart class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Categories
            </h3>
            <div class="relative h-[220px] sm:h-[240px] w-full min-w-0 flex items-center justify-center">
              <canvas ref="categoryChartRef"></canvas>
            </div>
          </div>
          <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-5 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <BarChart3 class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Audience Spl.
            </h3>
            <div class="relative h-[220px] sm:h-[240px] w-full min-w-0">
              <canvas ref="audienceChartRef"></canvas>
            </div>
          </div>
          <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider mb-5 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <PieChart class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Priority Dist.
            </h3>
            <div class="relative h-[220px] sm:h-[240px] w-full min-w-0 flex items-center justify-center">
              <canvas ref="priorityChartRef"></canvas>
            </div>
          </div>
        </section>

        <!-- Bottom Grid: Activity, Templates -->
        <section class="grid grid-cols-1 xl:grid-cols-2 gap-5 lg:gap-6 mb-2">
          <!-- Recent Activity -->
          <div class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col h-[400px] min-w-0">
            <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider pb-4 mb-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Activity class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Recent Activity
            </h3>
            <div class="flex-1 overflow-y-auto custom-scrollbar pr-1.5">
              <div v-if="recentActivity.length === 0" class="h-full flex items-center justify-center text-sm text-slate-400">
                No activity yet.
              </div>
              <div v-else class="relative border-l-2 border-slate-200/80 ml-3 space-y-5 py-1">
                <div v-for="act in recentActivity" :key="act.id" class="relative pl-5 min-w-0">
                  <span :class="`absolute -left-[9px] top-0.5 w-4 h-4 rounded-full bg-white border-2 ring-4 ring-white ${act.color}`"></span>
                  <div class="flex flex-wrap justify-between items-baseline gap-x-2 gap-y-0.5 mb-1">
                    <h4 class="text-xs font-bold text-slate-900 break-words min-w-0">{{ act.action }}</h4>
                    <span class="text-[10px] text-slate-400 font-medium shrink-0 tabular-nums">{{ act.time }}</span>
                  </div>
                  <p class="text-xs text-slate-500 leading-relaxed break-words">{{ act.desc }}</p>
                  <p class="text-[11px] text-[#2563EB] font-semibold mt-1 break-words">Admin: {{ act.admin }}</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Templates -->
          <div id="templates" class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col h-[400px] min-w-0 scroll-mt-4">
            <h3 class="text-xs font-bold text-slate-700 uppercase tracking-wider pb-4 mb-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Copy class="w-3.5 h-3.5" aria-hidden="true" />
              </span>
              Templates
            </h3>
            <div class="flex-1 overflow-y-auto custom-scrollbar space-y-2.5 pr-1.5">
              <div
                v-for="tpl in templates"
                :key="tpl.name"
                class="p-3.5 bg-slate-50/70 hover:bg-white border border-slate-200/70 hover:border-[#2563EB]/40 rounded-xl transition-all group flex justify-between items-center gap-3"
              >
                <div class="min-w-0">
                  <h4 class="font-semibold text-slate-900 text-sm leading-snug group-hover:text-[#2563EB] transition-colors break-words">
                    {{ tpl.name }}
                  </h4>
                  <p class="text-xs text-slate-500 mt-0.5">{{ tpl.category }}</p>
                </div>
                <button
                  @click="useTemplate(tpl)"
                  class="px-3.5 py-1.5 min-h-[34px] bg-white border border-slate-200 text-slate-700 text-xs font-semibold rounded-lg hover:bg-[#2563EB] hover:border-[#2563EB] hover:text-white transition-colors shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.03)] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                >
                  Use
                </button>
              </div>
            </div>
          </div>
        </section>
      </template>
    </main>
  </div>

  <!-- Announcement Details Drawer -->
  <div
    v-if="isDrawerOpen || selectedAnn"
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
        v-if="isDrawerOpen && selectedAnn"
        class="fixed inset-y-0 right-0 w-full sm:max-w-lg bg-white shadow-2xl flex flex-col border-l border-slate-200/80"
      >
        <div class="p-5 sm:p-6 border-b border-slate-100 bg-slate-50/70 flex justify-between items-start gap-3">
          <div class="min-w-0 pr-2">
            <div class="flex flex-wrap gap-2 mb-2.5">
              <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5', getStatusBadge(selectedAnn.status)]">
                <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                {{ selectedAnn.status }}
              </span>
              <span :class="['px-2 py-0.5 rounded-md text-[10px] font-semibold uppercase tracking-wide inline-flex items-center', getPriorityBadge(selectedAnn.priority)]">
                {{ selectedAnn.priority }}
              </span>
            </div>
            <h2 id="slide-over-title" class="text-lg sm:text-xl font-bold text-slate-900 leading-snug break-words">
              {{ selectedAnn.title }}
            </h2>
            <p class="text-xs text-slate-500 mt-1.5 tabular-nums break-words">
              <span class="font-mono font-medium text-slate-600">{{ selectedAnn.id }}</span> • Created by {{ selectedAnn.author }}
            </p>
          </div>
          <button
            @click="closeDrawer"
            aria-label="Close announcement details"
            class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <X class="w-5 h-5" />
          </button>
        </div>

        <div class="flex-1 overflow-y-auto p-5 sm:p-6 custom-scrollbar space-y-5">
          <div class="bg-slate-50/80 p-4 rounded-xl border border-slate-200/70 grid grid-cols-1 sm:grid-cols-2 gap-4 text-sm">
            <div class="min-w-0">
              <p class="text-xs text-slate-500 mb-0.5">Audience</p>
              <p class="font-semibold text-slate-900 break-words">{{ selectedAnn.audience }}</p>
            </div>
            <div class="min-w-0">
              <p class="text-xs text-slate-500 mb-0.5">Category</p>
              <p class="font-semibold text-slate-900 break-words">{{ selectedAnn.category }}</p>
            </div>
            <div class="min-w-0">
              <p class="text-xs text-slate-500 mb-0.5">Publish Date</p>
              <p class="font-semibold text-slate-900 tabular-nums">{{ selectedAnn.publishDate }}</p>
            </div>
            <div class="min-w-0">
              <p class="text-xs text-slate-500 mb-0.5">Expiry Date</p>
              <p class="font-semibold text-slate-900 tabular-nums">{{ selectedAnn.expiryDate }}</p>
            </div>
            <div class="sm:col-span-2 pt-3 border-t border-slate-200/60 flex items-center justify-between gap-2">
              <p class="text-xs text-slate-500">Total Views</p>
              <p class="font-bold text-[#2563EB] flex items-center gap-1.5 tabular-nums">
                <Eye class="w-4 h-4 shrink-0" aria-hidden="true" />
                {{ selectedAnn.views }} Views
              </p>
            </div>
          </div>

          <div v-if="selectedAnn.summary">
            <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2">Summary</h3>
            <p class="text-sm text-slate-700 leading-relaxed break-words bg-slate-50/50 border border-slate-100 rounded-xl p-3.5">
              {{ selectedAnn.summary }}
            </p>
          </div>

          <div>
            <h3 class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2">Full Content</h3>
            <div class="text-sm text-slate-700 leading-relaxed whitespace-pre-line break-words">
              {{ selectedAnn.content }}
            </div>
          </div>
        </div>

        <div class="p-4 border-t border-slate-100 bg-white grid grid-cols-2 gap-2.5">
          <button
            @click="openModal('edit', selectedAnn)"
            class="py-2.5 px-3 min-h-[42px] bg-white border border-slate-200 text-slate-700 text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
          >
            <Pencil class="w-4 h-4 shrink-0" aria-hidden="true" />
            Edit
          </button>
          <button
            @click="togglePin(selectedAnn)"
            class="py-2.5 px-3 min-h-[42px] bg-purple-50 border border-purple-200/80 text-purple-700 text-sm font-semibold rounded-xl hover:bg-purple-100 transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-500/40"
          >
            <component :is="selectedAnn.isPinned ? PinOff : Pin" class="w-4 h-4 shrink-0" aria-hidden="true" />
            {{ selectedAnn.isPinned ? 'Unpin' : 'Pin' }}
          </button>
          <button
            v-if="selectedAnn.status !== 'Published'"
            @click="quickPublish(selectedAnn)"
            class="py-2.5 px-3 min-h-[42px] bg-[#2563EB] text-white text-sm font-semibold rounded-xl hover:bg-[#1E40AF] shadow-sm transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
          >
            <Send class="w-4 h-4 shrink-0" aria-hidden="true" />
            Publish
          </button>
          <button
            v-if="selectedAnn.status !== 'Archived'"
            @click="openModal('archive', selectedAnn)"
            :class="[
              'py-2.5 px-3 min-h-[42px] bg-amber-50 text-amber-700 border border-amber-200/80 text-sm font-semibold rounded-xl hover:bg-amber-100 transition-colors flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40',
              selectedAnn.status === 'Published' ? 'col-span-2' : ''
            ]"
          >
            <Archive class="w-4 h-4 shrink-0" aria-hidden="true" />
            Archive
          </button>
          <button
            @click="openModal('delete', selectedAnn)"
            class="py-2.5 px-3 min-h-[42px] bg-red-50 text-red-600 border border-red-200/80 text-sm font-semibold rounded-xl hover:bg-red-100 transition-colors col-span-2 flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
          >
            <Trash2 class="w-4 h-4 shrink-0" aria-hidden="true" />
            Delete Permanently
          </button>
        </div>
      </div>
    </Transition>
  </div>

  <!-- Modals Container -->
  <Transition name="modal" appear>
    <div
      v-if="activeModal"
      class="fixed inset-0 z-[60] flex items-center justify-center p-3 sm:p-4 font-sans"
      role="dialog"
      aria-modal="true"
    >
      <div class="modal-backdrop absolute inset-0 bg-slate-900/50 backdrop-blur-[2px]" @click="closeModal"></div>

      <!-- 1. Create / Edit Modal -->
      <div
        v-if="activeModal === 'create' || activeModal === 'edit'"
        class="modal-card relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-2xl p-5 sm:p-6 lg:p-8 max-h-[90vh] overflow-y-auto custom-scrollbar"
      >
        <div class="flex justify-between items-start gap-3 pb-4 mb-5 border-b border-slate-100">
          <div class="min-w-0">
            <h2 class="text-lg sm:text-xl font-bold text-slate-900">
              {{ activeModal === 'create' ? 'Create Announcement' : 'Edit Announcement' }}
            </h2>
            <p class="text-sm text-slate-500 mt-1">Broadcast information to users across the platform.</p>
          </div>
          <button
            @click="closeModal"
            aria-label="Close modal"
            class="p-2 bg-slate-50 text-slate-500 rounded-lg hover:bg-slate-100 hover:text-slate-700 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <X class="w-5 h-5" />
          </button>
        </div>

        <form @submit.prevent="submitPublishOrSave" class="space-y-4 sm:space-y-5">
          <div
            v-if="formError"
            role="alert"
            class="p-3.5 bg-red-50 border border-red-200 rounded-xl text-red-700 text-sm flex items-start gap-2.5"
          >
            <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
            <span>{{ formError }}</span>
          </div>

          <div>
            <label class="block text-sm font-medium text-slate-700 mb-1.5">Announcement Title</label>
            <input
              v-model="form.title"
              type="text"
              required
              minlength="3"
              class="w-full px-3.5 py-2.5 min-h-[42px] bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-900 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
              placeholder="e.g. Scheduled Maintenance for Sector 4"
            />
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div class="min-w-0">
              <label class="block text-sm font-medium text-slate-700 mb-1.5">Category</label>
              <select
                v-model="form.category"
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
              >
                <option>Maintenance</option>
                <option>Policy</option>
                <option>Alert</option>
                <option>Holiday</option>
                <option>General</option>
              </select>
            </div>
            <div class="min-w-0">
              <label class="block text-sm font-medium text-slate-700 mb-1.5">Target Audience</label>
              <select
                v-model="form.audience"
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
              >
                <option>All Users</option>
                <option>Citizens</option>
                <option>Officers</option>
                <option>Workers</option>
              </select>
            </div>
            <div class="min-w-0">
              <label class="block text-sm font-medium text-slate-700 mb-1.5">Priority</label>
              <select
                v-model="form.priority"
                class="custom-select w-full pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all cursor-pointer"
              >
                <option>Normal</option>
                <option>Important</option>
                <option>Critical</option>
                <option>Emergency</option>
              </select>
            </div>
          </div>

          <div>
            <label class="block text-sm font-medium text-slate-700 mb-1.5">
              Short Summary <span class="text-slate-400 font-normal">(optional)</span>
            </label>
            <textarea
              v-model="form.summary"
              rows="2"
              class="w-full px-3.5 py-2.5 bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-900 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none resize-none custom-scrollbar transition-all"
              placeholder="Brief summary visible on cards..."
            ></textarea>
          </div>

          <div>
            <label class="block text-sm font-medium text-slate-700 mb-1.5">Full Description</label>
            <textarea
              v-model="form.content"
              required
              minlength="10"
              rows="5"
              class="w-full px-3.5 py-2.5 bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-900 placeholder:text-slate-400 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none resize-y min-h-[120px] custom-scrollbar transition-all"
              placeholder="Detailed content..."
            ></textarea>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="min-w-0">
              <label class="block text-sm font-medium text-slate-700 mb-1.5">
                Publish Date
                <span v-if="activeModal === 'edit'" class="text-slate-400 font-normal text-xs block sm:inline">(set via Publish button)</span>
                <span v-else class="text-slate-400 font-normal text-xs block sm:inline">(leave blank to publish immediately)</span>
              </label>
              <input
                v-model="form.publishAt"
                :disabled="activeModal === 'edit'"
                type="datetime-local"
                class="w-full min-w-0 px-3.5 py-2.5 min-h-[42px] bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none disabled:bg-slate-100 disabled:text-slate-400 disabled:cursor-not-allowed transition-all"
              />
            </div>
            <div class="min-w-0">
              <label class="block text-sm font-medium text-slate-700 mb-1.5">
                Expiry Date (Optional)
              </label>
              <input
                v-model="form.expiryAt"
                type="datetime-local"
                class="w-full min-w-0 px-3.5 py-2.5 min-h-[42px] bg-slate-50/70 border border-slate-200 rounded-xl text-sm text-slate-800 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] outline-none transition-all"
              />
            </div>
          </div>

          <div class="pt-5 flex flex-col-reverse sm:flex-row sm:justify-end gap-2.5 border-t border-slate-100">
            <button
              type="button"
              @click="closeModal"
              class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 hover:border-slate-300 rounded-xl transition-colors"
            >
              Cancel
            </button>
            <button
              v-if="activeModal === 'create'"
              type="button"
              :disabled="isSubmitting"
              @click="submitDraft"
              class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-[#2563EB] bg-blue-50/80 hover:bg-blue-100 border border-blue-200/70 rounded-xl transition-colors disabled:opacity-60 disabled:cursor-not-allowed"
            >
              Save Draft
            </button>
            <button
              type="submit"
              :disabled="isSubmitting"
              class="px-5 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl transition-colors shadow-sm disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              {{ activeModal === 'create' ? 'Publish / Schedule' : 'Save Changes' }}
            </button>
          </div>
        </form>
      </div>

      <!-- 2. Archive Confirm -->
      <div
        v-if="activeModal === 'archive'"
        class="modal-card relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-sm p-6 text-center"
      >
        <div class="w-14 h-14 bg-amber-50 ring-1 ring-inset ring-amber-500/20 text-amber-600 rounded-2xl flex items-center justify-center mx-auto mb-4">
          <Archive class="w-7 h-7" aria-hidden="true" />
        </div>
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-2">Archive Announcement?</h2>
        <p class="text-sm text-slate-500 leading-relaxed mb-6">
          Archived announcements will no longer be visible to users but remain in the system records.
        </p>
        <div class="grid grid-cols-2 gap-2.5">
          <button
            @click="closeModal"
            class="px-4 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 rounded-xl transition-colors"
          >
            Cancel
          </button>
          <button
            @click="submitArchive"
            :disabled="isSubmitting"
            class="px-4 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-amber-500 hover:bg-amber-600 rounded-xl shadow-sm transition-colors disabled:opacity-60 disabled:cursor-not-allowed"
          >
            Archive
          </button>
        </div>
      </div>

      <!-- 3. Delete Confirm -->
      <div
        v-if="activeModal === 'delete'"
        class="modal-card relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-sm p-6 text-center"
      >
        <div class="w-14 h-14 bg-red-50 ring-1 ring-inset ring-red-500/20 text-red-600 rounded-2xl flex items-center justify-center mx-auto mb-4">
          <Trash2 class="w-7 h-7" aria-hidden="true" />
        </div>
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-2">Delete Permanently?</h2>
        <p class="text-sm text-slate-500 leading-relaxed mb-6">
          This announcement will be permanently removed. This action cannot be undone.
        </p>
        <div class="grid grid-cols-2 gap-2.5">
          <button
            @click="closeModal"
            class="px-4 py-2.5 min-h-[42px] text-sm font-semibold text-slate-700 bg-white border border-slate-200 hover:bg-slate-50 rounded-xl transition-colors"
          >
            Cancel
          </button>
          <button
            @click="submitDelete"
            :disabled="isSubmitting"
            class="px-4 py-2.5 min-h-[42px] text-sm font-semibold text-white bg-red-600 hover:bg-red-700 rounded-xl shadow-sm transition-colors disabled:opacity-60 disabled:cursor-not-allowed"
          >
            Delete
          </button>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, reactive, nextTick } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  Megaphone, Newspaper, Activity, Calendar, Clock, AlertTriangle, FileText,
  Search, Eye, Pencil, Trash2, Archive, Copy, Send, BarChart3, PieChart,
  LineChart, TrendingUp, X, ChevronRight, RotateCcw, RefreshCw, Pin, PinOff
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

// View State
const sidebarOpen = ref(false);
const isDrawerOpen = ref(false);
const activeModal = ref(null);
const selectedAnn = ref(null);
const targetAnn = ref(null);
const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
const isLoading = ref(true);
const errorMessage = ref('');
const isSubmitting = ref(false);
let drawerCloseTimer = null;

// --- Live data — populated from GET /api/admin/announcements ---
const STAT_META = {
  total:       { label: 'Total Announcements', icon: Newspaper, colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  published:   { label: 'Published',           icon: Send,      colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  scheduled:   { label: 'Scheduled',           icon: Clock,     colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-[#F59E0B]' },
  drafts:      { label: 'Drafts',              icon: FileText,  colorClass: 'bg-slate-100 ring-1 ring-inset ring-slate-600/10',    textClass: 'text-slate-600' },
  archived:    { label: 'Archived',            icon: Archive,   colorClass: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         textClass: 'text-red-600' },
  total_views: { label: 'Total Views',         icon: Eye,       colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   textClass: 'text-purple-600' },
};
const STAT_ORDER = ['total', 'published', 'scheduled', 'drafts', 'archived', 'total_views'];

const topStats = ref([]);
const quickInsights = ref([]);
const pinnedAnnouncements = ref([]);
const announcements = ref([]);
const recentActivity = ref([]);
const categoryDist = ref({});
const audienceDist = ref({});
const priorityDist = ref({});
const monthlyCreated = ref([]);

// Quick-start presets — pre-fill the create form.
const templates = ref([
  { name: 'Routine Maintenance Notice', category: 'Maintenance', priority: 'Normal', audience: 'All Users' },
  { name: 'Emergency Weather Alert', category: 'Alert', priority: 'Emergency', audience: 'All Users' },
  { name: 'Public Holiday Declaration', category: 'Holiday', priority: 'Normal', audience: 'All Users' },
  { name: 'Internal Policy Update', category: 'Policy', priority: 'Important', audience: 'Officers' },
]);

const fetchAnnouncements = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/announcements`, authHeaders());

    topStats.value = STAT_ORDER.map(key => ({ ...STAT_META[key], value: data.top_stats[key] }));
    quickInsights.value = data.quick_insights;
    pinnedAnnouncements.value = data.pinned;
    announcements.value = data.announcements;
    recentActivity.value = data.recent_activity.map(a => ({ ...a, color: 'border-[#2563EB]' }));
    categoryDist.value = data.category_distribution;
    audienceDist.value = data.audience_distribution;
    priorityDist.value = data.priority_distribution;
    monthlyCreated.value = data.monthly_created;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else errorMessage.value = err.response?.data?.message || 'Failed to load announcements.';
  } finally {
    isLoading.value = false;
  }

  if (announcements.value.length) {
    await nextTick();
    renderCharts();
  }
};

// --- Filters & Sorting ---
const filters = reactive({
  search: '', status: 'All', audience: 'All', priority: 'All', category: 'All', sort: 'Newest'
});

const filteredAnnouncements = computed(() => {
  let result = [...announcements.value];

  if (filters.search) {
    const q = filters.search.toLowerCase();
    result = result.filter(a => a.title.toLowerCase().includes(q) || a.category.toLowerCase().includes(q) || a.author.toLowerCase().includes(q));
  }
  if (filters.status !== 'All') result = result.filter(a => a.status === filters.status);
  if (filters.audience !== 'All') result = result.filter(a => a.audience === filters.audience);
  if (filters.priority !== 'All') result = result.filter(a => a.priority === filters.priority);
  if (filters.category !== 'All') result = result.filter(a => a.category === filters.category);

  result.sort((a, b) => {
    if (filters.sort === 'Views') return b.views - a.views;
    if (filters.sort === 'Oldest') return new Date(a.createdAt) - new Date(b.createdAt);
    return new Date(b.createdAt) - new Date(a.createdAt); // Newest
  });

  return result;
});

const resetFilters = () => {
  filters.search = '';
  filters.status = 'All';
  filters.audience = 'All';
  filters.priority = 'All';
  filters.category = 'All';
  filters.sort = 'Newest';
};

// --- UI Logic Helpers ---
const getStatusBadge = (status) => {
  switch (status) {
    case 'Published': return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
    case 'Scheduled': return 'bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/20';
    case 'Archived': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    default: return 'bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/15'; // Draft
  }
};
const getPriorityBadge = (priority) => {
  switch (priority) {
    case 'Emergency': return 'bg-red-100 text-red-700 ring-1 ring-inset ring-red-600/25';
    case 'Critical': return 'bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/20';
    case 'Important': return 'bg-orange-50 text-orange-700 ring-1 ring-inset ring-orange-600/20';
    default: return 'bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/15';
  }
};
const getAudienceBadge = (audience) => {
  switch (audience) {
    case 'All Users': return 'bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/15';
    case 'Citizens': return 'bg-teal-50 text-teal-700 ring-1 ring-inset ring-teal-600/15';
    case 'Officers': return 'bg-purple-50 text-purple-700 ring-1 ring-inset ring-purple-600/15';
    case 'Workers': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    default: return 'bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/15';
  }
};

const scrollTo = (id) => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });

// Modal / Drawer interactions
const openDrawer = (ann) => {
  if (drawerCloseTimer) {
    clearTimeout(drawerCloseTimer);
    drawerCloseTimer = null;
  }
  selectedAnn.value = ann;
  isDrawerOpen.value = true;
};
const closeDrawer = () => {
  isDrawerOpen.value = false;
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  drawerCloseTimer = setTimeout(() => {
    selectedAnn.value = null;
    drawerCloseTimer = null;
  }, 260);
};
const openDrawerById = (annId) => {
  const ann = announcements.value.find(a => a.id === annId);
  if (ann) openDrawer(ann);
};

const blankForm = () => ({ title: '', summary: '', content: '', category: 'General', priority: 'Normal', audience: 'All Users', publishAt: '', expiryAt: '' });
const form = reactive(blankForm());
const formError = ref('');

const resetForm = () => Object.assign(form, blankForm());

const openModal = (type, ann = null) => {
  activeModal.value = type;
  formError.value = '';
  if (ann) targetAnn.value = ann;
  if (type === 'edit' && ann) {
    Object.assign(form, {
      title: ann.title, summary: ann.summary || '', content: ann.content,
      category: ann.category, priority: ann.priority, audience: ann.audience,
      publishAt: '', expiryAt: ann.expiryAtIso ? toDatetimeLocal(ann.expiryAtIso) : '',
    });
  } else if (type === 'create') {
    resetForm();
  }
};
const closeModal = () => { activeModal.value = null; targetAnn.value = null; formError.value = ''; };
const handleActionClose = () => { closeModal(); closeDrawer(); };

const handleKeydown = (e) => {
  if (e.key === 'Escape') {
    if (activeModal.value) closeModal();
    else if (isDrawerOpen.value) closeDrawer();
  }
};

const toDatetimeLocal = (dateStr) => {
  const d = new Date(dateStr);
  if (isNaN(d)) return '';
  return d.toISOString().slice(0, 16);
};

const useTemplate = (tpl) => {
  resetForm();
  form.title = tpl.name;
  form.category = tpl.category;
  form.priority = tpl.priority;
  form.audience = tpl.audience;
  activeModal.value = 'create';
  formError.value = '';
};

// --- Backend-wired actions ---
const submitDraft = async () => {
  if (form.title.trim().length < 3) { formError.value = 'Title must be at least 3 characters.'; return; }
  if (form.content.trim().length < 10) { formError.value = 'Content must be at least 10 characters.'; return; }
  isSubmitting.value = true;
  try {
    await axios.post(`${API_BASE}/announcements`, { ...form, action: 'draft' }, authHeaders());
    closeModal();
    await fetchAnnouncements();
  } catch (err) {
    formError.value = err.response?.data?.message || 'Failed to save draft.';
  } finally {
    isSubmitting.value = false;
  }
};

const submitPublishOrSave = async () => {
  if (form.title.trim().length < 3) { formError.value = 'Title must be at least 3 characters.'; return; }
  if (form.content.trim().length < 10) { formError.value = 'Content must be at least 10 characters.'; return; }
  isSubmitting.value = true;
  try {
    if (activeModal.value === 'create') {
      await axios.post(`${API_BASE}/announcements`, { ...form, action: 'publish' }, authHeaders());
    } else {
      await axios.put(`${API_BASE}/announcements/${targetAnn.value.rawId}`, form, authHeaders());
    }
    closeModal();
    await fetchAnnouncements();
  } catch (err) {
    formError.value = err.response?.data?.message || 'Failed to save announcement.';
  } finally {
    isSubmitting.value = false;
  }
};

const quickPublish = async (ann) => {
  try {
    await axios.patch(`${API_BASE}/announcements/${ann.rawId}/publish`, {}, authHeaders());
    await fetchAnnouncements();
    if (selectedAnn.value?.rawId === ann.rawId) closeDrawer();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to publish.';
  }
};

const submitArchive = async () => {
  if (!targetAnn.value) return;
  isSubmitting.value = true;
  try {
    await axios.patch(`${API_BASE}/announcements/${targetAnn.value.rawId}/archive`, {}, authHeaders());
    handleActionClose();
    await fetchAnnouncements();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to archive.';
  } finally {
    isSubmitting.value = false;
  }
};

const submitDelete = async () => {
  if (!targetAnn.value) return;
  isSubmitting.value = true;
  try {
    await axios.delete(`${API_BASE}/announcements/${targetAnn.value.rawId}`, authHeaders());
    handleActionClose();
    await fetchAnnouncements();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to delete.';
  } finally {
    isSubmitting.value = false;
  }
};

const togglePin = async (ann) => {
  try {
    const { data } = await axios.patch(`${API_BASE}/announcements/${ann.rawId}/pin`, {}, authHeaders());
    if (selectedAnn.value?.rawId === ann.rawId) selectedAnn.value.isPinned = data.announcement.isPinned;
    await fetchAnnouncements();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to update pin.';
  }
};

// --- Charts Logic ---
const viewsChartRef = ref(null);
const categoryChartRef = ref(null);
const audienceChartRef = ref(null);
const priorityChartRef = ref(null);
let createdChart = null, categoryChart = null, audienceChart = null, priorityChart = null;

const tooltipTheme = {
  backgroundColor: '#0F172A',
  titleColor: '#F8FAFC',
  bodyColor: '#E2E8F0',
  padding: 10,
  cornerRadius: 8,
};

const renderCharts = () => {
  if (!viewsChartRef.value || !categoryChartRef.value || !audienceChartRef.value || !priorityChartRef.value) return;
  Chart.defaults.font.family = 'Inter, sans-serif';
  Chart.defaults.color = '#64748b';

  // 1. Line Chart — announcements created per month
  createdChart?.destroy();
  createdChart = new Chart(viewsChartRef.value, {
    type: 'line',
    data: {
      labels: monthlyCreated.value.map(m => m.month),
      datasets: [{
        label: 'Announcements Created',
        data: monthlyCreated.value.map(m => m.count),
        borderColor: '#2563EB',
        backgroundColor: 'rgba(37, 99, 235, 0.08)',
        pointBackgroundColor: '#2563EB',
        pointBorderColor: '#FFFFFF',
        pointBorderWidth: 2,
        pointRadius: 3.5,
        pointHoverRadius: 5,
        borderWidth: 2,
        tension: 0.35,
        fill: true,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: { ...tooltipTheme, displayColors: false },
      },
      scales: {
        y: {
          beginAtZero: true,
          ticks: { stepSize: 1, precision: 0, font: { size: 11 } },
          grid: { color: '#F1F5F9' },
          border: { display: false },
        },
        x: {
          grid: { display: false },
          border: { display: false },
          ticks: { font: { size: 11 } },
        }
      }
    }
  });

  // 2. Pie Chart (Category)
  const catLabels = Object.keys(categoryDist.value);
  categoryChart?.destroy();
  categoryChart = new Chart(categoryChartRef.value, {
    type: 'pie',
    data: {
      labels: catLabels,
      datasets: [{
        data: catLabels.map(l => categoryDist.value[l]),
        backgroundColor: ['#2563EB', '#1E40AF', '#EF4444', '#F59E0B', '#94A3B8'],
        borderColor: '#FFFFFF',
        borderWidth: 2,
        hoverOffset: 5,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'bottom',
          labels: { usePointStyle: true, pointStyle: 'circle', boxWidth: 8, padding: 12, color: '#475569', font: { size: 11, weight: '500' } },
        },
        tooltip: tooltipTheme,
      }
    }
  });

  // 3. Bar Chart (Audience)
  const audLabels = Object.keys(audienceDist.value);
  audienceChart?.destroy();
  audienceChart = new Chart(audienceChartRef.value, {
    type: 'bar',
    data: {
      labels: audLabels,
      datasets: [{
        label: 'Announcements',
        data: audLabels.map(l => audienceDist.value[l]),
        backgroundColor: '#3B82F6',
        hoverBackgroundColor: '#2563EB',
        borderRadius: 6,
        borderSkipped: false,
        maxBarThickness: 36,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: { ...tooltipTheme, displayColors: false },
      },
      scales: {
        y: {
          beginAtZero: true,
          ticks: { stepSize: 1, precision: 0, font: { size: 11 } },
          grid: { color: '#F1F5F9' },
          border: { display: false },
        },
        x: {
          grid: { display: false },
          border: { display: false },
          ticks: { font: { size: 11, weight: '500' }, color: '#334155' },
        }
      }
    }
  });

  // 4. Doughnut Chart (Priority)
  const prioLabels = Object.keys(priorityDist.value);
  priorityChart?.destroy();
  priorityChart = new Chart(priorityChartRef.value, {
    type: 'doughnut',
    data: {
      labels: prioLabels,
      datasets: [{
        data: prioLabels.map(l => priorityDist.value[l]),
        backgroundColor: ['#EF4444', '#DC2626', '#F59E0B', '#3B82F6'],
        borderColor: '#FFFFFF',
        borderWidth: 2,
        hoverOffset: 5,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '68%',
      plugins: {
        legend: {
          position: 'bottom',
          labels: { usePointStyle: true, pointStyle: 'circle', boxWidth: 8, padding: 12, color: '#475569', font: { size: 11, weight: '500' } },
        },
        tooltip: tooltipTheme,
      }
    }
  });
};

onMounted(() => {
  fetchAnnouncements();
  window.addEventListener('keydown', handleKeydown);
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  createdChart?.destroy();
  categoryChart?.destroy();
  audienceChart?.destroy();
  priorityChart?.destroy();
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