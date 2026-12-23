<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Header & Breadcrumbs -->
    <header class="flex flex-col md:flex-row md:items-end justify-between gap-4 min-w-0">
      <div class="min-w-0">
        <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-1.5 text-xs sm:text-[13px] font-medium text-slate-500 mb-2">
          <router-link
            to="/worker/dashboard"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Dashboard
          </router-link>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Department Applications</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <Building2 class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Department Applications
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Apply to departments and track your application status.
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
      <p class="text-sm font-medium text-slate-500">Loading departments…</p>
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
        @click="loadData"
        class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <template v-else>
      <!-- Top Statistics Grid -->
      <section aria-label="Application Statistics" class="grid grid-cols-2 md:grid-cols-3 xl:grid-cols-6 gap-3 sm:gap-3.5">
        <article
          v-for="stat in topStats"
          :key="stat.label"
          class="group relative bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col justify-between min-w-0 overflow-hidden"
        >
          <div
            class="absolute top-0 inset-x-0 h-[2px] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
            :class="stat.accent"
            aria-hidden="true"
          ></div>
          <div class="flex items-center mb-3">
            <div
              :class="[
                'w-9 h-9 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200',
                stat.bg,
                stat.text
              ]"
              aria-hidden="true"
            >
              <component :is="stat.icon" class="w-4 h-4" />
            </div>
          </div>
          <div class="min-w-0">
            <h3 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
              {{ stat.value }}
            </h3>
            <span class="block text-[11px] sm:text-xs text-slate-500 font-medium mt-1.5 leading-tight truncate">
              {{ stat.label }}
            </span>
          </div>
        </article>
      </section>

      <!-- Search & Filter Section -->
      <section
        id="browse"
        aria-label="Search and Sort Departments"
        class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] flex flex-col sm:flex-row gap-3 sm:items-center justify-between"
      >
        <div class="w-full sm:flex-1 sm:max-w-md relative min-w-0">
          <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search departments or codes..."
            aria-label="Search departments or codes"
            class="w-full h-10 pl-10 pr-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
          />
        </div>

        <div class="w-full sm:w-auto flex flex-col min-[380px]:flex-row items-stretch min-[380px]:items-center gap-2.5 shrink-0">
          <div class="relative w-full min-[380px]:w-44">
            <select
              v-model="sortBy"
              aria-label="Sort departments"
              class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 font-medium text-sm rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
            >
              <option value="Name">Sort by Name</option>
              <option value="Workers">Most Workers</option>
            </select>
            <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
          </div>

          <button
            type="button"
            @click="searchQuery = ''; sortBy = 'Name'"
            class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 bg-slate-100/90 hover:bg-slate-200/80 hover:text-slate-900 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Reset
          </button>
        </div>
      </section>

      <!-- Available Departments Section -->
      <section aria-labelledby="departments-heading" class="space-y-4 sm:space-y-5">
        <div
          v-if="!canApply"
          role="note"
          class="bg-amber-50/85 border border-amber-200/90 rounded-2xl p-4 flex items-start gap-3 shadow-[0_1px_3px_rgba(217,119,6,0.06)]"
        >
          <span
            class="w-8 h-8 rounded-lg bg-amber-100 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0 mt-0.5"
            aria-hidden="true"
          >
            <Clock class="w-4 h-4" />
          </span>
          <p class="text-xs sm:text-sm text-amber-800 leading-relaxed font-medium break-words">
            You have an ongoing task, so new department applications are disabled until it's marked Resolved. You can still track existing applications below.
          </p>
        </div>

        <h2 id="departments-heading" class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight flex items-center gap-2.5">
          <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <Building2 class="w-4 h-4" />
          </span>
          <span>Departments</span>
        </h2>

        <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4 sm:gap-5">
          <article
            v-for="dept in filteredDepartments"
            :key="dept.id"
            class="group relative bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/70 hover:shadow-[0_12px_28px_-14px_rgba(15,23,42,0.16)] hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col h-full overflow-hidden min-w-0"
          >
            <!-- Top Accent Hairline on Hover -->
            <div
              class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
              :class="deptAccentClass(dept.applicationStatus)"
              aria-hidden="true"
            ></div>

            <div class="p-4 sm:p-5 flex-1 flex flex-col min-w-0">
              <!-- Card Header (flex-wrap prevents title overlap on 320px) -->
              <div class="flex flex-wrap items-start justify-between gap-2.5 mb-3.5 min-w-0">
                <div class="flex items-start gap-3 min-w-[160px] flex-1">
                  <div
                    class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
                    aria-hidden="true"
                  >
                    <Building2 class="w-5 h-5" />
                  </div>
                  <div class="min-w-0 flex-1">
                    <h3 class="font-extrabold text-[15px] sm:text-base text-slate-900 leading-snug group-hover:text-[#2563EB] transition-colors break-words">
                      {{ dept.name }}
                    </h3>
                    <span class="inline-flex items-center px-2 py-0.5 mt-1.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-[10px] font-bold text-slate-600">
                      {{ dept.code || 'No code' }}
                    </span>
                  </div>
                </div>

                <span
                  v-if="dept.applicationStatus !== 'Not Applied'"
                  :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset shrink-0', getStatusBgClass(dept.applicationStatus)]"
                >
                  {{ dept.applicationStatus }}
                </span>
              </div>

              <!-- Description -->
              <p class="text-xs sm:text-sm text-slate-600 leading-relaxed mb-4 line-clamp-2 flex-1 break-words">
                {{ dept.description || 'No description available.' }}
              </p>

              <!-- Metadata Panel -->
              <div class="meta-grid grid grid-cols-2 gap-2.5 p-3 rounded-xl bg-slate-50/75 border border-slate-100 mt-auto">
                <div class="min-w-0">
                  <p class="text-[10px] font-bold uppercase tracking-[0.05em] text-slate-500 flex items-center gap-1 mb-0.5">
                    <User class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>Head</span>
                  </p>
                  <p class="font-bold text-slate-900 text-xs sm:text-[13px] truncate">{{ dept.head || '—' }}</p>
                </div>
                <div class="min-w-0 sm:border-l sm:border-slate-200/70 sm:pl-3">
                  <p class="text-[10px] font-bold uppercase tracking-[0.05em] text-slate-500 flex items-center gap-1 mb-0.5">
                    <Users class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>Workers</span>
                  </p>
                  <p class="font-extrabold text-slate-900 text-sm tabular-nums">{{ dept.workerCount }}</p>
                </div>
              </div>
            </div>

            <!-- Card Action Footer -->
            <div class="bg-slate-50/80 border-t border-slate-100 p-3 sm:px-5 sm:py-3.5">
              <button
                v-if="dept.applicationStatus === 'Not Applied' && canApply"
                type="button"
                @click="openApplyModal(dept)"
                class="w-full min-h-[40px] py-2 px-4 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white rounded-xl text-xs sm:text-sm font-bold transition-all shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                Apply Now
              </button>
              <button
                v-else-if="dept.applicationStatus === 'Not Applied' && !canApply"
                type="button"
                disabled
                title="Finish or hand off your current task before applying to a new department."
                class="w-full min-h-[40px] py-2 px-4 bg-slate-100 text-slate-400 border border-slate-200/80 rounded-xl text-xs sm:text-sm font-bold cursor-not-allowed"
              >
                Ongoing Task
              </button>
              <button
                v-else-if="dept.applicationStatus === 'Pending'"
                type="button"
                @click="openWithdrawModal(dept)"
                class="w-full min-h-[40px] py-2 px-4 bg-amber-50 hover:bg-amber-100 active:scale-[0.98] text-amber-700 border border-amber-200/90 rounded-xl text-xs sm:text-sm font-bold transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400/50"
              >
                Withdraw Application
              </button>
              <button
                v-else
                type="button"
                class="w-full min-h-[40px] py-2 px-4 bg-emerald-50 text-emerald-700 border border-emerald-200/90 rounded-xl text-xs sm:text-sm font-bold cursor-default inline-flex items-center justify-center gap-1.5"
              >
                <CheckCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Current Department</span>
              </button>
            </div>
          </article>

          <div
            v-if="filteredDepartments.length === 0"
            class="col-span-full py-12 sm:py-14 px-6 text-center bg-white rounded-2xl border border-slate-200/80 shadow-sm"
          >
            <div class="w-14 h-14 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3.5">
              <Search class="w-6 h-6 text-slate-300" aria-hidden="true" />
            </div>
            <h3 class="text-base sm:text-lg font-extrabold text-slate-900">No departments found</h3>
            <p class="text-slate-500 text-sm mt-1">Try adjusting your search.</p>
          </div>
        </div>
      </section>

      <!-- My Applications Table -->
      <section id="applications" aria-labelledby="history-heading" class="space-y-4 sm:space-y-5">
        <h2 id="history-heading" class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight flex items-center gap-2.5">
          <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <ClipboardList class="w-4 h-4" />
          </span>
          <span>My Application History</span>
        </h2>

        <div
          v-if="applications.length === 0"
          class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-12 text-center"
        >
          <div class="w-14 h-14 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3.5">
            <ClipboardList class="w-6 h-6 text-slate-300" aria-hidden="true" />
          </div>
          <p class="text-sm font-medium text-slate-500">You haven't applied to any departments yet.</p>
        </div>

        <template v-else>
          <!-- Desktop & Tablet Table -->
          <div class="hidden md:block bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden">
            <div class="table-scroll overflow-x-auto">
              <table class="w-full text-left border-collapse whitespace-nowrap">
                <thead>
                  <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] font-semibold uppercase tracking-[0.06em]">
                    <th scope="col" class="px-5 py-3.5">Department</th>
                    <th scope="col" class="px-5 py-3.5">Applied Date</th>
                    <th scope="col" class="px-5 py-3.5">Status</th>
                    <th scope="col" class="px-5 py-3.5">Remark</th>
                    <th scope="col" class="px-5 py-3.5 text-right">Actions</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 text-sm bg-white">
                  <tr
                    v-for="app in applications"
                    :key="app.id"
                    class="hover:bg-slate-50/80 transition-colors"
                  >
                    <td class="px-5 py-4 font-bold text-slate-900">{{ app.departmentName }}</td>
                    <td class="px-5 py-4 text-slate-600 text-xs sm:text-sm font-medium tabular-nums">{{ formatDate(app.appliedAt) }}</td>
                    <td class="px-5 py-4">
                      <span :class="['inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-bold ring-1 ring-inset w-max', getStatusClass(app.status)]">
                        <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0" aria-hidden="true"></span>
                        <span>{{ app.status }}</span>
                      </span>
                    </td>
                    <td class="px-5 py-4 text-slate-500 text-xs max-w-[260px] truncate">
                      {{ app.remark || (app.status === 'Pending' ? 'Awaiting review…' : '—') }}
                    </td>
                    <td class="px-5 py-4 text-right">
                      <button
                        v-if="app.status === 'Pending'"
                        type="button"
                        @click="openWithdrawModalFromApp(app)"
                        class="min-h-[34px] inline-flex items-center px-3 py-1.5 rounded-lg bg-red-50 hover:bg-red-100 text-red-600 border border-red-200/70 text-xs font-bold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
                      >
                        Withdraw
                      </button>
                      <span v-else class="text-sm text-slate-400">—</span>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>

          <!-- Mobile Cards -->
          <div class="md:hidden space-y-3">
            <article
              v-for="app in applications"
              :key="app.id"
              class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] space-y-3 min-w-0"
            >
              <div class="flex flex-wrap justify-between items-start gap-2 min-w-0">
                <h3 class="font-extrabold text-sm text-slate-900 leading-snug break-words min-w-0 flex-1">
                  {{ app.departmentName }}
                </h3>
                <span :class="['inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset shrink-0', getStatusClass(app.status)]">
                  <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0" aria-hidden="true"></span>
                  <span>{{ app.status }}</span>
                </span>
              </div>

              <div class="text-xs text-slate-500 space-y-2">
                <p class="flex items-center gap-1.5 tabular-nums">
                  <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                  <span>Applied: <span class="font-semibold text-slate-800">{{ formatDate(app.appliedAt) }}</span></span>
                </p>
                <p
                  v-if="app.remark"
                  class="italic text-slate-600 bg-slate-50/90 border border-slate-100 border-l-2 border-l-slate-300 rounded-r-xl px-3 py-2 leading-relaxed break-words"
                >
                  "{{ app.remark }}"
                </p>
              </div>

              <button
                v-if="app.status === 'Pending'"
                type="button"
                @click="openWithdrawModalFromApp(app)"
                class="w-full min-h-[40px] py-2 bg-red-50 hover:bg-red-100 text-red-700 border border-red-200/80 rounded-xl text-xs sm:text-sm font-bold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
              >
                Withdraw Application
              </button>
            </article>
          </div>
        </template>
      </section>

      <!-- Tips -->
      <section
        aria-label="Tips for Success"
        class="bg-gradient-to-br from-[#1E3A8A] via-[#1E40AF] to-[#2563EB] rounded-2xl shadow-[0_14px_34px_-12px_rgba(30,64,175,0.4)] ring-1 ring-inset ring-white/15 p-5 sm:p-6 text-white relative overflow-hidden"
      >
        <div class="absolute -top-16 -right-12 w-60 h-60 bg-white opacity-10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="absolute -bottom-20 -left-12 w-56 h-56 bg-blue-300 opacity-15 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="absolute right-2 top-1/2 -translate-y-1/2 opacity-10 pointer-events-none" aria-hidden="true">
          <BadgeCheck class="w-36 h-36 sm:w-44 sm:h-44" />
        </div>

        <div class="relative z-10">
          <h2 class="text-base sm:text-lg font-extrabold tracking-tight mb-3.5 flex items-center gap-2.5">
            <span class="w-9 h-9 rounded-xl bg-white/15 ring-1 ring-inset ring-white/25 flex items-center justify-center shrink-0" aria-hidden="true">
              <Lightbulb class="w-4 h-4 text-amber-300" />
            </span>
            <span>Tips for Success</span>
          </h2>
          <ul class="space-y-2.5 text-xs sm:text-sm text-blue-100 leading-relaxed max-w-3xl">
            <li class="flex items-start gap-2.5">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-blue-200" aria-hidden="true" />
              <span>Keep your profile complete and up to date before applying.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-blue-200" aria-hidden="true" />
              <span>You can only have one pending application per department at a time.</span>
            </li>
            <li class="flex items-start gap-2.5">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-blue-200" aria-hidden="true" />
              <span>An admin reviews every application — you'll be notified either way.</span>
            </li>
          </ul>
        </div>
      </section>
    </template>

    <!-- Apply Modal -->
    <Teleport to="body">
      <div
        v-if="showApplyModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 animate-fade-in-backdrop"
      >
        <div class="absolute inset-0 bg-slate-950/55 backdrop-blur-[2px]" @click="closeModals"></div>
        <div
          role="dialog"
          aria-modal="true"
          :aria-label="`Apply to ${targetDept?.name || 'department'}`"
          class="relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-lg overflow-hidden flex flex-col max-h-[90vh]"
        >
          <div class="px-5 sm:px-6 py-4 border-b border-slate-100 flex items-start justify-between gap-3 shrink-0">
            <div class="min-w-0">
              <h2 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight leading-snug break-words">
                Apply to {{ targetDept?.name }}
              </h2>
              <p class="text-xs sm:text-sm text-slate-500 mt-1">
                Submit a note for the admin reviewing your request.
              </p>
            </div>
            <button
              type="button"
              @click="closeModals"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <form @submit.prevent="submitApplication" class="flex flex-col flex-1 min-h-0">
            <div class="p-5 sm:p-6 overflow-y-auto custom-scrollbar space-y-4">
              <div>
                <label for="apply-note" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">
                  Note to Admin (optional)
                </label>
                <textarea
                  id="apply-note"
                  v-model="applyMessage"
                  rows="3"
                  maxlength="500"
                  class="w-full p-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all custom-scrollbar resize-y"
                  placeholder="Why are you a good fit for this department?"
                ></textarea>
              </div>

              <div
                v-if="applyError"
                role="alert"
                class="flex items-start gap-2 bg-red-50/90 border border-red-200/80 text-red-700 text-xs sm:text-sm font-medium rounded-xl px-3.5 py-2.5"
              >
                <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
                <span class="break-words">{{ applyError }}</span>
              </div>
            </div>

            <div class="px-5 sm:px-6 py-4 bg-slate-50/80 border-t border-slate-100 flex flex-col-reverse sm:flex-row sm:justify-end gap-2.5 shrink-0">
              <button
                type="button"
                @click="closeModals"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2 text-sm font-semibold text-slate-700 bg-white hover:bg-slate-100 border border-slate-200/90 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="submitting"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2 text-sm font-bold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                <Loader2 v-if="submitting" class="w-4 h-4 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
                <span>{{ submitting ? 'Submitting…' : 'Submit Application' }}</span>
              </button>
            </div>
          </form>
        </div>
      </div>
    </Teleport>

    <!-- Withdraw Modal -->
    <Teleport to="body">
      <div
        v-if="showWithdrawModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 animate-fade-in-backdrop"
      >
        <div class="absolute inset-0 bg-slate-950/60 backdrop-blur-[2px]" @click="closeModals"></div>
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Withdraw Application"
          class="relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-sm overflow-hidden max-h-[90vh] flex flex-col"
        >
          <div class="p-6 text-center overflow-y-auto custom-scrollbar">
            <div class="w-14 h-14 bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 rounded-2xl flex items-center justify-center mx-auto mb-4">
              <AlertTriangle class="w-7 h-7" aria-hidden="true" />
            </div>
            <h2 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight mb-2">Withdraw Application?</h2>
            <p class="text-sm text-slate-600 leading-relaxed mb-4 break-words">
              Are you sure you want to withdraw your pending application for <strong class="text-slate-900">{{ withdrawTarget?.name || withdrawTarget?.departmentName }}</strong>?
            </p>
            <div
              v-if="withdrawError"
              role="alert"
              class="flex items-start gap-2 bg-red-50/90 border border-red-200/80 text-red-700 text-xs sm:text-sm font-medium rounded-xl px-3.5 py-2.5 text-left"
            >
              <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="break-words">{{ withdrawError }}</span>
            </div>
          </div>

          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex flex-col-reverse min-[340px]:flex-row gap-2.5 shrink-0">
            <button
              type="button"
              @click="closeModals"
              class="flex-1 min-h-[42px] px-4 py-2.5 text-sm font-bold text-slate-700 bg-white border border-slate-300/90 hover:bg-slate-100 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Cancel
            </button>
            <button
              type="button"
              @click="confirmWithdraw"
              :disabled="submitting"
              class="flex-1 min-h-[42px] px-4 py-2.5 text-sm font-bold text-white bg-red-600 hover:bg-red-700 active:scale-[0.98] rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/50"
            >
              <Loader2 v-if="submitting" class="w-4 h-4 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
              <span>{{ submitting ? 'Withdrawing…' : 'Withdraw' }}</span>
            </button>
          </div>
        </div>
      </div>
    </Teleport>

  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import {
  Building2, Briefcase, ShieldCheck, Clock, AlertTriangle,
  ClipboardList, Search, Lightbulb, BadgeCheck, CheckCircle,
  ChevronRight, ChevronDown, AlertCircle, Loader2, RefreshCw,
  X, User, Users, Calendar
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const loading = ref(true)
const loadError = ref('')
const departments = ref([])
const canApply = ref(true)
const applications = ref([])

const searchQuery = ref('')
const sortBy = ref('Name')

const showApplyModal = ref(false)
const showWithdrawModal = ref(false)
const targetDept = ref(null)
const withdrawTarget = ref(null)
const applyMessage = ref('')
const applyError = ref('')
const withdrawError = ref('')
const submitting = ref(false)

const topStats = computed(() => {
  const pending = applications.value.filter(a => a.status === 'Pending').length
  const approved = applications.value.filter(a => a.status === 'Approved').length
  const rejected = applications.value.filter(a => a.status === 'Rejected').length
  return [
    { label: 'Available Depts', value: departments.value.length, icon: Building2, bg: 'bg-slate-100', text: 'text-slate-600', accent: 'bg-gradient-to-r from-slate-400 via-slate-500 to-slate-600' },
    { label: 'Applied', value: applications.value.length, icon: Briefcase, bg: 'bg-blue-50', text: 'text-[#2563EB]', accent: 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]' },
    { label: 'Approved', value: approved, icon: ShieldCheck, bg: 'bg-emerald-50', text: 'text-emerald-600', accent: 'bg-gradient-to-r from-emerald-400 via-emerald-500 to-teal-500' },
    { label: 'Pending', value: pending, icon: Clock, bg: 'bg-amber-50', text: 'text-amber-600', accent: 'bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500' },
    { label: 'Rejected', value: rejected, icon: AlertTriangle, bg: 'bg-red-50', text: 'text-red-600', accent: 'bg-gradient-to-r from-red-500 via-red-600 to-rose-500' },
    { label: 'Total Apps', value: applications.value.length, icon: ClipboardList, bg: 'bg-purple-50', text: 'text-purple-600', accent: 'bg-gradient-to-r from-purple-500 via-purple-600 to-indigo-500' },
  ]
})

const filteredDepartments = computed(() => {
  let result = departments.value
  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase()
    result = result.filter(d => d.name.toLowerCase().includes(q) || (d.code || '').toLowerCase().includes(q))
  }
  result = [...result]
  if (sortBy.value === 'Workers') {
    result.sort((a, b) => b.workerCount - a.workerCount)
  } else {
    result.sort((a, b) => a.name.localeCompare(b.name))
  }
  return result
})

