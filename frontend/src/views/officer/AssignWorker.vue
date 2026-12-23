<template>
  <div class="w-full max-w-[1400px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Page Header -->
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
          <router-link
            to="/officer/complaints"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Complaint Management
          </router-link>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <router-link
            v-if="route.params.id"
            :to="`/officer/complaintdetails/${route.params.id}`"
            class="hover:text-[#2563EB] transition-colors rounded font-mono text-xs focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            {{ complaint.id || '...' }}
          </router-link>
          <ChevronRight v-if="route.params.id" class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Assign Worker</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <UserCheck class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Assign Worker
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Assign the complaint to the most suitable field worker.
            </p>
          </div>
        </div>
      </div>

      <div class="flex gap-2 shrink-0 w-full sm:w-auto">
        <router-link
          :to="`/officer/complaintdetails/${route.params.id}`"
          class="w-full sm:w-auto min-h-[42px] px-4 py-2 bg-white border border-slate-200/90 text-slate-700 text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 shadow-sm transition-all flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
        >
          <Eye class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
          <span>View Complaint</span>
        </router-link>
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
        @click="fetchAll"
        class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Summary KPI Strip -->
    <section aria-label="Worker Summary" class="summary-grid grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3 sm:gap-4">
      <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 min-w-0 hover:border-emerald-200 transition-colors">
        <div class="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0">
          <UserCheck class="w-5 h-5" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Available</p>
          <p class="text-lg sm:text-xl font-extrabold text-slate-900 tabular-nums leading-tight">{{ (summary.active ?? 0) - (summary.busyNow ?? 0) }}</p>
        </div>
      </article>

      <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 min-w-0 hover:border-amber-200 transition-colors">
        <div class="w-10 h-10 rounded-xl bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
          <Briefcase class="w-5 h-5" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Busy Workers</p>
          <p class="text-lg sm:text-xl font-extrabold text-slate-900 tabular-nums leading-tight">{{ summary.busyNow ?? 0 }}</p>
        </div>
      </article>

      <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 min-w-0 hover:border-blue-200 transition-colors">
        <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
          <Users class="w-5 h-5" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Total Workers</p>
          <p class="text-lg sm:text-xl font-extrabold text-slate-900 tabular-nums leading-tight">{{ summary.total ?? 0 }}</p>
        </div>
      </article>

      <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 min-w-0 hover:border-purple-200 transition-colors">
        <div class="w-10 h-10 rounded-xl bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0">
          <Star class="w-5 h-5" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Avg Rating</p>
          <p class="text-lg sm:text-xl font-extrabold text-slate-900 tabular-nums leading-tight">{{ summary.avgRating ?? '—' }}</p>
        </div>
      </article>

      <article class="col-span-2 sm:col-span-1 bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 min-w-0 hover:border-teal-200 transition-colors">
        <div class="w-10 h-10 rounded-xl bg-teal-50 text-teal-600 ring-1 ring-inset ring-teal-600/15 flex items-center justify-center shrink-0">
          <Clipboard class="w-5 h-5" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Completed Total</p>
          <p class="text-lg sm:text-xl font-extrabold text-slate-900 tabular-nums leading-tight">{{ summary.completedTotal ?? 0 }}</p>
        </div>
      </article>
    </section>

    <!-- Complaint Overview Card -->
    <section
      v-if="!isLoading"
      aria-label="Complaint Summary"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] p-4 sm:p-5 flex flex-col md:flex-row gap-4 sm:gap-5 items-stretch md:items-center min-w-0"
    >
      <div class="w-full md:w-36 h-36 md:h-24 rounded-xl overflow-hidden shrink-0 border border-slate-200/90 bg-slate-50 flex items-center justify-center">
        <img
          v-if="complaint.images?.length"
          :src="`${API_ORIGIN}${complaint.images[0]}`"
          alt="Thumbnail"
          class="w-full h-full object-cover"
        />
        <ImageIcon v-else class="w-7 h-7 text-slate-300" aria-hidden="true" />
      </div>

      <div class="flex-1 min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-2 min-w-0">
          <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight leading-snug break-words">
            {{ complaint.title }}
          </h3>
          <span
            v-if="complaint.id"
            class="px-2 py-0.5 text-[10px] font-mono font-bold uppercase tracking-wider rounded-md bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-200/80"
          >
            {{ complaint.id }}
          </span>
          <span
            v-if="complaint.priority"
            :class="['px-2.5 py-0.5 text-[10px] font-bold uppercase tracking-wider rounded-full ring-1 ring-inset', priorityBadgeClass(complaint.priority)]"
          >
            {{ complaint.priority }} Priority
          </span>
          <span
            v-if="complaint.status"
            class="px-2.5 py-0.5 text-[10px] font-bold uppercase tracking-wider rounded-full bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/20"
          >
            {{ complaint.status }}
          </span>
        </div>

        <p class="text-sm text-slate-600 line-clamp-2 mb-3 leading-relaxed break-words">
          {{ complaint.description }}
        </p>

        <div class="flex flex-wrap gap-x-5 gap-y-2 text-xs sm:text-[13px] font-medium text-slate-500">
          <span class="inline-flex items-center gap-1.5 min-w-0">
            <Building class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="truncate">{{ complaint.category }}</span>
          </span>
          <span class="inline-flex items-center gap-1.5 min-w-0">
            <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="truncate">{{ complaint.location?.area }}, {{ complaint.location?.ward }}</span>
          </span>
          <span class="inline-flex items-center gap-1.5 min-w-0">
            <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="tabular-nums">Target: {{ complaint.targetDate }}</span>
          </span>
        </div>
      </div>
    </section>

    <div
      v-else
      role="status"
      aria-live="polite"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-sm p-6 sm:p-8 flex items-center justify-center gap-3 text-slate-500 text-sm font-medium"
    >
      <Loader2 class="w-5 h-5 text-[#2563EB] animate-spin motion-reduce:animate-none" aria-hidden="true" />
      <span>Loading complaint…</span>
    </div>

    <!-- Main Two-Column Workspace -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Filters, Workers & History -->
      <div class="xl:col-span-8 flex flex-col gap-5 sm:gap-6 min-w-0">

        <!-- Search & Filters -->
        <div class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col lg:flex-row gap-3 justify-between items-stretch lg:items-center">
          <div class="relative w-full lg:w-80">
            <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Search name, ID, or area..."
              aria-label="Search workers"
              class="w-full h-10 pl-10 pr-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
            />
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:flex items-center gap-2.5 w-full lg:w-auto">
            <div class="relative min-w-0 lg:min-w-[150px]">
              <select
                v-model="filters.availability"
                aria-label="Filter by availability"
                class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm font-medium text-slate-700 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              >
                <option value="All">All Statuses</option>
                <option value="Available">Available</option>
                <option value="Busy">Busy</option>
              </select>
              <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            </div>

            <div class="relative min-w-0 lg:min-w-[175px]">
              <select
                v-model="filters.sort"
                aria-label="Sort workers"
                class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm font-medium text-slate-700 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              >
                <option value="Lowest Workload">Lowest Workload</option>
                <option value="Highest Rating">Highest Rating</option>
                <option value="Most Completed">Most Completed</option>
              </select>
              <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            </div>
          </div>
        </div>

        <!-- Worker Cards Grid -->
        <div
          v-if="isLoading"
          role="status"
          aria-live="polite"
          class="bg-white rounded-2xl border border-slate-200/80 shadow-sm p-12 flex flex-col items-center justify-center text-center"
        >
          <Loader2 class="w-6 h-6 text-[#2563EB] animate-spin motion-reduce:animate-none mb-2.5" aria-hidden="true" />
          <p class="text-sm font-medium text-slate-500">Loading workers…</p>
        </div>

        <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <article
            v-for="worker in filteredWorkers"
            :key="worker.id"
            class="bg-white rounded-2xl border p-4 sm:p-5 transition-all duration-200 flex flex-col min-w-0"
            :class="selectedWorker?.id === worker.id
              ? 'border-[#2563EB] ring-2 ring-[#2563EB]/15 bg-blue-50/20 shadow-md shadow-blue-900/5'
              : 'border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/70 hover:shadow-md'"
          >
            <div class="flex justify-between items-start gap-2.5 mb-3.5 min-w-0">
              <div class="flex items-center gap-3 min-w-0">
                <img
                  :src="workerAvatar(worker)"
                  :alt="worker.name"
                  @error="onAvatarError"
                  class="w-11 h-11 sm:w-12 sm:h-12 rounded-full object-cover bg-slate-100 border border-slate-200 ring-2 ring-white shadow-sm shrink-0"
                />
                <div class="min-w-0">
                  <h4 class="font-bold text-slate-900 text-sm leading-snug truncate">{{ worker.name }}</h4>
                  <p class="text-xs text-slate-500 truncate mt-0.5">{{ worker.department }} • Since {{ worker.memberSince || '—' }}</p>
                </div>
              </div>
              <span :class="`px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset shrink-0 whitespace-nowrap ${availabilityClass(workerAvailability(worker))}`">
                {{ workerAvailability(worker) }}
              </span>
            </div>

            <div class="grid grid-cols-2 gap-2 text-xs mb-4 py-2.5 px-3 rounded-xl bg-slate-50/80 border border-slate-100">
              <div class="flex items-center gap-1.5 text-slate-600 font-medium tabular-nums min-w-0">
                <Clipboard class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ worker.completedTasks }} completed</span>
              </div>
              <div class="flex items-center gap-1.5 text-slate-600 font-medium tabular-nums justify-end min-w-0">
                <Star class="w-3.5 h-3.5 text-amber-400 fill-amber-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ worker.avgRating ?? '—' }} / 5.0</span>
              </div>
            </div>

            <div class="mb-4">
              <div class="flex justify-between text-xs mb-1.5">
                <span class="font-medium text-slate-500">Current Workload</span>
                <span class="font-bold text-slate-800 tabular-nums">{{ worker.activeTasks }} active task{{ worker.activeTasks === 1 ? '' : 's' }}</span>
              </div>
              <div class="w-full h-1.5 bg-slate-100 rounded-full overflow-hidden">
                <div
                  class="h-full rounded-full transition-all duration-500 ease-out"
                  :class="workloadColor(worker.activeTasks)"
                  :style="{ width: `${Math.min(100, worker.activeTasks * 25)}%` }"
                ></div>
              </div>
            </div>

            <div class="flex gap-2 mt-auto pt-1">
              <button
                type="button"
                @click="openProfile(worker)"
                class="flex-1 min-h-[38px] py-2 px-3 bg-white text-slate-700 text-xs font-bold rounded-xl hover:bg-slate-50 border border-slate-200/90 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                View Profile
              </button>
              <button
                type="button"
                @click="selectWorker(worker)"
                class="flex-1 min-h-[38px] py-2 px-3 text-white text-xs font-bold rounded-xl transition-all active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                :class="selectedWorker?.id === worker.id ? 'bg-[#1E40AF] shadow-sm' : 'bg-[#2563EB] hover:bg-[#1E40AF] shadow-sm'"
              >
                {{ selectedWorker?.id === worker.id ? 'Selected' : 'Select Worker' }}
              </button>
            </div>
          </article>

          <div
            v-if="filteredWorkers.length === 0"
            class="md:col-span-2 bg-white p-10 rounded-2xl border border-slate-200/80 text-center flex flex-col items-center justify-center"
          >
            <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mb-3">
              <Users class="w-5 h-5 text-slate-400" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500">No workers match these filters.</p>
          </div>
        </div>

        <!-- Assignment History -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden">
          <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
            <span class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0">
              <Clock class="w-4 h-4" aria-hidden="true" />
            </span>
            <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Assignment History</h2>
          </div>

          <div class="p-5">
            <div v-if="complaint.history?.length" class="relative pl-5 border-l-2 border-slate-100 space-y-5">
              <div
                v-for="entry in complaint.history"
                :key="entry.date + entry.time"
                class="relative"
              >
                <div class="absolute -left-[25px] top-1 w-2.5 h-2.5 bg-amber-500 rounded-full ring-4 ring-white shadow-sm" aria-hidden="true"></div>
                <p class="text-sm font-bold text-slate-900 leading-snug">{{ entry.action }}</p>
                <p class="text-xs text-slate-500 mt-0.5 leading-relaxed">
                  {{ entry.date }} • {{ entry.time }}<span v-if="entry.detail"> — {{ entry.detail }}</span>
                </p>
              </div>
            </div>
            <p v-else class="text-sm text-slate-400 py-2">No history yet for this complaint.</p>
          </div>
        </section>
      </div>

      <!-- Right Column: Sticky Assignment Details Panel -->
      <aside class="xl:col-span-4 min-w-0 xl:sticky xl:top-6">
        <div class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_14px_32px_-20px_rgba(15,23,42,0.14)] overflow-hidden">
          <div class="h-1 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
          <div class="px-5 py-4 bg-blue-50/40 border-b border-blue-100/70">
            <h2 class="text-base font-bold text-[#1E40AF] tracking-tight">Assignment Details</h2>
          </div>

          <div class="p-4 sm:p-5 space-y-4">
            <!-- Selected Worker -->
            <div>
              <label class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Selected Worker</label>
              <div
                v-if="selectedWorker"
                class="flex items-center gap-3 p-3 bg-blue-50/70 border border-blue-200/80 rounded-xl"
              >
                <img
                  :src="workerAvatar(selectedWorker)"
                  :alt="selectedWorker.name"
                  @error="onAvatarError"
                  class="w-9 h-9 rounded-full object-cover bg-slate-100 ring-2 ring-white shadow-sm shrink-0"
                />
                <div class="flex-1 min-w-0">
                  <p class="font-bold text-slate-900 text-sm leading-tight truncate">{{ selectedWorker.name }}</p>
                  <p class="text-xs text-slate-600 truncate mt-0.5">{{ selectedWorker.department }}</p>
                </div>
                <button
                  type="button"
                  @click="selectedWorker = null"
                  aria-label="Clear selected worker"
                  class="w-7 h-7 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-red-600 hover:bg-red-50 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/40"
                >
                  <X class="w-4 h-4" aria-hidden="true" />
                </button>
              </div>
              <div v-else class="p-4 border-2 border-dashed border-slate-200 rounded-xl text-center bg-slate-50/70">
                <p class="text-xs sm:text-sm text-slate-500 font-medium">Please select a worker from the list.</p>
              </div>
            </div>

            <!-- Priority -->
            <div>
              <label for="assign-priority" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Complaint Priority</label>
              <div class="relative">
                <select
                  id="assign-priority"
                  v-model="form.priority"
                  class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] text-slate-900 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                >
                  <option value="Low">Low</option>
                  <option value="Medium">Medium</option>
                  <option value="High">High</option>
                  <option value="Emergency">Emergency</option>
                </select>
                <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
            </div>

            <!-- Date & Duration -->
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label for="assign-date" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Expected Date</label>
                <input
                  id="assign-date"
                  type="date"
                  v-model="form.completionDate"
                  class="w-full h-10 px-3 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] text-slate-900 text-sm font-medium rounded-xl focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
              <div>
                <label for="assign-time" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Est. Time</label>
                <div class="relative">
                  <select
                    id="assign-time"
                    v-model="form.completionTime"
                    class="w-full h-10 pl-3 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] text-slate-900 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  >
                    <option>Same Day</option>
                    <option>1 Day</option>
                    <option>2 Days</option>
                    <option>3 Days</option>
                    <option>1 Week</option>
                  </select>
                  <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                </div>
              </div>
            </div>

            <!-- Assignment Notes -->
            <div>
              <label for="assign-notes" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Assignment Notes</label>
              <textarea
                id="assign-notes"
                v-model="form.notes"
                rows="2"
                placeholder="Add instructions for the assigned worker..."
                class="w-full p-3 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
              ></textarea>
            </div>

            <!-- Internal Remarks -->
            <div>
              <label for="assign-remarks" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Internal Remarks</label>
              <textarea
                id="assign-remarks"
                v-model="form.remarks"
                rows="2"
                placeholder="Officer-only notes..."
                class="w-full p-3 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
              ></textarea>
            </div>

            <!-- Checklist -->
            <div class="bg-slate-50/80 p-4 rounded-xl border border-slate-200/70 space-y-2.5">
              <p class="text-[11px] font-bold text-slate-700 uppercase tracking-[0.06em] mb-2">Assignment Checklist</p>
              <label class="flex items-center gap-3 cursor-pointer select-none">
                <input type="checkbox" v-model="form.checks.verified" class="w-4 h-4 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB]" />
                <span class="text-sm text-slate-700">Complaint verified</span>
              </label>
              <label class="flex items-center gap-3 cursor-pointer select-none">
                <input type="checkbox" v-model="form.checks.materials" class="w-4 h-4 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB]" />
                <span class="text-sm text-slate-700">Required materials available</span>
              </label>
              <label class="flex items-center gap-3 cursor-pointer select-none">
                <input type="checkbox" v-model="form.checks.location" class="w-4 h-4 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB]" />
                <span class="text-sm text-slate-700">Location confirmed</span>
              </label>
              <label class="flex items-center gap-3 cursor-pointer select-none">
                <input type="checkbox" v-model="form.checks.notified" class="w-4 h-4 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB]" />
                <span class="text-sm text-slate-700">Worker notified</span>
              </label>
            </div>
          </div>

          <div class="p-4 sm:p-5 bg-slate-50/80 border-t border-slate-100 flex flex-col gap-2.5">
            <button
              type="button"
              @click="confirmAssignment"
              :disabled="!selectedWorker"
              class="w-full min-h-[44px] py-2.5 text-sm font-bold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] rounded-xl transition-all shadow-sm hover:shadow-md hover:shadow-blue-600/20 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:bg-[#2563EB] disabled:hover:shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              Assign Complaint
            </button>
            <button
              type="button"
              @click="resetForm"
              class="w-full min-h-[42px] py-2 text-sm font-bold text-slate-600 bg-white border border-slate-200/90 hover:bg-slate-100 hover:text-slate-900 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Reset Form
            </button>
          </div>
        </div>
      </aside>
    </div>

    <!-- Worker Profile Drawer -->
    <Teleport to="body">
      <div
        v-if="profileDrawer"
        class="fixed inset-0 z-50 bg-slate-950/40 backdrop-blur-[2px] flex justify-end animate-fade-in"
        @click="profileDrawer = false"
      >
        <div
          role="dialog"
          aria-modal="true"
          :aria-label="activeProfile.name || 'Worker Profile'"
          class="w-full max-w-md bg-white h-full shadow-2xl flex flex-col animate-slide-in"
          @click.stop
        >
          <div class="p-5 sm:p-6 border-b border-slate-100 flex justify-between items-start gap-3 bg-slate-50/80">
            <div class="flex items-center gap-3.5 min-w-0">
              <img
                :src="workerAvatar(activeProfile)"
                :alt="activeProfile.name"
                @error="onAvatarError"
                class="w-14 h-14 sm:w-16 sm:h-16 rounded-full object-cover bg-slate-100 border-2 border-white shadow-sm shrink-0"
              />
              <div class="min-w-0">
                <h2 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight truncate">{{ activeProfile.name }}</h2>
                <p class="text-xs sm:text-sm text-slate-500 truncate">{{ activeProfile.department }}</p>
                <span :class="`px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider mt-1.5 inline-block ring-1 ring-inset ${availabilityClass(workerAvailability(activeProfile))}`">
                  {{ workerAvailability(activeProfile) }}
                </span>
              </div>
            </div>
            <button
              type="button"
              @click="profileDrawer = false"
              aria-label="Close profile drawer"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-200/60 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <div v-if="isProfileLoading" class="flex-1 flex flex-col items-center justify-center gap-2.5 text-slate-500 text-sm font-medium">
            <Loader2 class="w-6 h-6 text-[#2563EB] animate-spin motion-reduce:animate-none" aria-hidden="true" />
            <span>Loading profile…</span>
          </div>
          <div v-else class="flex-1 overflow-y-auto p-5 sm:p-6 space-y-6">
            <div class="grid grid-cols-2 gap-3">
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/70">
                <p class="text-xs font-medium text-slate-500 mb-1">Member Since</p>
                <p class="font-bold text-slate-900 text-sm">{{ activeProfile.memberSince || '—' }}</p>
              </div>
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/70">
                <p class="text-xs font-medium text-slate-500 mb-1">Rating</p>
                <p class="font-bold text-slate-900 text-sm flex items-center gap-1 tabular-nums">
                  <Star class="w-4 h-4 text-amber-400 fill-amber-400 shrink-0" aria-hidden="true" />
                  {{ activeProfile.avgRating ?? '—' }}
                </p>
              </div>
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/70">
                <p class="text-xs font-medium text-slate-500 mb-1">Current Workload</p>
                <p class="font-bold text-slate-900 text-sm tabular-nums">{{ activeProfile.activeTasks }} Tasks</p>
              </div>
              <div class="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/70">
                <p class="text-xs font-medium text-slate-500 mb-1">Completed</p>
                <p class="font-bold text-slate-900 text-sm tabular-nums">{{ activeProfile.completedTasks }}</p>
              </div>
            </div>

            <div>
              <h3 class="text-sm font-bold text-slate-900 mb-3">Contact Information</h3>
              <div class="space-y-2.5 text-sm">
                <div class="flex items-center gap-3 text-slate-600">
                  <span class="w-8 h-8 rounded-lg bg-slate-100 flex items-center justify-center shrink-0">
                    <Phone class="w-4 h-4 text-slate-500" aria-hidden="true" />
                  </span>
                  <span class="tabular-nums">{{ activeProfile.phone || '—' }}</span>
                </div>
                <div class="flex items-center gap-3 text-slate-600">
                  <span class="w-8 h-8 rounded-lg bg-slate-100 flex items-center justify-center shrink-0">
                    <Mail class="w-4 h-4 text-slate-500" aria-hidden="true" />
                  </span>
                  <span class="break-all">{{ activeProfile.email || '—' }}</span>
                </div>
              </div>
            </div>

            <div>
              <h3 class="text-sm font-bold text-slate-900 mb-3">Current Assignments</h3>
              <div v-if="activeProfile.currentAssignments?.length" class="space-y-2">
                <div
                  v-for="a in activeProfile.currentAssignments"
                  :key="a.id"
                  class="flex items-center justify-between gap-2 p-3 bg-slate-50/80 rounded-xl border border-slate-200/70 text-sm"
                >
                  <div class="min-w-0">
                    <p class="font-mono font-bold text-slate-900 text-xs">{{ a.id }}</p>
                    <p class="text-xs text-slate-500 truncate mt-0.5">{{ a.category }}<span v-if="a.expectedCompletionDate"> • due {{ a.expectedCompletionDate }}</span></p>
                  </div>
                  <span class="px-2 py-0.5 rounded-full text-[10px] font-bold uppercase bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/20 shrink-0">
                    {{ a.status }}
                  </span>
                </div>
              </div>
              <p v-else class="text-sm text-slate-400">No active assignments right now.</p>
            </div>
          </div>

          <div class="p-4 sm:p-5 border-t border-slate-100 bg-white">
            <button
              type="button"
              @click="selectWorkerFromDrawer"
              class="w-full min-h-[44px] py-2.5 bg-[#2563EB] text-white text-sm font-bold rounded-xl hover:bg-[#1E40AF] active:scale-[0.99] transition-all shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              Assign to this Worker
            </button>
          </div>
        </div>
      </div>
    </Teleport>

    <!-- Confirmation Modal -->
    <Teleport to="body">
      <div
        v-if="showConfirm"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="showConfirm = false"
      >
        <div role="dialog" aria-modal="true" aria-label="Confirm Assignment" class="bg-white p-6 rounded-2xl max-w-sm w-full shadow-2xl border border-slate-200/80">
          <h3 class="text-lg font-extrabold text-slate-900 tracking-tight mb-2">Confirm Assignment</h3>
          <p class="text-sm text-slate-600 leading-relaxed mb-4">
            You are about to assign <strong class="font-mono text-slate-900">{{ complaint.id }}</strong> to <strong class="text-slate-900">{{ selectedWorker?.name }}</strong>.
          </p>
          <div class="bg-slate-50/90 p-3.5 rounded-xl border border-slate-200/70 text-sm space-y-2 mb-5">
            <div class="flex justify-between gap-2"><span class="text-slate-500">Priority:</span> <span class="font-bold text-slate-900">{{ form.priority }}</span></div>
            <div class="flex justify-between gap-2"><span class="text-slate-500">Expected:</span> <span class="font-bold text-slate-900 tabular-nums">{{ form.completionDate || 'Not set' }}</span></div>
          </div>
          <p v-if="assignError" class="text-red-600 text-xs font-medium mb-4">{{ assignError }}</p>
          <div class="flex gap-3">
            <button
              type="button"
              @click="showConfirm = false"
              class="flex-1 min-h-[42px] py-2 bg-slate-100 text-slate-700 text-sm font-bold rounded-xl hover:bg-slate-200 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Cancel
            </button>
            <button
              type="button"
              @click="processAssignment"
              :disabled="isSubmitting"
              class="flex-1 min-h-[42px] py-2 bg-[#2563EB] text-white text-sm font-bold rounded-xl hover:bg-[#1E40AF] transition-colors flex justify-center items-center gap-2 disabled:opacity-60 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              <span v-if="isSubmitting" class="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"></span>
              <span>Confirm</span>
            </button>
          </div>
        </div>
      </div>
    </Teleport>

    <!-- Success Modal -->
    <Teleport to="body">
      <div
        v-if="showSuccess"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
      >
        <div role="dialog" aria-modal="true" aria-label="Assigned Successfully" class="bg-white p-7 sm:p-8 rounded-2xl max-w-sm w-full text-center shadow-2xl border border-slate-200/80">
          <div class="w-16 h-16 bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <CheckCircle class="w-8 h-8" aria-hidden="true" />
          </div>
          <h3 class="text-xl font-extrabold text-slate-900 tracking-tight mb-2">Assigned Successfully</h3>
          <p class="text-sm text-slate-600 leading-relaxed mb-6">
            The complaint has been assigned to {{ selectedWorker?.name }}. They have been notified.
          </p>
          <div class="space-y-2.5">
            <router-link
              :to="`/officer/complaintdetails/${route.params.id}`"
              class="block w-full min-h-[42px] py-2.5 bg-[#2563EB] text-white text-sm font-bold rounded-xl hover:bg-[#1E40AF] transition-colors shadow-sm"
            >
              View Complaint
            </router-link>
            <router-link
              to="/officer/dashboard"
              class="block w-full min-h-[42px] py-2.5 bg-slate-100 text-slate-700 text-sm font-bold rounded-xl hover:bg-slate-200 transition-colors"
            >
              Dashboard
            </router-link>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { API_ORIGIN } from '@/config/api'
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import { useRoute, useRouter } from 'vue-router'
import {
  Eye, Clock, Calendar, MapPin,
  Building, UserCheck, Briefcase, Users, Search, Star,
  Clipboard, Phone, Mail, X, CheckCircle,
  ChevronRight, ChevronDown, AlertCircle, RefreshCw, Loader2, Image as ImageIcon
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })
const defaultAvatar = 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200&h=200&fit=crop'

