<template>
  <div class="w-full max-w-[1400px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Breadcrumb & Header -->
    <header class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 min-w-0">
      <div class="min-w-0">
        <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-1.5 text-xs sm:text-[13px] font-medium text-slate-500 mb-2">
          <router-link
            to="/worker/dashboard"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Dashboard
          </router-link>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Profile</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <User class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Worker Profile
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Manage your personal information and view your work performance.
            </p>
          </div>
        </div>
      </div>
    </header>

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
      <p class="text-sm font-medium text-slate-500">Loading profile…</p>
    </div>

    <!-- Error State -->
    <div
      v-else-if="loadError"
      role="alert"
      class="bg-red-50/90 border border-red-200/80 rounded-2xl p-6 sm:p-8 text-center shadow-sm flex flex-col items-center gap-3"
    >
      <div class="w-12 h-12 rounded-2xl bg-white text-red-500 ring-1 ring-inset ring-red-200 flex items-center justify-center shadow-sm">
        <AlertCircle class="w-6 h-6" aria-hidden="true" />
      </div>
      <p class="text-sm font-semibold text-red-700 max-w-md break-words">{{ loadError }}</p>
      <button
        type="button"
        @click="loadProfile"
        class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Main Two-Column Layout -->
    <div v-else class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- LEFT COLUMN: Profile & Details (4 cols) -->
      <aside class="xl:col-span-4 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-5 sm:gap-6 min-w-0">

        <!-- Profile Overview Card -->
        <section
          aria-label="Profile Overview"
          class="md:col-span-2 xl:col-span-1 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden relative flex flex-col items-center text-center min-w-0"
        >
          <!-- Banner -->
          <div class="w-full h-24 sm:h-28 bg-gradient-to-br from-[#1E3A8A] via-[#1E40AF] to-[#2563EB] relative overflow-hidden shrink-0" aria-hidden="true">
            <div class="absolute -top-12 -right-8 w-40 h-40 bg-white opacity-10 rounded-full blur-2xl"></div>
            <div class="absolute -bottom-10 -left-8 w-36 h-36 bg-blue-300 opacity-15 rounded-full blur-2xl"></div>
          </div>

          <div class="px-5 sm:px-6 pb-6 w-full flex flex-col items-center min-w-0">
            <!-- Avatar -->
            <div class="relative -mt-12 sm:-mt-14 mb-3.5 shrink-0">
              <img
                v-if="profile.profile_photo"
                :src="photoSrc"
                :alt="profile.name || 'Worker profile photo'"
                class="w-24 h-24 sm:w-28 sm:h-28 rounded-full object-cover ring-4 ring-white shadow-lg bg-white"
              />
              <div
                v-else
                class="w-24 h-24 sm:w-28 sm:h-28 rounded-full ring-4 ring-white shadow-lg bg-gradient-to-br from-[#1E40AF] to-[#2563EB] text-white flex items-center justify-center text-2xl sm:text-3xl font-extrabold select-none"
                aria-hidden="true"
              >
                {{ initials }}
              </div>
            </div>

            <!-- Name & Verified Badge -->
            <h2 class="text-xl sm:text-[22px] font-extrabold text-slate-900 tracking-tight flex flex-wrap items-center justify-center gap-1.5 leading-snug break-words max-w-full">
              <span>{{ profile.name }}</span>
              <span title="Verified Worker" aria-label="Verified Worker" class="inline-flex items-center shrink-0">
                <BadgeCheck class="w-5 h-5 text-[#2563EB]" aria-hidden="true" />
              </span>
            </h2>

            <p class="text-xs sm:text-sm font-bold text-[#2563EB] mt-1 leading-snug break-words max-w-full">
              {{ profile.designation || 'Field Worker' }} • {{ profile.department || 'Unassigned' }}
            </p>

            <span class="inline-flex items-center px-2.5 py-0.5 mt-2.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 text-[11px] font-bold text-slate-600 font-mono tabular-nums break-all">
              ID: {{ profile.empId }}
            </span>

            <!-- Location & Phone -->
            <div v-if="profile.city || profile.phone" class="flex flex-wrap justify-center gap-2 mt-4 w-full">
              <span
                v-if="profile.city"
                class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-slate-50 border border-slate-200/70 text-xs sm:text-[13px] font-medium text-slate-600 max-w-full"
              >
                <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ profile.city }}<span v-if="profile.state">, {{ profile.state }}</span></span>
              </span>
              <span
                v-if="profile.phone"
                class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-slate-50 border border-slate-200/70 text-xs sm:text-[13px] font-medium text-slate-600 tabular-nums max-w-full"
              >
                <Phone class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ profile.phone }}</span>
              </span>
            </div>

            <!-- Action Buttons -->
            <div class="flex flex-col min-[340px]:flex-row w-full gap-2.5 mt-6">
              <button
                type="button"
                @click="openEditModal"
                class="flex-1 min-h-[42px] py-2.5 px-4 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white text-sm font-bold rounded-xl transition-all shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                Edit Profile
              </button>
              <button
                type="button"
                @click="openPasswordModal"
                class="flex-1 min-h-[42px] py-2.5 px-4 bg-white hover:bg-slate-50 active:scale-[0.98] border border-slate-200/90 hover:border-slate-300 text-slate-700 text-sm font-bold rounded-xl transition-all shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Password
              </button>
            </div>
          </div>
        </section>

        <!-- Professional Information -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 sm:p-6 min-w-0">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <Briefcase class="w-4 h-4" />
            </span>
            <span>Professional Info</span>
          </h3>
          <dl class="divide-y divide-slate-100">
            <div
              v-for="(val, label) in professionalInfo"
              :key="label"
              class="flex flex-col min-[380px]:flex-row min-[380px]:justify-between min-[380px]:items-baseline gap-0.5 min-[380px]:gap-3 py-3 first:pt-1 last:pb-0 min-w-0"
            >
              <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] shrink-0">{{ label }}</dt>
              <dd class="text-sm font-semibold text-slate-900 min-[380px]:text-right wrap-anywhere min-w-0 tabular-nums">
                {{ val || '—' }}
              </dd>
            </div>
          </dl>
        </section>

        <!-- Personal Information -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 sm:p-6 min-w-0">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <User class="w-4 h-4" />
            </span>
            <span>Personal Info</span>
          </h3>
          <dl class="divide-y divide-slate-100">
            <div
              v-for="(val, label) in personalInfo"
              :key="label"
              class="flex flex-col min-[380px]:flex-row min-[380px]:justify-between min-[380px]:items-baseline gap-0.5 min-[380px]:gap-3 py-3 first:pt-1 last:pb-0 min-w-0"
            >
              <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] shrink-0">{{ label }}</dt>
              <dd class="text-sm font-semibold text-slate-900 min-[380px]:text-right wrap-anywhere min-w-0 tabular-nums">
                {{ val || '—' }}
              </dd>
            </div>
          </dl>
        </section>

      </aside>

      <!-- RIGHT COLUMN: Performance & History (8 cols) -->
      <div class="xl:col-span-8 space-y-5 sm:space-y-6 min-w-0">

        <!-- Quick Actions Top Bar -->
        <nav aria-label="Quick Actions" class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
          <router-link
            to="/worker/tasks"
            class="group relative bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 overflow-hidden min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></span>
            <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
              <ClipboardCheck class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
            </span>
            <span class="text-xs sm:text-sm font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">Assigned Tasks</span>
          </router-link>

          <router-link
            to="/worker/completed"
            class="group relative bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 overflow-hidden min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></span>
            <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
              <CheckCircle class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
            </span>
            <span class="text-xs sm:text-sm font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">Completed</span>
          </router-link>

          <router-link
            to="/worker/notifications"
            class="group relative bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 overflow-hidden min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></span>
            <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
              <Bell class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
            </span>
            <span class="text-xs sm:text-sm font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">Notifications</span>
          </router-link>

          <router-link
            to="/worker/dashboard"
            class="group relative bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 overflow-hidden min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></span>
            <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
              <Activity class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
            </span>
            <span class="text-xs sm:text-sm font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">Dashboard</span>
          </router-link>
        </nav>

        <!-- Performance Summary (KPIs) -->
        <section aria-label="Performance Summary" class="stats-grid grid grid-cols-2 sm:grid-cols-3 gap-3 sm:gap-4">
          <article class="group relative col-span-2 sm:col-span-1 bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center sm:flex-col sm:items-start justify-between gap-3 min-w-0 overflow-hidden hover:border-emerald-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
            <div class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-emerald-400 via-emerald-500 to-teal-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></div>
            <div class="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200" aria-hidden="true">
              <CheckCircle class="w-5 h-5" />
            </div>
            <div class="min-w-0 flex-1 sm:flex-none text-right sm:text-left">
              <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums">
                {{ profile.completedCount ?? 0 }}
              </p>
              <span class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mt-1.5 leading-tight">Completed Tasks</span>
            </div>
          </article>

          <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
            <div class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></div>
            <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200" aria-hidden="true">
              <Clock class="w-5 h-5" />
            </div>
            <div class="min-w-0">
              <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
                {{ profile.avgCompletionHours != null ? profile.avgCompletionHours + 'h' : '—' }}
              </p>
              <span class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mt-1.5 leading-tight">Avg Completion</span>
            </div>
          </article>

          <article class="group relative bg-white p-4 sm:p-5 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex flex-col justify-between min-w-0 overflow-hidden hover:border-amber-300/85 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200">
            <div class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500 opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none" aria-hidden="true"></div>
            <div class="w-10 h-10 rounded-xl bg-amber-50 text-amber-500 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0 mb-3 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200" aria-hidden="true">
              <Star class="w-5 h-5" />
            </div>
            <div class="min-w-0">
              <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
                {{ profile.avgRating != null ? profile.avgRating : '—' }}
              </p>
              <span class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mt-1.5 leading-tight">Citizen Rating</span>
            </div>
          </article>
        </section>

        <!-- Work History -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
          <div class="px-5 py-4 border-b border-slate-100 bg-slate-50/60">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <ClipboardCheck class="w-4 h-4" />
              </span>
              <span>Recent Work History</span>
            </h3>
          </div>

          <div v-if="workHistory.length === 0" class="px-6 py-12 text-center">
            <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3">
              <ClipboardCheck class="w-6 h-6 text-slate-300" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500">No completed tasks yet.</p>
          </div>

          <template v-else>
            <!-- Desktop & Tablet Table -->
            <div class="hidden md:block table-scroll overflow-x-auto">
              <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
                <thead class="bg-slate-50/90 text-slate-500 font-semibold text-[11px] uppercase tracking-[0.06em] border-b border-slate-200/80">
                  <tr>
                    <th scope="col" class="px-5 py-3.5">Complaint ID</th>
                    <th scope="col" class="px-5 py-3.5">Category</th>
                    <th scope="col" class="px-5 py-3.5">Completed On</th>
                    <th scope="col" class="px-5 py-3.5">Rating</th>
                    <th scope="col" class="px-5 py-3.5 text-right">Action</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 bg-white">
                  <tr
                    v-for="work in workHistory"
                    :key="work.id"
                    class="hover:bg-slate-50/80 transition-colors"
                  >
                    <td class="px-5 py-3.5 align-middle">
                      <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-bold text-slate-800 tabular-nums">
                        {{ work.id }}
                      </span>
                    </td>
                    <td class="px-5 py-3.5 align-middle text-slate-600 text-xs sm:text-sm font-medium">{{ work.category }}</td>
                    <td class="px-5 py-3.5 align-middle text-slate-600 text-xs sm:text-sm font-medium tabular-nums">{{ work.date }}</td>
                    <td class="px-5 py-3.5 align-middle">
                      <div
                        v-if="work.rating"
                        class="flex items-center gap-0.5"
                        role="img"
                        :aria-label="`Rated ${work.rating} out of 5 stars`"
                      >
                        <Star
                          v-for="i in 5"
                          :key="i"
                          class="w-3.5 h-3.5 shrink-0"
                          :class="i <= work.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-200 fill-slate-200'"
                          aria-hidden="true"
                        />
                      </div>
                      <span v-else class="text-xs text-slate-400 font-medium">No feedback yet</span>
                    </td>
                    <td class="px-5 py-3.5 align-middle text-right">
                      <router-link
                        :to="`/worker/task/${work.raw_id}`"
                        class="min-h-[34px] inline-flex items-center px-3 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-lg hover:bg-blue-50 hover:text-[#2563EB] hover:border-blue-200 transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                      >
                        Details
                      </router-link>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Mobile Cards -->
            <div class="md:hidden divide-y divide-slate-100">
              <article
                v-for="work in workHistory"
                :key="work.id"
                class="p-4 space-y-2.5 min-w-0"
              >
                <div class="flex flex-wrap items-center justify-between gap-2">
                  <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-bold text-slate-800 tabular-nums">
                    {{ work.id }}
                  </span>
                  <span class="inline-flex items-center gap-1 text-[11px] font-medium text-slate-500 tabular-nums">
                    <Calendar class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>{{ work.date }}</span>
                  </span>
                </div>

                <p class="text-sm font-semibold text-slate-800 break-words">{{ work.category }}</p>

                <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-100">
                  <div
                    v-if="work.rating"
                    class="flex items-center gap-0.5"
                    role="img"
                    :aria-label="`Rated ${work.rating} out of 5 stars`"
                  >
                    <Star
                      v-for="i in 5"
                      :key="i"
                      class="w-4 h-4 shrink-0"
                      :class="i <= work.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-200 fill-slate-200'"
                      aria-hidden="true"
                    />
                  </div>
                  <span v-else class="text-xs text-slate-400 font-medium">No feedback yet</span>

                  <router-link
                    :to="`/worker/task/${work.raw_id}`"
                    class="min-h-[36px] inline-flex items-center justify-center gap-1 px-3.5 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl hover:bg-blue-50 hover:text-[#2563EB] hover:border-blue-200 transition-colors shadow-sm"
                  >
                    <span>Details</span>
                    <ChevronRight class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                  </router-link>
                </div>
              </article>
            </div>
          </template>
        </section>

        <!-- Security -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 sm:p-6 min-w-0">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0" aria-hidden="true">
              <Lock class="w-4 h-4" />
            </span>
            <span>Security Settings</span>
          </h3>
          <div class="space-y-3">
            <button
              type="button"
              @click="openPasswordModal"
              class="w-full p-3.5 sm:p-4 bg-slate-50/90 hover:bg-blue-50/50 border border-slate-200/90 hover:border-blue-200 rounded-xl flex items-center justify-between gap-3 transition-all group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span class="text-sm font-bold text-slate-700 group-hover:text-[#1E40AF] flex items-center gap-2.5 transition-colors">
                <span class="w-8 h-8 rounded-lg bg-white ring-1 ring-inset ring-slate-200/80 group-hover:ring-blue-200 flex items-center justify-center shrink-0 transition-colors" aria-hidden="true">
                  <Key class="w-4 h-4 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
                </span>
                <span>Change Password</span>
              </span>
              <ChevronRight class="w-4 h-4 text-slate-400 group-hover:text-[#2563EB] group-hover:translate-x-0.5 transition-all shrink-0" aria-hidden="true" />
            </button>

            <div
              v-if="profile.lastLogin"
              class="p-3.5 sm:p-4 bg-slate-50/50 border border-slate-200/70 rounded-xl"
            >
              <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1">Last Login</p>
              <p class="text-sm text-slate-900 font-semibold tabular-nums break-words">{{ profile.lastLogin }}</p>
            </div>
          </div>
        </section>

      </div>
    </div>

    <!-- Edit Profile Modal -->
    <Teleport to="body">
      <div
        v-if="isEditModalOpen"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 animate-fade-in-backdrop"
      >
        <div class="absolute inset-0 bg-slate-950/55 backdrop-blur-[2px]" @click="isEditModalOpen = false"></div>
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="edit-profile-title"
          class="relative bg-white rounded-2xl w-full max-w-lg shadow-2xl border border-slate-200/80 overflow-hidden flex flex-col max-h-[90vh]"
        >
          <div class="px-5 sm:px-6 py-4 border-b border-slate-100 flex justify-between items-center gap-3 bg-slate-50/80 shrink-0">
            <h3 id="edit-profile-title" class="font-extrabold text-lg text-slate-900 tracking-tight">Edit Profile</h3>
            <button
              type="button"
              @click="isEditModalOpen = false"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <form @submit.prevent="saveProfile" class="flex flex-col flex-1 min-h-0">
            <div class="p-5 sm:p-6 space-y-5 overflow-y-auto custom-scrollbar">
              <div
                v-if="editError"
                role="alert"
                class="flex items-start gap-2 p-3 bg-red-50/90 border border-red-200/80 text-red-700 text-xs sm:text-sm font-medium rounded-xl"
              >
                <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
                <span class="break-words">{{ editError }}</span>
              </div>

              <!-- Profile Photo -->
              <div class="flex flex-wrap items-center gap-4 p-3.5 bg-slate-50/80 border border-slate-200/70 rounded-2xl">
                <img
                  v-if="profile.profile_photo"
                  :src="photoSrc"
                  :alt="profile.name || 'Worker profile photo'"
                  class="w-16 h-16 rounded-full object-cover ring-2 ring-white shadow-sm bg-white shrink-0"
                />
                <div
                  v-else
                  class="w-16 h-16 rounded-full ring-2 ring-white shadow-sm bg-gradient-to-br from-[#1E40AF] to-[#2563EB] text-white flex items-center justify-center text-lg font-extrabold shrink-0 select-none"
                  aria-hidden="true"
                >
                  {{ initials }}
                </div>
                <div class="flex flex-col items-start gap-1.5 min-w-0">
                  <label class="min-h-[36px] px-3.5 py-1.5 bg-white hover:bg-slate-100 border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl shadow-sm transition-colors inline-flex items-center gap-2 cursor-pointer focus-within:ring-2 focus-within:ring-[#2563EB]/40">
                    <Loader2 v-if="photoUploading" class="w-3.5 h-3.5 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
                    <Upload v-else class="w-3.5 h-3.5 text-slate-500 shrink-0" aria-hidden="true" />
                    <span>{{ photoUploading ? 'Uploading…' : 'Upload New Photo' }}</span>
                    <input type="file" accept="image/*" class="sr-only" @change="handlePhotoUpload" :disabled="photoUploading" />
                  </label>
                  <button
                    v-if="profile.profile_photo"
                    type="button"
                    @click="handlePhotoRemove"
                    class="text-xs font-bold text-red-600 hover:text-red-700 hover:underline px-1 rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
                  >
                    Remove photo
                  </button>
                </div>
              </div>

              <!-- Fields -->
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label for="edit-name" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Full Name</label>
                  <input
                    id="edit-name"
                    type="text"
                    v-model="editForm.name"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div>
                  <label for="edit-phone" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Phone Number</label>
                  <input
                    id="edit-phone"
                    type="text"
                    v-model="editForm.phone"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 tabular-nums focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div>
                  <label for="edit-gender" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Gender</label>
                  <div class="relative">
                    <select
                      id="edit-gender"
                      v-model="editForm.gender"
                      class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                    >
                      <option value="">—</option>
                      <option value="Male">Male</option>
                      <option value="Female">Female</option>
                      <option value="Other">Other</option>
                    </select>
                    <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                  </div>
                </div>
                <div>
                  <label for="edit-dob" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Date of Birth</label>
                  <input
                    id="edit-dob"
                    type="date"
                    v-model="editForm.dob"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 tabular-nums focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div>
                  <label for="edit-emergency" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Emergency Contact</label>
                  <input
                    id="edit-emergency"
                    type="text"
                    v-model="editForm.emergencyContact"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 tabular-nums focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div>
                  <label for="edit-city" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">City</label>
                  <input
                    id="edit-city"
                    type="text"
                    v-model="editForm.city"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div>
                  <label for="edit-state" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">State</label>
                  <input
                    id="edit-state"
                    type="text"
                    v-model="editForm.state"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div>
                  <label for="edit-pincode" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Pincode</label>
                  <input
                    id="edit-pincode"
                    type="text"
                    v-model="editForm.pincode"
                    class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 tabular-nums focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                  />
                </div>
                <div class="sm:col-span-2">
                  <label for="edit-address" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Residential Address</label>
                  <textarea
                    id="edit-address"
                    rows="2"
                    v-model="editForm.address"
                    class="w-full p-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-none custom-scrollbar"
                  ></textarea>
                </div>
              </div>
            </div>

            <div class="px-5 sm:px-6 py-4 border-t border-slate-100 bg-slate-50/80 flex flex-col-reverse sm:flex-row sm:justify-end gap-2.5 shrink-0">
              <button
                type="button"
                @click="isEditModalOpen = false"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2 bg-white border border-slate-200/90 text-slate-700 font-bold rounded-xl hover:bg-slate-100 transition-colors text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="savingProfile"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white font-bold rounded-xl transition-all shadow-sm text-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                <Loader2 v-if="savingProfile" class="w-4 h-4 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
                <span>{{ savingProfile ? 'Saving…' : 'Save Changes' }}</span>
              </button>
            </div>
          </form>
        </div>
      </div>
    </Teleport>

    <!-- Change Password Modal -->
    <Teleport to="body">
      <div
        v-if="isPasswordModalOpen"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 animate-fade-in-backdrop"
      >
        <div class="absolute inset-0 bg-slate-950/55 backdrop-blur-[2px]" @click="isPasswordModalOpen = false"></div>
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="change-password-title"
          class="relative bg-white rounded-2xl w-full max-w-sm shadow-2xl border border-slate-200/80 overflow-hidden flex flex-col max-h-[90vh]"
        >
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center gap-3 bg-slate-50/80 shrink-0">
            <h3 id="change-password-title" class="font-extrabold text-lg text-slate-900 tracking-tight">Change Password</h3>
            <button
              type="button"
              @click="isPasswordModalOpen = false"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <form @submit.prevent="submitPasswordChange" class="flex flex-col flex-1 min-h-0">
            <div class="p-5 sm:p-6 space-y-4 overflow-y-auto custom-scrollbar">
              <div
                v-if="passwordError"
                role="alert"
                class="flex items-start gap-2 p-3 bg-red-50/90 border border-red-200/80 text-red-700 text-xs sm:text-sm font-medium rounded-xl"
              >
                <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
                <span class="break-words">{{ passwordError }}</span>
              </div>

              <div>
                <label for="pw-current" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Current Password</label>
                <input
                  id="pw-current"
                  type="password"
                  autocomplete="current-password"
                  v-model="passwordForm.current"
                  class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
              <div>
                <label for="pw-new" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">New Password</label>
                <input
                  id="pw-new"
                  type="password"
                  autocomplete="new-password"
                  v-model="passwordForm.next"
                  class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
              <div>
                <label for="pw-confirm" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5">Confirm New Password</label>
                <input
                  id="pw-confirm"
                  type="password"
                  autocomplete="new-password"
                  v-model="passwordForm.confirm"
                  class="w-full h-10 px-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                />
              </div>
            </div>

            <div class="px-5 py-4 border-t border-slate-100 bg-slate-50/80 flex flex-col gap-2 shrink-0">
              <button
                type="submit"
                :disabled="changingPassword"
                class="w-full min-h-[42px] py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white font-bold rounded-xl transition-all shadow-sm text-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                <Loader2 v-if="changingPassword" class="w-4 h-4 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
                <span>{{ changingPassword ? 'Updating…' : 'Update Password' }}</span>
              </button>
              <button
                type="button"
                @click="isPasswordModalOpen = false"
                class="w-full min-h-[42px] py-2.5 bg-white border border-slate-200/90 text-slate-700 font-bold rounded-xl hover:bg-slate-100 transition-colors text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      </div>
    </Teleport>

  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import {
  BadgeCheck, MapPin, Phone, Briefcase, User, ClipboardCheck, CheckCircle, Clock,
  Bell, Activity, Star, Lock, Key, ChevronRight, ChevronDown, X, Upload,
  Calendar, Loader2, AlertCircle, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

// --- State ---
const loading = ref(true)
const loadError = ref('')
const profile = reactive({})
const workHistory = ref([])

const isEditModalOpen = ref(false)
const isPasswordModalOpen = ref(false)
const savingProfile = ref(false)
const editError = ref('')
const photoUploading = ref(false)

const editForm = reactive({
  name: '', phone: '', gender: '', dob: '', emergencyContact: '',
  city: '', state: '', pincode: '', address: ''
})

const passwordForm = reactive({ current: '', next: '', confirm: '' })
const passwordError = ref('')
const changingPassword = ref(false)

const photoSrc = computed(() =>
  profile.profile_photo
    ? (profile.profile_photo.startsWith('http') ? profile.profile_photo : `${API_BASE}/uploads/${profile.profile_photo}`)
    : ''
)

const initials = computed(() => {
  const name = profile.name
  if (!name) return '?'
  return name.trim().split(/\s+/).slice(0, 2).map(n => n[0]?.toUpperCase()).join('')
})

const professionalInfo = computed(() => ({
  'Employee ID': profile.empId,
  'Department': profile.department,
  'Designation': profile.designation,
  'Member Since': profile.memberSince,
}))

const personalInfo = computed(() => ({
  'Full Name': profile.name,
  'Date of Birth': profile.dob,
  'Gender': profile.gender,
  'Email Address': profile.email,
  'Nationality': profile.nationality,
  'Emergency Contact': profile.emergencyContact,
}))

// Keeps the persistent DashboardLayout (sidebar/navbar) in sync — it reads
// its `user` from localStorage once and only refreshes on this event.
function syncStoredUser(patch) {
  let stored = {}
  try {
    stored = JSON.parse(localStorage.getItem('user') || '{}') || {}
  } catch (err) {
    stored = {}
  }
  localStorage.setItem('user', JSON.stringify({ ...stored, ...patch }))
  window.dispatchEvent(new Event('user-updated'))
}

function handleKeydown(event) {
  if (event.key === 'Escape') {
    if (isEditModalOpen.value) isEditModalOpen.value = false
    if (isPasswordModalOpen.value) isPasswordModalOpen.value = false
  }
}

// --- Data loading ---
async function loadProfile() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/profile`, { headers: authHeaders() })
    Object.assign(profile, data.profile)
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load profile.'
  } finally {
    loading.value = false
  }
}

async function loadWorkHistory() {
  try {
    const { data } = await axios.get(`${API_BASE}/worker/tasks`, {
      headers: authHeaders(),
      params: { status: 'completed' }
    })
    workHistory.value = (data.tasks || []).map(t => ({
      id: t.id,
      raw_id: t.raw_id,
      category: t.category,
      rating: t.rating,
      date: t.updated_at ? new Date(t.updated_at).toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' }) : '—'
    }))
  } catch (err) {
    // Non-fatal — the profile summary cards still work without this table.
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  loadProfile()
  loadWorkHistory()
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
})

// --- Edit profile ---
function openEditModal() {
  editForm.name = profile.name || ''
  editForm.phone = profile.phone || ''
  editForm.gender = profile.gender || ''
  editForm.dob = profile.dob || ''
  editForm.emergencyContact = profile.emergencyContact || ''
  editForm.city = profile.city || ''
  editForm.state = profile.state || ''
  editForm.pincode = profile.pincode || ''
  editForm.address = profile.address || ''
  editError.value = ''
  isEditModalOpen.value = true
}

async function saveProfile() {
  editError.value = ''
  if (!editForm.name.trim()) {
    editError.value = 'Name cannot be empty.'
    return
  }
  savingProfile.value = true
  try {
    const { data } = await axios.put(`${API_BASE}/worker/profile`, editForm, { headers: authHeaders() })
    Object.assign(profile, data.profile)
    syncStoredUser({ name: data.profile.name })
    isEditModalOpen.value = false
  } catch (err) {
    editError.value = err.response?.data?.message || 'Failed to update profile.'
  } finally {
    savingProfile.value = false
  }
}

async function handlePhotoUpload(event) {
  const file = event.target.files?.[0]
  if (!file) return
  photoUploading.value = true
  try {
    const formData = new FormData()
    formData.append('photo', file)
    const { data } = await axios.post(`${API_BASE}/worker/profile/photo`, formData, { headers: authHeaders() })
    profile.profile_photo = data.profilePhoto
    syncStoredUser({ profilePhoto: data.profilePhoto })
  } catch (err) {
    editError.value = err.response?.data?.message || 'Failed to upload photo.'
  } finally {
    photoUploading.value = false
    event.target.value = ''
  }
}

async function handlePhotoRemove() {
  try {
    await axios.delete(`${API_BASE}/worker/profile/photo`, { headers: authHeaders() })
    profile.profile_photo = null
    syncStoredUser({ profilePhoto: null })
  } catch (err) {
    editError.value = err.response?.data?.message || 'Failed to remove photo.'
  }
}

// --- Change password ---
function openPasswordModal() {
  passwordForm.current = ''
  passwordForm.next = ''
  passwordForm.confirm = ''
  passwordError.value = ''
  isPasswordModalOpen.value = true
}

async function submitPasswordChange() {
  passwordError.value = ''
  if (!passwordForm.current || !passwordForm.next) {
    passwordError.value = 'Both current and new password are required.'
    return
  }
  if (passwordForm.next.length < 8) {
    passwordError.value = 'New password must be at least 8 characters.'
    return
  }
  if (passwordForm.next !== passwordForm.confirm) {
    passwordError.value = 'New password and confirmation do not match.'
    return
  }
  changingPassword.value = true
  try {
    await axios.post(`${API_BASE}/change-password`, {
      currentPassword: passwordForm.current,
      newPassword: passwordForm.next
    }, { headers: authHeaders() })
    isPasswordModalOpen.value = false
  } catch (err) {
    passwordError.value = err.response?.data?.message || 'Failed to change password.'
  } finally {
    changingPassword.value = false
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.wrap-anywhere {
  overflow-wrap: anywhere;
}

/* Stack all 3 KPI cards cleanly on very small phones (320px) */
@media (max-width: 349px) {
  .stats-grid {
    grid-template-columns: minmax(0, 1fr);
  }
  .stats-grid > :first-child {
    grid-column: span 1 / span 1;
  }
}

.animate-fade-in {
  animation: fadeIn 0.3s ease-out forwards;
}

.animate-fade-in-backdrop {
  animation: fadeInBackdrop 0.2s ease-out forwards;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(5px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInBackdrop {
  from { opacity: 0; }
  to { opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in,
  .animate-fade-in-backdrop {
    animation: none;
  }
}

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