const getStatusClass = (status) => {
  switch (status) {
    case 'Approved': return 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
    case 'Pending': return 'bg-amber-50 text-amber-700 ring-amber-600/20'
    case 'Rejected': return 'bg-red-50 text-red-700 ring-red-600/20'
    case 'Withdrawn': return 'bg-slate-100 text-slate-600 ring-slate-500/20'
    default: return 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
}

const getStatusBgClass = (status) => {
  switch (status) {
    case 'Current': return 'bg-emerald-50 text-emerald-700 ring-emerald-600/25'
    case 'Pending': return 'bg-amber-50 text-amber-700 ring-amber-600/25'
    default: return 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
}

const deptAccentClass = (status) => {
  switch (status) {
    case 'Current': return 'from-emerald-400 via-emerald-500 to-teal-500'
    case 'Pending': return 'from-amber-400 via-amber-500 to-orange-500'
    default: return 'from-[#1E40AF] via-[#2563EB] to-[#3B82F6]'
  }
}

function formatDate(iso) {
  if (!iso) return '—'
  return new Date(iso).toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' })
}

function closeModals() {
  showApplyModal.value = false
  showWithdrawModal.value = false
  targetDept.value = null
  withdrawTarget.value = null
  applyMessage.value = ''
  applyError.value = ''
  withdrawError.value = ''
}

function openApplyModal(dept) {
  if (!canApply.value) return
  targetDept.value = dept
  applyMessage.value = ''
  applyError.value = ''
  showApplyModal.value = true
}

function openWithdrawModal(dept) {
  withdrawTarget.value = { ...dept, applicationId: dept.application?.id }
  withdrawError.value = ''
  showWithdrawModal.value = true
}

function openWithdrawModalFromApp(app) {
  withdrawTarget.value = { departmentName: app.departmentName, applicationId: app.id }
  withdrawError.value = ''
  showWithdrawModal.value = true
}

function handleKeydown(event) {
  if (event.key === 'Escape' && (showApplyModal.value || showWithdrawModal.value)) {
    closeModals()
  }
}

async function loadData() {
  loading.value = true
  loadError.value = ''
  try {
    const [deptRes, appRes] = await Promise.all([
      axios.get(`${API_BASE}/worker/departments`, { headers: authHeaders() }),
      axios.get(`${API_BASE}/worker/department-applications`, { headers: authHeaders() })
    ])
    departments.value = deptRes.data.departments || []
    canApply.value = deptRes.data.canApply !== false
    applications.value = appRes.data.applications || []
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load departments.'
  } finally {
    loading.value = false
  }
}

async function submitApplication() {
  if (!targetDept.value) return
  submitting.value = true
  applyError.value = ''
  try {
    await axios.post(`${API_BASE}/worker/department-applications`, {
      departmentId: targetDept.value.id,
      message: applyMessage.value.trim()
    }, { headers: authHeaders() })
    closeModals()
    await loadData()
  } catch (err) {
    applyError.value = err.response?.data?.message || 'Failed to submit application.'
  } finally {
    submitting.value = false
  }
}

async function confirmWithdraw() {
  if (!withdrawTarget.value?.applicationId) return
  submitting.value = true
  withdrawError.value = ''
  try {
    await axios.delete(`${API_BASE}/worker/department-applications/${withdrawTarget.value.applicationId}`, { headers: authHeaders() })
    closeModals()
    await loadData()
  } catch (err) {
    withdrawError.value = err.response?.data?.message || 'Failed to withdraw application.'
  } finally {
    submitting.value = false
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  loadData()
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

/* Stack card metadata to 1 column on very small phones (320px) */
@media (max-width: 349px) {
  .meta-grid {
    grid-template-columns: minmax(0, 1fr);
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

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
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

.animate-fade-in {
  animation: fadeIn 0.4s ease-out forwards;
}

.animate-fade-in-backdrop {
  animation: fadeInBackdrop 0.2s ease-out forwards;
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in,
  .animate-fade-in-backdrop {
    animation: none;
  }
}

.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>