const route = useRoute()
const router = useRouter()

const profileDrawer = ref(false)
const showConfirm = ref(false)
const showSuccess = ref(false)
const isSubmitting = ref(false)
const isLoading = ref(true)
const isProfileLoading = ref(false)
const loadError = ref('')
const assignError = ref('')

const activeProfile = ref({})
const selectedWorker = ref(null)
const searchQuery = ref('')

const complaint = ref({})
const workers = ref([])
const summary = ref({})

const filters = reactive({
  availability: 'All',
  sort: 'Lowest Workload'
})

const form = reactive({
  priority: 'High',
  completionDate: '',
  completionTime: '1 Day',
  notes: '',
  remarks: '',
  checks: {
    verified: false,
    materials: false,
    location: false,
    notified: false
  }
})

// Computed
const filteredWorkers = computed(() => {
  let result = workers.value.filter(w => {
    const q = searchQuery.value.toLowerCase()
    const matchSearch = !q || w.name.toLowerCase().includes(q) || w.empId.toLowerCase().includes(q)
    const matchAvail = filters.availability === 'All' || workerAvailability(w) === filters.availability
    return matchSearch && matchAvail
  })

  if (filters.sort === 'Lowest Workload') result = [...result].sort((a, b) => a.activeTasks - b.activeTasks)
  if (filters.sort === 'Highest Rating') result = [...result].sort((a, b) => (b.avgRating || 0) - (a.avgRating || 0))
  if (filters.sort === 'Most Completed') result = [...result].sort((a, b) => b.completedTasks - a.completedTasks)

  return result
})

