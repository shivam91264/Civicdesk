<template>
  <div class="w-full max-w-[1600px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800 animate-fade-in">

    <!-- Header & Breadcrumbs -->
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
          <span class="text-slate-900 font-semibold" aria-current="page">Assigned Tasks</span>
        </nav>

        <div class="flex items-start gap-3 sm:gap-3.5 min-w-0">
          <div
            class="hidden sm:flex w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 items-center justify-center shrink-0 mt-0.5 shadow-sm"
            aria-hidden="true"
          >
            <ClipboardList class="w-5 h-5" />
          </div>
          <div class="min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              Assigned Tasks
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              View, organize, and manage all complaints assigned to you.
            </p>
          </div>
        </div>
      </div>
    </header>

    <!-- Summary Statistics Cards -->
    <section aria-label="Task Summary" class="grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-4">
      <article
        v-for="stat in summaryStats"
        :key="stat.title"
        class="group relative flex flex-col min-w-0 overflow-hidden bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200"
      >
        <div
          class="absolute top-0 inset-x-0 h-[2px] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          :class="stat.accent"
          aria-hidden="true"
        ></div>

        <div class="flex justify-between items-start mb-3">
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
        </div>
        <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
          {{ stat.value }}
        </p>
        <p class="text-[11px] sm:text-xs font-medium text-slate-500 mt-1.5 leading-tight truncate">
          {{ stat.title }}
        </p>
      </article>
    </section>

    <!-- Main Workspace Layout -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Task Management (8 cols) -->
      <div class="xl:col-span-8 flex flex-col gap-5 sm:gap-6 min-w-0">

        <!-- Toolbar: Search, Filters, View Toggle -->
        <section
          aria-label="Search and Filters"
          class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] space-y-3"
        >
          <!-- Row 1: Search & View Toggle -->
          <div class="flex flex-col min-[420px]:flex-row items-stretch min-[420px]:items-center gap-2.5">
            <div class="relative flex-1 min-w-0">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="filters.search"
                type="text"
                placeholder="Search by ID, title, or area..."
                aria-label="Search tasks"
                class="w-full h-10 pl-10 pr-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>

            <div
              role="group"
              aria-label="View mode"
              class="inline-flex items-center self-end min-[420px]:self-auto bg-slate-100/90 p-1 rounded-xl border border-slate-200/80 shrink-0"
            >
              <button
                type="button"
                @click="viewMode = 'grid'"
                :aria-pressed="viewMode === 'grid'"
                aria-label="Grid view"
                title="Grid view"
                class="w-8 h-8 inline-flex items-center justify-center rounded-lg transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                :class="viewMode === 'grid'
                  ? 'bg-white shadow-sm text-[#2563EB] ring-1 ring-slate-200/60'
                  : 'text-slate-500 hover:text-slate-800'"
              >
                <LayoutGrid class="w-4 h-4" aria-hidden="true" />
              </button>
              <button
                type="button"
                @click="viewMode = 'list'"
                :aria-pressed="viewMode === 'list'"
                aria-label="List view"
                title="List view"
                class="w-8 h-8 inline-flex items-center justify-center rounded-lg transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                :class="viewMode === 'list'
                  ? 'bg-white shadow-sm text-[#2563EB] ring-1 ring-slate-200/60'
                  : 'text-slate-500 hover:text-slate-800'"
              >
                <List class="w-4 h-4" aria-hidden="true" />
              </button>
            </div>
          </div>

          <!-- Row 2: Filters & Sort -->
          <div class="grid grid-cols-1 min-[420px]:grid-cols-2 sm:grid-cols-3 gap-2.5">
            <div class="relative min-w-0">
              <select
                v-model="filters.status"
                aria-label="Filter by status"
                class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              >
                <option value="All">All Statuses</option>
                <option value="Assigned">Assigned</option>
                <option value="In Progress">In Progress</option>
              </select>
              <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            </div>

            <div class="relative min-w-0">
              <select
                v-model="filters.priority"
                aria-label="Filter by priority"
                class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              >
                <option value="All">All Priorities</option>
                <option value="Emergency">Emergency</option>
                <option value="High">High</option>
                <option value="Medium">Medium</option>
                <option value="Low">Low</option>
              </select>
              <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            </div>

            <div class="relative min-w-0 min-[420px]:col-span-2 sm:col-span-1">
              <select
                v-model="filters.sort"
                aria-label="Sort tasks"
                class="w-full h-10 pl-3.5 pr-9 bg-white hover:bg-slate-50 border border-slate-300/90 focus:border-[#2563EB] text-slate-900 font-semibold text-sm rounded-xl appearance-none cursor-pointer shadow-sm focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              >
                <option value="Priority">Sort by: Priority</option>
                <option value="Newest">Sort by: Newest</option>
              </select>
              <ChevronDown class="w-4 h-4 text-slate-500 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            </div>
          </div>
        </section>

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
          <p class="text-sm font-medium text-slate-500">Loading tasks…</p>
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
            @click="loadTasks"
            class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
          >
            <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Retry</span>
          </button>
        </div>

        <!-- Task List/Grid -->
        <template v-else>
          <div v-if="filteredTasks.length > 0">

            <!-- GRID VIEW -->
            <div v-if="viewMode === 'grid'" class="grid grid-cols-1 md:grid-cols-2 gap-4 sm:gap-5">
              <article
                v-for="task in filteredTasks"
                :key="task.id"
                class="bg-white rounded-2xl border flex flex-col overflow-hidden transition-all duration-200 group min-w-0 hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0"
                :class="task.priority === 'Emergency'
                  ? 'border-red-300/90 ring-1 ring-red-100 shadow-[0_2px_10px_-4px_rgba(220,38,38,0.18)] hover:shadow-[0_12px_24px_-12px_rgba(220,38,38,0.22)]'
                  : 'border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/70 hover:shadow-[0_12px_28px_-14px_rgba(15,23,42,0.16)]'"
              >
                <!-- Emergency Banner -->
                <div
                  v-if="task.priority === 'Emergency'"
                  class="bg-gradient-to-r from-red-600 to-red-500 text-white text-[10px] font-bold uppercase tracking-[0.06em] px-3.5 py-2 text-center flex items-center justify-center gap-1.5 shrink-0"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                  <span class="leading-tight">Emergency Task - Immediate Action Required</span>
                </div>

                <div class="p-4 sm:p-5 flex-1 flex flex-col min-w-0">
                  <!-- Badges -->
                  <div class="flex flex-wrap items-center gap-1.5 mb-2.5">
                    <span class="inline-flex items-center px-2 py-0.5 rounded-md text-[10px] font-bold uppercase tracking-wider bg-slate-100/90 text-slate-700 ring-1 ring-inset ring-slate-200/80 font-mono tabular-nums">
                      {{ task.id }}
                    </span>
                    <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${priorityBadge(task.priority)}`">
                      {{ task.priority }}
                    </span>
                    <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${statusBadge(task.status)}`">
                      {{ task.status }}
                    </span>
                  </div>

                  <!-- Title -->
                  <h3 class="font-extrabold text-[15px] sm:text-base text-slate-900 leading-snug group-hover:text-[#2563EB] transition-colors break-words mb-3.5">
                    {{ task.title }}
                  </h3>

                  <!-- Metadata Grid -->
                  <div class="meta-grid grid grid-cols-2 gap-x-3 gap-y-2.5 text-xs text-slate-600 p-3 rounded-xl bg-slate-50/75 border border-slate-100 mb-4 mt-auto">
                    <span class="flex items-center gap-1.5 min-w-0">
                      <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ task.area }}</span>
                    </span>
                    <span class="flex items-center gap-1.5 min-w-0">
                      <Building class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ task.category }}</span>
                    </span>
                    <span class="flex items-center gap-1.5 min-w-0">
                      <UserCheck class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ task.officer || 'Unassigned' }}</span>
                    </span>
                    <span class="flex items-center gap-1.5 min-w-0 tabular-nums">
                      <Clock class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ formatDate(task.assigned_at) }}</span>
                    </span>
                  </div>

                  <!-- Progress Bar -->
                  <div>
                    <div class="flex justify-between items-center text-[11px] font-bold text-slate-500 mb-1.5">
                      <span>Task Progress</span>
                      <span class="text-slate-800 tabular-nums">{{ getProgress(task.status) }}%</span>
                    </div>
                    <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
                      <div
                        class="h-full rounded-full transition-all duration-700 bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]"
                        :style="`width: ${getProgress(task.status)}%`"
                      ></div>
                    </div>
                  </div>
                </div>

                <!-- Card Actions -->
                <div class="bg-slate-50/80 border-t border-slate-100 p-3 flex flex-col min-[360px]:flex-row gap-2">
                  <router-link
                    :to="`/worker/task/${task.raw_id}`"
                    class="min-h-[38px] px-3 py-2 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl hover:bg-slate-100 hover:border-slate-300 transition-colors flex-1 inline-flex justify-center items-center text-center shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    View Details
                  </router-link>
                  <router-link
                    :to="`/worker/update/${task.raw_id}`"
                    class="min-h-[38px] px-3 py-2 text-white text-xs font-bold rounded-xl active:scale-[0.98] transition-all flex-1 shadow-sm inline-flex items-center justify-center gap-1.5 text-center focus-visible:outline-none focus-visible:ring-2"
                    :class="actionButtonTheme(task.status)"
                  >
                    <component :is="actionButtonIcon(task.status)" class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                    <span>{{ actionButtonText(task.status) }}</span>
                  </router-link>
                </div>
              </article>
            </div>

            <!-- LIST / TABLE VIEW -->
            <section
              v-else
              class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden"
            >
              <!-- Desktop & Tablet Table -->
              <div class="hidden md:block table-scroll overflow-x-auto">
                <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
                  <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold text-[11px] uppercase tracking-[0.06em]">
                    <tr>
                      <th scope="col" class="px-5 py-3.5">Task Info</th>
                      <th scope="col" class="px-5 py-3.5">Status &amp; Priority</th>
                      <th scope="col" class="px-5 py-3.5">Assigned</th>
                      <th scope="col" class="px-5 py-3.5">Progress</th>
                      <th scope="col" class="px-5 py-3.5 text-right">Actions</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 bg-white">
                    <tr
                      v-for="task in filteredTasks"
                      :key="task.id"
                      class="transition-colors duration-150 group"
                      :class="task.priority === 'Emergency'
                        ? 'bg-red-50/40 hover:bg-red-50/70'
                        : 'hover:bg-slate-50/80'"
                    >
                      <td class="px-5 py-4 align-middle">
                        <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-bold text-slate-800 tabular-nums mb-1">
                          {{ task.id }}
                        </span>
                        <p class="text-xs text-slate-500 flex items-center gap-1 max-w-[200px]">
                          <MapPin class="w-3 h-3 text-slate-400 shrink-0" aria-hidden="true" />
                          <span class="truncate">{{ task.area }}</span>
                        </p>
                      </td>
                      <td class="px-5 py-4 align-middle space-y-1.5">
                        <div>
                          <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${priorityBadge(task.priority)}`">
                            {{ task.priority }}
                          </span>
                        </div>
                        <div>
                          <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${statusBadge(task.status)}`">
                            {{ task.status }}
                          </span>
                        </div>
                      </td>
                      <td class="px-5 py-4 align-middle">
                        <span class="text-slate-600 font-medium text-xs tabular-nums">{{ formatDate(task.assigned_at) }}</span>
                      </td>
                      <td class="px-5 py-4 align-middle min-w-[130px]">
                        <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden">
                          <div
                            class="h-full rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]"
                            :style="`width: ${getProgress(task.status)}%`"
                          ></div>
                        </div>
                        <p class="text-[11px] text-slate-500 mt-1.5 font-bold tabular-nums">{{ getProgress(task.status) }}%</p>
                      </td>
                      <td class="px-5 py-4 align-middle text-right">
                        <div class="flex items-center justify-end gap-2">
                          <router-link
                            :to="`/worker/task/${task.raw_id}`"
                            class="min-h-[34px] inline-flex items-center px-3 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-lg hover:bg-slate-50 hover:border-slate-300 transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                          >
                            Details
                          </router-link>
                          <router-link
                            :to="`/worker/update/${task.raw_id}`"
                            class="min-h-[34px] inline-flex items-center px-3 py-1.5 text-white text-xs font-bold rounded-lg transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2"
                            :class="actionButtonTheme(task.status)"
                          >
                            Update
                          </router-link>
                        </div>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>

              <!-- Mobile List Cards -->
              <div class="md:hidden divide-y divide-slate-100">
                <article
                  v-for="task in filteredTasks"
                  :key="task.id"
                  class="p-4 space-y-3 min-w-0"
                  :class="task.priority === 'Emergency' ? 'bg-red-50/40' : 'bg-white'"
                >
                  <div class="flex items-start justify-between gap-2 min-w-0">
                    <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-bold text-slate-800 tabular-nums shrink-0">
                      {{ task.id }}
                    </span>
                    <span class="text-[11px] font-medium text-slate-500 tabular-nums shrink-0">
                      {{ formatDate(task.assigned_at) }}
                    </span>
                  </div>

                  <p class="text-xs text-slate-600 flex items-center gap-1.5 break-words">
                    <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>{{ task.area }}</span>
                  </p>

                  <div class="flex flex-wrap items-center gap-1.5">
                    <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${priorityBadge(task.priority)}`">
                      {{ task.priority }}
                    </span>
                    <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ring-1 ring-inset ${statusBadge(task.status)}`">
                      {{ task.status }}
                    </span>
                  </div>

                  <div class="flex items-center gap-2.5">
                    <div class="flex-1 h-2 bg-slate-100 rounded-full overflow-hidden">
                      <div
                        class="h-full rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]"
                        :style="`width: ${getProgress(task.status)}%`"
                      ></div>
                    </div>
                    <span class="text-[11px] font-bold text-slate-600 tabular-nums shrink-0">{{ getProgress(task.status) }}%</span>
                  </div>

                  <div class="flex items-center gap-2 pt-2 border-t border-slate-100">
                    <router-link
                      :to="`/worker/task/${task.raw_id}`"
                      class="flex-1 min-h-[38px] inline-flex items-center justify-center px-3 py-1.5 bg-white border border-slate-200/90 text-slate-700 text-xs font-bold rounded-xl hover:bg-slate-50 transition-colors shadow-sm"
                    >
                      Details
                    </router-link>
                    <router-link
                      :to="`/worker/update/${task.raw_id}`"
                      class="flex-1 min-h-[38px] inline-flex items-center justify-center px-3 py-1.5 text-white text-xs font-bold rounded-xl transition-colors shadow-sm"
                      :class="actionButtonTheme(task.status)"
                    >
                      Update
                    </router-link>
                  </div>
                </article>
              </div>
            </section>

          </div>

          <!-- Empty State -->
          <div
            v-else
            class="bg-white px-6 py-14 rounded-2xl border border-slate-200/80 text-center shadow-sm"
          >
            <div class="w-14 h-14 rounded-2xl bg-emerald-50 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center mx-auto mb-4">
              <CheckCircle class="w-7 h-7 text-emerald-500" aria-hidden="true" />
            </div>
            <h3 class="text-base sm:text-lg font-extrabold text-slate-900 mb-1">You're all caught up!</h3>
            <p class="text-slate-500 text-sm">No assigned tasks match your current filters.</p>
          </div>
        </template>
      </div>

      <!-- Right Column: Context (4 cols) -->
      <aside class="xl:col-span-4 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-4 sm:gap-5 xl:sticky xl:top-6 min-w-0">

        <!-- Safety Reminder -->
        <section class="bg-amber-50/80 rounded-2xl border border-amber-200/90 shadow-[0_1px_3px_rgba(217,119,6,0.06)] p-5 min-w-0">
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
              <span>Report hazardous situations immediately.</span>
            </li>
          </ul>
        </section>

        <!-- Performance Summary -->
        <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-5 min-w-0">
          <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
            <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
              <Activity class="w-4 h-4" />
            </span>
            <span>Performance Summary</span>
          </h3>
          <div class="grid grid-cols-2 gap-3">
            <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 min-w-0">
              <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5 leading-tight">Completed Tasks</p>
              <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tabular-nums leading-none truncate">
                {{ profile.completedCount ?? '—' }}
              </p>
            </div>
            <div class="p-3.5 bg-slate-50/90 rounded-xl border border-slate-200/70 min-w-0">
              <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-1.5 leading-tight">Citizen Rating</p>
              <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tabular-nums leading-none truncate">
                {{ profile.avgRating ?? '—' }}
              </p>
            </div>
          </div>
        </section>

        <!-- Quick Navigation -->
        <nav aria-label="Quick Navigation" class="md:col-span-2 xl:col-span-1 grid grid-cols-2 gap-3">
          <router-link
            to="/worker/completed"
            class="group p-4 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:bg-blue-50/40 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
              <CheckCircle class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
            </span>
            <span class="text-xs font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">
              Completed Tasks
            </span>
          </router-link>

          <router-link
            to="/worker/notifications"
            class="group p-4 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:bg-blue-50/40 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
              <Bell class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
            </span>
            <span class="text-xs font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">
              Notifications
            </span>
          </router-link>
        </nav>

      </aside>
    </div>

  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import axios from 'axios'
