<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Header Section -->
    <header class="flex flex-col lg:flex-row justify-between lg:items-end gap-4 min-w-0">
      <div class="min-w-0">
        <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
          {{ greeting }}, {{ dashboard.worker?.name || '...' }}
        </h1>
        <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
          Here's your work schedule and assigned tasks for today.
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-2.5 shrink-0 max-w-full">
        <div
          v-if="dashboard.worker?.department"
          class="bg-white px-3.5 py-2 rounded-xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-2.5 min-w-0 max-w-full"
        >
          <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <MapPin class="w-3.5 h-3.5" />
          </span>
          <span class="text-xs sm:text-sm font-semibold text-slate-700 truncate">{{ dashboard.worker.department }}</span>
        </div>

        <div class="bg-white px-3.5 py-2 rounded-xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-2.5 min-w-0 max-w-full">
          <span class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
            <Calendar class="w-3.5 h-3.5" />
          </span>
          <span class="text-xs sm:text-sm font-semibold text-slate-700 tabular-nums break-words">{{ currentDate }}</span>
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
      <p class="text-sm font-medium text-slate-500">Loading dashboard…</p>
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
        @click="loadDashboard"
        class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <template v-else>
      <!-- Top KPI Summary Cards -->
      <section aria-label="Dashboard Summary" class="grid grid-cols-2 md:grid-cols-5 gap-3 sm:gap-3.5 xl:gap-4">
        <article
          v-for="(kpi, idx) in kpiCards"
          :key="kpi.title"
          class="group relative bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 overflow-hidden min-w-0 flex"
          :class="idx === 0
            ? 'col-span-2 md:col-span-1 flex-row md:flex-col items-center md:items-start justify-between gap-3 md:gap-0'
            : 'flex-col justify-between'"
        >
          <div
            class="absolute top-0 inset-x-0 h-[2px] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
            :class="kpi.accent"
            aria-hidden="true"
          ></div>

          <div
            class="w-9 h-9 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200"
            :class="[kpi.bg, kpi.color, idx === 0 ? 'mb-0 md:mb-3' : 'mb-3']"
            aria-hidden="true"
          >
            <component :is="kpi.icon" class="w-4 h-4" />
          </div>

          <div class="min-w-0" :class="idx === 0 ? 'flex-1 md:flex-none text-right md:text-left' : ''">
            <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
              {{ kpi.value }}
            </p>
            <p class="text-[11px] sm:text-xs font-medium text-slate-500 mt-1.5 leading-tight truncate">
              {{ kpi.title }}
            </p>
          </div>
        </article>
      </section>

      <!-- Primary Workspace Grid -->
      <div class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

        <!-- Left Main Column (8 cols) -->
        <div class="xl:col-span-8 flex flex-col gap-5 sm:gap-6 min-w-0">

          <!-- Current Active Task Highlight -->
          <section
            v-if="dashboard.current_task"
            aria-label="Current Active Task"
            class="bg-gradient-to-br from-[#1E3A8A] via-[#1E40AF] to-[#2563EB] rounded-2xl shadow-[0_14px_34px_-12px_rgba(30,64,175,0.45)] ring-1 ring-inset ring-white/15 overflow-hidden relative text-white"
          >
            <div class="absolute -top-16 -right-12 w-64 h-64 bg-white opacity-10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
            <div class="absolute -bottom-20 -left-12 w-56 h-56 bg-blue-300 opacity-15 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>

            <div class="p-5 sm:p-6 relative z-10 min-w-0">
              <div class="flex flex-wrap items-center gap-1.5 sm:gap-2 mb-3">
                <span class="inline-flex items-center px-2 py-0.5 rounded-md text-[10px] font-bold uppercase tracking-wider bg-white/15 backdrop-blur-sm ring-1 ring-inset ring-white/25 font-mono tabular-nums">
                  {{ dashboard.current_task.id }}
                </span>
                <span class="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider bg-amber-400/20 text-amber-200 ring-1 ring-inset ring-amber-300/35">
                  {{ dashboard.current_task.status }}
                </span>
                <span class="inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider bg-red-500/25 text-red-100 ring-1 ring-inset ring-red-300/40">
                  {{ dashboard.current_task.priority }}
                </span>
              </div>

              <h2 class="text-xl sm:text-2xl font-extrabold tracking-[-0.02em] leading-snug mb-2 break-words">
                {{ dashboard.current_task.title }}
              </h2>

              <div class="flex flex-wrap items-center gap-x-4 gap-y-1.5 text-xs sm:text-sm text-blue-100 font-medium mb-5">
                <span class="flex items-center gap-1.5 min-w-0">
                  <MapPin class="w-4 h-4 text-blue-200 shrink-0" aria-hidden="true" />
                  <span class="break-words">{{ dashboard.current_task.area }}</span>
                </span>
                <span v-if="dashboard.current_task.officer" class="flex items-center gap-1.5 min-w-0">
                  <User class="w-4 h-4 text-blue-200 shrink-0" aria-hidden="true" />
                  <span class="break-words">Officer: {{ dashboard.current_task.officer }}</span>
                </span>
              </div>

              <div class="flex flex-col min-[380px]:flex-row flex-wrap gap-2.5 sm:gap-3">
                <router-link
                  :to="`/worker/task/${dashboard.current_task.raw_id}`"
                  class="min-h-[42px] px-5 py-2.5 bg-white/10 hover:bg-white/20 ring-1 ring-inset ring-white/25 text-white text-sm font-bold rounded-xl transition-all backdrop-blur-sm inline-flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/70"
                >
                  <FileText class="w-4 h-4 shrink-0" aria-hidden="true" />
                  <span>View Details</span>
                </router-link>
                <router-link
                  :to="`/worker/update/${dashboard.current_task.raw_id}`"
                  class="min-h-[42px] px-5 py-2.5 bg-white text-[#1E40AF] hover:bg-blue-50 active:scale-[0.98] text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/80"
                >
                  <PlayCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
                  <span>Update Complaint</span>
                </router-link>
              </div>
            </div>
          </section>

          <div
            v-else
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-6 sm:p-8 text-center text-sm text-slate-500"
          >
            No active task right now. Check your <router-link to="/worker/tasks" class="text-[#2563EB] font-bold hover:text-[#1E40AF] hover:underline rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40">assigned tasks</router-link>.
          </div>

          <!-- Emergency Assignments -->
          <section
            v-if="dashboard.emergencies?.length > 0"
            aria-label="Emergency Assignments"
            class="bg-white rounded-2xl border border-red-200/90 shadow-[0_2px_10px_-4px_rgba(220,38,38,0.12)] overflow-hidden"
          >
            <div class="bg-red-50/90 px-4 sm:px-5 py-3.5 border-b border-red-100 flex items-center justify-between gap-2">
              <h3 class="font-extrabold text-sm sm:text-base text-red-700 flex items-center gap-2.5 tracking-tight">
                <span class="relative flex h-3 w-3 shrink-0" aria-hidden="true">
                  <span class="animate-ping motion-reduce:animate-none absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                  <span class="relative inline-flex rounded-full h-3 w-3 bg-red-500"></span>
                </span>
                <span>Emergency Assignments</span>
              </h3>
            </div>

            <div class="divide-y divide-slate-100">
              <article
                v-for="em in dashboard.emergencies"
                :key="em.id"
                class="p-4 sm:p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3.5 sm:gap-4 hover:bg-red-50/30 transition-colors min-w-0"
              >
                <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
                  <div
                    class="w-10 h-10 rounded-xl bg-red-50 text-red-600 ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0"
                    aria-hidden="true"
                  >
                    <AlertTriangle class="w-5 h-5" />
                  </div>
                  <div class="min-w-0">
                    <div class="flex flex-wrap items-center gap-2 mb-1">
                      <p class="font-bold text-sm sm:text-[15px] text-slate-900 leading-snug break-words">{{ em.title }}</p>
                      <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 text-[10px] font-bold text-slate-700 uppercase tracking-wider font-mono shrink-0">
                        {{ em.id }}
                      </span>
                    </div>
                    <p class="text-xs text-slate-600 flex items-center gap-1.5 min-w-0">
                      <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="break-words">{{ em.area }}</span>
                    </p>
                  </div>
                </div>

                <router-link
                  :to="`/worker/update/${em.raw_id}`"
                  class="w-full sm:w-auto min-h-[40px] px-4 py-2 bg-red-600 hover:bg-red-700 active:scale-[0.98] text-white text-xs sm:text-sm font-bold rounded-xl shadow-sm transition-all inline-flex items-center justify-center whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/50"
                >
                  Start Immediately
                </router-link>
              </article>
            </div>
          </section>

          <!-- Quick Actions -->
          <nav aria-label="Quick Actions" class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
            <router-link
              v-for="action in quickActions"
              :key="action.title"
              :to="action.link"
              class="group relative bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 text-left flex flex-col items-start overflow-hidden min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <div
                class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
                aria-hidden="true"
              ></div>
              <div
                class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 text-slate-500 group-hover:text-[#2563EB] flex items-center justify-center mb-3 transition-colors shrink-0"
                aria-hidden="true"
              >
                <component :is="action.icon" class="w-5 h-5" />
              </div>
              <h3 class="font-bold text-slate-900 group-hover:text-[#1E40AF] text-sm leading-tight mb-1 transition-colors">
                {{ action.title }}
              </h3>
              <p class="text-xs text-slate-500 leading-snug break-words">{{ action.desc }}</p>
            </router-link>
          </nav>

          <!-- Assigned Tasks Preview (Table) -->
          <section
            aria-label="Assigned Tasks Preview"
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0"
          >
            <div class="px-4 sm:px-5 py-4 border-b border-slate-100 bg-slate-50/60 flex flex-wrap items-center justify-between gap-2">
              <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight">
                <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                  <ClipboardList class="w-4 h-4" />
                </span>
                <span>Assigned Tasks</span>
              </h3>
              <router-link
                to="/worker/tasks"
                class="inline-flex items-center gap-1 text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span>View All Tasks</span>
                <ChevronRight class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
              </router-link>
            </div>

            <div
              v-if="!dashboard.assigned_tasks?.length"
              class="px-6 py-12 text-center text-sm font-medium text-slate-500"
            >
              No active tasks assigned right now.
            </div>

            <template v-else>
              <!-- Desktop & Tablet Table -->
              <div class="hidden md:block table-scroll overflow-x-auto">
                <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
                  <thead class="bg-slate-50/90 text-slate-500 font-semibold text-[11px] uppercase tracking-[0.06em] border-b border-slate-200/80">
                    <tr>
                      <th scope="col" class="px-5 py-3">Task ID &amp; Title</th>
                      <th scope="col" class="px-5 py-3">Category</th>
                      <th scope="col" class="px-5 py-3">Status</th>
                      <th scope="col" class="px-5 py-3 text-right">Action</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 bg-white">
                    <tr
                      v-for="task in dashboard.assigned_tasks"
                      :key="task.id"
                      class="hover:bg-slate-50/80 transition-colors"
                    >
                      <td class="px-5 py-3.5 align-middle">
                        <p class="font-bold text-slate-900 leading-snug max-w-[260px] truncate">{{ task.title }}</p>
                        <p class="text-[11px] text-slate-500 font-mono mt-0.5 truncate max-w-[260px]">{{ task.id }} • {{ task.area }}</p>
                      </td>
                      <td class="px-5 py-3.5 align-middle text-slate-600 text-xs font-medium">{{ task.category }}</td>
                      <td class="px-5 py-3.5 align-middle">
                        <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${statusBadge(task.status)}`">
                          {{ task.status }}
                        </span>
                      </td>
                      <td class="px-5 py-3.5 align-middle text-right">
                        <div class="flex items-center justify-end gap-2">
                          <router-link
                            :to="`/worker/task/${task.raw_id}`"
                            class="min-h-[34px] inline-flex items-center px-3 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                          >
                            Details
                          </router-link>
                          <router-link
                            :to="`/worker/update/${task.raw_id}`"
                            class="min-h-[34px] inline-flex items-center px-3 py-1.5 bg-[#2563EB] hover:bg-[#1E40AF] text-white text-xs font-bold rounded-lg transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
                          >
                            Update
                          </router-link>
                        </div>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>

              <!-- Mobile Card View -->
              <div class="md:hidden divide-y divide-slate-100">
                <article
                  v-for="task in dashboard.assigned_tasks"
                  :key="task.id"
                  class="p-4 space-y-2.5 min-w-0"
                >
                  <div class="flex items-start justify-between gap-2 min-w-0">
                    <p class="font-bold text-sm text-slate-900 leading-snug break-words min-w-0">{{ task.title }}</p>
                    <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset shrink-0 ${statusBadge(task.status)}`">
                      {{ task.status }}
                    </span>
                  </div>
                  <p class="text-[11px] text-slate-500 font-mono break-words">{{ task.id }} • {{ task.area }}</p>
                  <p class="text-xs text-slate-600 font-medium">{{ task.category }}</p>
                  <div class="flex items-center gap-2 pt-2 border-t border-slate-100">
                    <router-link
                      :to="`/worker/task/${task.raw_id}`"
                      class="flex-1 min-h-[38px] inline-flex items-center justify-center px-3 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl hover:bg-slate-50 transition-colors shadow-sm"
                    >
                      Details
                    </router-link>
                    <router-link
                      :to="`/worker/update/${task.raw_id}`"
                      class="flex-1 min-h-[38px] inline-flex items-center justify-center px-3 py-1.5 bg-[#2563EB] hover:bg-[#1E40AF] text-white text-xs font-bold rounded-xl transition-colors shadow-sm"
                    >
                      Update
                    </router-link>
                  </div>
                </article>
              </div>
            </template>
          </section>

        </div>

        <!-- Right Context Column (4 cols) -->
        <aside class="xl:col-span-4 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-4 sm:gap-5 xl:sticky xl:top-6 min-w-0">

          <!-- Safety Reminder -->
          <section class="md:order-1 bg-amber-50/80 rounded-2xl border border-amber-200/90 shadow-[0_1px_3px_rgba(217,119,6,0.06)] p-5 min-w-0">
            <div class="flex items-center gap-2.5 mb-3.5">
              <span class="w-8 h-8 rounded-lg bg-amber-100 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <AlertTriangle class="w-4 h-4" />
              </span>
              <h3 class="font-extrabold text-sm sm:text-base text-amber-900 tracking-tight">Safety First</h3>
            </div>
            <ul class="text-sm text-amber-800 space-y-2.5 leading-snug">
              <li class="flex items-start gap-2.5">
                <span class="w-1.5 h-1.5 rounded-full bg-amber-500 mt-1.5 shrink-0" aria-hidden="true"></span>
                <span>Always wear standard safety equipment.</span>
              </li>
              <li class="flex items-start gap-2.5">
                <span class="w-1.5 h-1.5 rounded-full bg-amber-500 mt-1.5 shrink-0" aria-hidden="true"></span>
                <span>Use warning cones before beginning road work.</span>
              </li>
              <li class="flex items-start gap-2.5">
                <span class="w-1.5 h-1.5 rounded-full bg-amber-500 mt-1.5 shrink-0" aria-hidden="true"></span>
                <span>Report hazardous situations immediately.</span>
              </li>
            </ul>
          </section>

          <!-- Recent Notifications -->
          <section class="md:order-3 md:col-span-2 xl:order-2 xl:col-span-1 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden flex flex-col max-h-[400px] min-w-0">
            <div class="px-4 sm:px-5 py-3.5 border-b border-slate-100 bg-slate-50/70 flex justify-between items-center gap-2 shrink-0">
              <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight min-w-0">
                <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                  <Bell class="w-4 h-4" />
                </span>
                <span class="truncate">Recent Notifications</span>
              </h3>
              <router-link
                to="/worker/notifications"
                class="inline-flex items-center gap-0.5 text-xs font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline shrink-0 rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span>View All</span>
                <ChevronRight class="w-3 h-3 shrink-0" aria-hidden="true" />
              </router-link>
            </div>

            <div
              v-if="!recentNotifications.length"
              class="flex-1 flex flex-col items-center justify-center p-8 text-center text-sm font-medium text-slate-400"
            >
              <Bell class="w-6 h-6 text-slate-300 mb-2" aria-hidden="true" />
              <span>No notifications yet.</span>
            </div>

            <div v-else class="flex-1 overflow-y-auto custom-scrollbar p-4 space-y-2.5">
              <article
                v-for="note in recentNotifications"
                :key="note.id"
                class="bg-blue-50/60 hover:bg-blue-50 border border-blue-100/90 border-l-[3px] border-l-[#2563EB] rounded-xl p-3.5 transition-colors min-w-0"
              >
                <p class="text-sm font-bold text-[#1E3A8A] leading-snug mb-1 break-words">{{ note.title }}</p>
                <p class="text-xs text-blue-800/85 leading-relaxed mb-2 break-words">{{ note.message }}</p>
                <p class="text-[11px] text-blue-600/80 font-semibold tabular-nums">{{ formatRelative(note.created_at) }}</p>
              </article>
            </div>
          </section>

          <!-- Performance Summary -->
          <section class="md:order-2 xl:order-3 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 min-w-0 flex flex-col justify-between">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
              <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <Award class="w-4 h-4" />
              </span>
              <span>Performance Summary</span>
            </h3>
            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 sm:p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 text-center min-w-0">
                <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5 leading-tight">Completed Tasks</p>
                <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tabular-nums leading-none truncate">
                  {{ profile.completedCount ?? '—' }}
                </p>
              </div>
              <div class="p-3 sm:p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 text-center min-w-0">
                <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5 leading-tight">Citizen Rating</p>
                <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tabular-nums leading-none flex items-center justify-center gap-1 truncate">
                  <span>{{ profile.avgRating ?? '—' }}</span>
                  <Star class="w-4 h-4 text-amber-400 fill-amber-400 shrink-0" aria-hidden="true" />
                </p>
              </div>
            </div>
          </section>

        </aside>
      </div>
    </template>

  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import axios from 'axios'
import {
  MapPin, Calendar, ClipboardList, CheckCircle,
  Clock, AlertTriangle, FileText, PlayCircle, User,
  Award, Star, Bell, ChevronRight, Loader2,
  AlertCircle, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const loading = ref(true)
const loadError = ref('')
const dashboard = reactive({})
const profile = reactive({})
const recentNotifications = ref([])

const currentDate = new Date().toLocaleDateString('en-IN', { weekday: 'long', year: 'numeric', month: 'long', day: '2-digit' })
const greeting = (() => {
  const h = new Date().getHours()
  if (h < 12) return 'Good Morning'
  if (h < 17) return 'Good Afternoon'
  return 'Good Evening'
})()

const kpiCards = ref([])

const quickActions = [
  { title: 'My Tasks', desc: 'View assigned list', icon: ClipboardList, link: '/worker/tasks' },
  { title: 'Completed', desc: 'Work history', icon: CheckCircle, link: '/worker/completed' },
  { title: 'Alerts', desc: 'Recent updates', icon: Bell, link: '/worker/notifications' },
  { title: 'Profile', desc: 'Manage account', icon: User, link: '/worker/profile' }
]

const statusBadge = (status) => {
  const map = {
    'Assigned': 'bg-slate-100 text-slate-700 ring-slate-500/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20',
    'Resolved': 'bg-emerald-50 text-emerald-700 ring-emerald-600/20',
    'Closed': 'bg-slate-200/80 text-slate-700 ring-slate-500/25'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

function formatRelative(iso) {
  if (!iso) return ''
  const diffMs = Date.now() - new Date(iso).getTime()
  const mins = Math.floor(diffMs / 60000)
  if (mins < 1) return 'just now'
  if (mins < 60) return `${mins} min${mins > 1 ? 's' : ''} ago`
  const hrs = Math.floor(mins / 60)
  if (hrs < 24) return `${hrs} hour${hrs > 1 ? 's' : ''} ago`
  const days = Math.floor(hrs / 24)
  return `${days} day${days > 1 ? 's' : ''} ago`
}

async function loadDashboard() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/dashboard`, { headers: authHeaders() })
    Object.assign(dashboard, data.dashboard)
    const c = data.dashboard.counts || {}
    kpiCards.value = [
      { title: 'Total Tasks', value: c.total ?? 0, icon: ClipboardList, bg: 'bg-blue-50', color: 'text-[#2563EB]', accent: 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]' },
      { title: 'Active', value: c.active ?? 0, icon: Clock, bg: 'bg-amber-50', color: 'text-amber-600', accent: 'bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500' },
      { title: 'In Progress', value: c.in_progress ?? 0, icon: PlayCircle, bg: 'bg-purple-50', color: 'text-purple-600', accent: 'bg-gradient-to-r from-purple-500 via-purple-600 to-indigo-500' },
      { title: 'Completed', value: c.completed ?? 0, icon: CheckCircle, bg: 'bg-emerald-50', color: 'text-emerald-600', accent: 'bg-gradient-to-r from-emerald-400 via-emerald-500 to-teal-500' },
      { title: 'Emergency', value: c.emergency ?? 0, icon: AlertTriangle, bg: 'bg-red-50', color: 'text-red-600', accent: 'bg-gradient-to-r from-red-500 via-red-600 to-rose-500' },
    ]
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load dashboard.'
  } finally {
    loading.value = false
  }
}

async function loadProfileSummary() {
  try {
    const { data } = await axios.get(`${API_BASE}/worker/profile`, { headers: authHeaders() })
    Object.assign(profile, data.profile)
  } catch (err) {
    // Non-fatal — performance card just stays blank.
  }
}

async function loadNotifications() {
  try {
    const { data } = await axios.get(`${API_BASE}/worker/notifications`, { headers: authHeaders() })
    recentNotifications.value = (data.notifications || []).slice(0, 4)
  } catch (err) {
    // Non-fatal.
  }
}

onMounted(() => {
  loadDashboard()
  loadProfileSummary()
  loadNotifications()
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.animate-fade-in {
  animation: fadeIn 0.4s ease-out forwards;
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

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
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