// Methods
const workerAvatar = (w) => w?.profilePhoto ? `${API_ORIGIN}${w.profilePhoto}` : defaultAvatar

const onAvatarError = (event) => {
  if (event.target.src !== defaultAvatar) {
    event.target.onerror = null
    event.target.src = defaultAvatar
  }
}

const workerAvailability = (w) => (w?.accountStatus === 'active' && w?.activeTasks === 0) ? 'Available' : 'Busy'
const availabilityClass = (status) => status === 'Available'
  ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
  : 'bg-amber-50 text-amber-700 ring-amber-600/20'
const workloadColor = (activeTasks) => activeTasks >= 4 ? 'bg-red-500' : activeTasks >= 2 ? 'bg-amber-400' : 'bg-emerald-500'

const priorityBadgeClass = (priority) => {
  if (priority === 'Emergency') return 'bg-red-50 text-red-700 ring-red-600/20'
  if (priority === 'High') return 'bg-orange-50 text-orange-700 ring-orange-600/20'
  if (priority === 'Medium') return 'bg-amber-50 text-amber-700 ring-amber-600/20'
  return 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

const fetchComplaint = async () => {
  let id = route.params.id
  if (!id) {
    const { data: listData } = await axios.get(`${API_BASE}/complaints`, { ...authHeaders(), params: { status: 'Assigned' } })
    const rows = listData.complaints || []
    const target = rows[rows.length - 1]
    if (!target) {
      throw new Error('NO_COMPLAINTS_TO_ASSIGN')
    }
    id = target.rawId
    await router.replace(`/officer/assign/${id}`)
  }
  const { data } = await axios.get(`${API_BASE}/complaints/${id}`, authHeaders())
  complaint.value = data.complaint
}

const fetchWorkers = async () => {
  const { data } = await axios.get(`${API_BASE}/workers`, authHeaders())
  workers.value = data.workers
  summary.value = data.summary
}

const fetchAll = async () => {
  isLoading.value = true
  loadError.value = ''
  try {
    await Promise.all([fetchComplaint(), fetchWorkers()])
  } catch (err) {
    loadError.value = err.message === 'NO_COMPLAINTS_TO_ASSIGN'
      ? 'There are no complaints waiting on a worker right now.'
      : (err.response?.data?.message || 'Failed to load assignment data.')
  } finally {
    isLoading.value = false
  }
}

const openProfile = async (worker) => {
  activeProfile.value = worker
  profileDrawer.value = true
  isProfileLoading.value = true
  try {
    const { data } = await axios.get(`${API_BASE}/workers/${worker.id}`, authHeaders())
    activeProfile.value = data.worker
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load worker profile.'
  } finally {
    isProfileLoading.value = false
  }
}

const selectWorker = (worker) => {
  selectedWorker.value = worker
}

const selectWorkerFromDrawer = () => {
  selectWorker(activeProfile.value)
  profileDrawer.value = false
}

const resetForm = () => {
  selectedWorker.value = null
  form.notes = ''
  form.remarks = ''
  form.priority = 'High'
  form.completionDate = ''
  form.completionTime = '1 Day'
  Object.keys(form.checks).forEach(k => form.checks[k] = false)
}

const confirmAssignment = () => {
  if (selectedWorker.value) showConfirm.value = true
}

const processAssignment = async () => {
  if (!selectedWorker.value) return
  isSubmitting.value = true
  assignError.value = ''
  try {
    await axios.patch(`${API_BASE}/complaints/${route.params.id}/assign-worker`, {
      worker_id: selectedWorker.value.id,
      priority: form.priority,
      notes: form.notes,
      remarks: form.remarks,
      expectedCompletionDate: form.completionDate || undefined,
      expectedDuration: form.completionTime,
      checks: { ...form.checks },
    }, authHeaders())
    showConfirm.value = false
    showSuccess.value = true
  } catch (err) {
    assignError.value = err.response?.data?.message || 'Failed to assign worker.'
  } finally {
    isSubmitting.value = false
  }
}

const handleKeydown = (event) => {
  if (event.key === 'Escape') {
    if (showConfirm.value) showConfirm.value = false
    else if (profileDrawer.value) profileDrawer.value = false
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  fetchAll()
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

/* Single-column KPI cards on very small phones (320px) */
@media (max-width: 349px) {
  .summary-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}

.animate-fade-in {
  animation: fadeIn 0.2s ease-out forwards;
}

.animate-slide-in {
  animation: slideIn 0.28s cubic-bezier(0.16, 1, 0.3, 1) forwards;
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
</style>