import {
  ClipboardList, CheckCircle, Clock, MapPin, AlertTriangle,
  UserCheck, Building, Activity, PlayCircle, Search,
  LayoutGrid, List, Bell, ChevronRight, ChevronDown,
  AlertCircle, Loader2, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

// --- State ---
const viewMode = ref('grid')
const loading = ref(true)
const loadError = ref('')
const tasks = ref([])
const profile = reactive({})

const filters = reactive({
  search: '',
  status: 'All',
  priority: 'All',
  sort: 'Priority'
})

const summaryStats = computed(() => {
  const assigned = tasks.value.filter(t => t.status === 'Assigned').length
  const inProgress = tasks.value.filter(t => t.status === 'In Progress').length
  const emergency = tasks.value.filter(t => t.priority === 'Emergency').length
  return [
    { title: 'Total Active', value: tasks.value.length, icon: ClipboardList, iconBg: 'bg-blue-50', iconColor: 'text-[#2563EB]', accent: 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]' },
    { title: 'Awaiting Start', value: assigned, icon: Clock, iconBg: 'bg-amber-50', iconColor: 'text-amber-600', accent: 'bg-gradient-to-r from-amber-400 via-amber-500 to-orange-500' },
    { title: 'In Progress', value: inProgress, icon: Activity, iconBg: 'bg-purple-50', iconColor: 'text-purple-600', accent: 'bg-gradient-to-r from-purple-500 via-purple-600 to-indigo-500' },
    { title: 'Emergency', value: emergency, icon: AlertTriangle, iconBg: 'bg-red-50', iconColor: 'text-red-600', accent: 'bg-gradient-to-r from-red-500 via-red-600 to-rose-500' },
  ]
})

// --- Computed & Methods ---
const filteredTasks = computed(() => {
  let result = [...tasks.value]

  if (filters.search) {
    const q = filters.search.toLowerCase()
    result = result.filter(t => t.id.toLowerCase().includes(q) || t.title.toLowerCase().includes(q) || (t.area || '').toLowerCase().includes(q))
  }

  if (filters.status !== 'All') result = result.filter(t => t.status === filters.status)
  if (filters.priority !== 'All') result = result.filter(t => t.priority === filters.priority)

  if (filters.sort === 'Priority') {
    const pOrder = { 'Emergency': 1, 'High': 2, 'Medium': 3, 'Low': 4 }
    result.sort((a, b) => (pOrder[a.priority] || 5) - (pOrder[b.priority] || 5))
  } else if (filters.sort === 'Newest') {
    result.sort((a, b) => new Date(b.created_at || 0) - new Date(a.created_at || 0))
  }

  return result.sort((a, b) => (a.priority === 'Emergency' ? -1 : (b.priority === 'Emergency' ? 1 : 0)))
})

const getProgress = (status) => {
  const map = { 'Assigned': 15, 'In Progress': 60 }
  return map[status] || 0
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

const statusBadge = (status) => {
  const map = {
    'Assigned': 'bg-slate-100 text-slate-700 ring-slate-500/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

const actionButtonTheme = (status) => {
  if (status === 'Assigned') return 'bg-[#2563EB] hover:bg-[#1E40AF] focus-visible:ring-[#2563EB]/50'
  return 'bg-[#F59E0B] hover:bg-amber-600 focus-visible:ring-amber-500/50'
}

const actionButtonText = (status) => status === 'Assigned' ? 'Start Work' : 'Update Status'
const actionButtonIcon = () => PlayCircle

function formatDate(iso) {
  if (!iso) return '—'
  return new Date(iso).toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' })
}

async function loadTasks() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/tasks`, {
      headers: authHeaders(),
      params: { status: 'active' }
    })
    tasks.value = data.tasks || []
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load assigned tasks.'
  } finally {
    loading.value = false
  }
}

async function loadProfileSummary() {
  try {
    const { data } = await axios.get(`${API_BASE}/worker/profile`, { headers: authHeaders() })
    Object.assign(profile, data.profile)
  } catch (err) {
    // Non-fatal.
  }
}

onMounted(() => {
  loadTasks()
  loadProfileSummary()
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

.animate-fade-in {
  animation: fadeIn 0.3s ease-out forwards;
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

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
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