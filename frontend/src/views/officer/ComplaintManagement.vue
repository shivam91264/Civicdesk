<template>
  <div class="w-full max-w-[1400px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Breadcrumb & Header -->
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
          <span class="text-slate-900 font-semibold" aria-current="page">Complaint Management</span>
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
              Complaint Management
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Review, assign, and monitor complaints assigned to you.
            </p>
          </div>
        </div>
      </div>
    </header>

    <!-- Summary Cards -->
    <section aria-label="Complaint Summary" class="stats-grid grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3 sm:gap-4">
      <article
        v-for="stat in topStats"
        :key="stat.label"
        class="group relative flex flex-col min-w-0 overflow-hidden bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/75 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200"
      >
        <div
          class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 pointer-events-none"
          aria-hidden="true"
        ></div>

        <div
          :class="[
            'w-9 h-9 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center mb-3 shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] group-hover:scale-105 motion-reduce:group-hover:scale-100 transition-transform duration-200',
            stat.bg,
            stat.color
          ]"
          aria-hidden="true"
        >
          <component :is="stat.icon" class="w-4 h-4" />
        </div>
        <p class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-none tabular-nums truncate">
          {{ stat.value }}
        </p>
        <p class="text-xs font-medium text-slate-500 mt-1.5 truncate">
          {{ stat.label }}
        </p>
      </article>
    </section>

    <!-- Toolbar (Search & Filters) -->
    <section
      aria-label="Search and Filters"
      class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] flex flex-col lg:flex-row gap-3 justify-between items-stretch lg:items-center"
    >
      <!-- Search -->
      <div class="relative w-full lg:w-96">
        <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search by ID, Title, or Citizen..."
          aria-label="Search complaints"
          class="w-full h-10 pl-10 pr-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
        />
      </div>

      <!-- Filters -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:flex items-center gap-2.5 w-full lg:w-auto">
        <div class="relative min-w-0 lg:min-w-[160px]">
          <select
            v-model="filters.status"
            aria-label="Filter by status"
            class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-700 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
          >
            <option value="All">All Statuses</option>
            <option value="Assigned">Assigned</option>
            <option value="In Progress">In Progress</option>
            <option value="Resolved">Resolved</option>
            <option value="Closed">Closed</option>
          </select>
          <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
        </div>

        <div class="relative min-w-0 lg:min-w-[160px]">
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
        @click="fetchComplaints"
        class="w-full sm:w-auto min-h-[38px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <!-- Data Table Container -->
    <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden">

      <!-- Desktop & Tablet Table -->
      <div class="hidden md:block table-scroll overflow-x-auto">
        <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
          <thead class="bg-slate-50/90 text-slate-500 font-semibold uppercase text-[11px] tracking-[0.06em] border-b border-slate-200/80">
            <tr>
              <th scope="col" class="px-5 py-3.5">Complaint ID</th>
              <th scope="col" class="px-5 py-3.5">Title &amp; Citizen</th>
              <th scope="col" class="px-5 py-3.5">Category</th>
              <th scope="col" class="px-5 py-3.5">Status</th>
              <th scope="col" class="px-5 py-3.5">Priority</th>
              <th scope="col" class="px-5 py-3.5">Assigned Worker</th>
              <th scope="col" class="px-5 py-3.5">Date</th>
              <th scope="col" class="px-5 py-3.5 text-center">Actions</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100 bg-white">
            <tr v-if="isLoading">
              <td colspan="8" class="px-6 py-14 text-center">
                <div class="inline-flex flex-col items-center gap-2.5 text-slate-500 text-sm font-medium">
                  <Loader2 class="w-6 h-6 text-[#2563EB] animate-spin motion-reduce:animate-none" aria-hidden="true" />
                  <span>Loading complaints…</span>
                </div>
              </td>
            </tr>

            <tr
              v-for="cmp in complaints"
              :key="cmp.id"
              v-else
              class="hover:bg-slate-50/80 transition-colors duration-150 group"
            >
              <td class="px-5 py-4 align-middle">
                <span class="inline-flex items-center px-2.5 py-1 rounded-lg bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums">
                  {{ cmp.id }}
                </span>
              </td>
              <td class="px-5 py-4 align-middle max-w-[260px]">
                <p class="font-bold text-slate-900 truncate">{{ cmp.title }}</p>
                <p class="text-xs text-slate-500 truncate mt-0.5">{{ cmp.citizen }} • {{ cmp.area }}</p>
              </td>
              <td class="px-5 py-4 text-slate-700 font-medium align-middle">{{ cmp.category }}</td>
              <td class="px-5 py-4 align-middle">
                <span :class="`inline-flex items-center px-2.5 py-1 rounded-full text-xs font-bold ring-1 ring-inset ${statusColor(cmp.status)}`">
                  {{ cmp.status }}
                </span>
              </td>
              <td class="px-5 py-4 align-middle">
                <span :class="`inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-bold ring-1 ring-inset w-max ${priorityColor(cmp.priority)}`">
                  <AlertTriangle v-if="cmp.priority === 'Emergency'" class="w-3 h-3 shrink-0" aria-hidden="true" />
                  {{ cmp.priority }}
                </span>
              </td>
              <td class="px-5 py-4 align-middle">
                <span :class="cmp.worker ? 'text-slate-700 font-medium' : 'text-slate-400 italic'">
                  {{ cmp.worker || 'Unassigned' }}
                </span>
              </td>
              <td class="px-5 py-4 text-slate-600 tabular-nums align-middle">{{ cmp.date }}</td>
              <td class="px-5 py-4 align-middle">
                <div class="flex items-center justify-center gap-1.5">
                  <router-link
                    :to="`/officer/complaints/${cmp.rawId}`"
                    class="w-8 h-8 text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors inline-flex items-center justify-center focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                    title="View Details"
                    aria-label="View Details"
                  >
                    <Eye class="w-4 h-4" aria-hidden="true" />
                  </router-link>
                  <button
                    v-if="!cmp.worker && cmp.status !== 'Resolved' && cmp.status !== 'Closed'"
                    type="button"
                    @click="openModal('assign', cmp)"
                    class="w-8 h-8 text-slate-400 hover:text-purple-600 hover:bg-purple-50 rounded-lg transition-colors inline-flex items-center justify-center focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-400/50"
                    title="Assign Worker"
                    aria-label="Assign Worker"
                  >
                    <Users class="w-4 h-4" aria-hidden="true" />
                  </button>
                  <button
                    v-if="cmp.status === 'Assigned' && !cmp.worker"
                    type="button"
                    @click="openModal('return', cmp)"
                    class="w-8 h-8 text-slate-400 hover:text-amber-600 hover:bg-amber-50 rounded-lg transition-colors inline-flex items-center justify-center focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400/50"
                    title="Send Back to Admin"
                    aria-label="Send Back to Admin"
                  >
                    <Undo2 class="w-4 h-4" aria-hidden="true" />
                  </button>
                </div>
              </td>
            </tr>

            <tr v-if="!isLoading && complaints.length === 0">
              <td colspan="8" class="px-6 py-14 text-center">
                <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3">
                  <Search class="w-5 h-5 text-slate-300" aria-hidden="true" />
                </div>
                <p class="font-bold text-slate-700 text-sm">No complaints found</p>
                <p class="text-xs sm:text-sm text-slate-500 mt-1">Try adjusting your search or filters.</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Mobile Complaint Cards -->
      <div class="md:hidden divide-y divide-slate-100">
        <div v-if="isLoading" class="px-4 py-12 flex flex-col items-center justify-center gap-2.5 text-slate-500 text-sm font-medium">
          <Loader2 class="w-6 h-6 text-[#2563EB] animate-spin motion-reduce:animate-none" aria-hidden="true" />
          <span>Loading complaints…</span>
        </div>

        <article
          v-for="cmp in complaints"
          :key="cmp.id"
          v-else
          class="p-4 space-y-3 hover:bg-slate-50/60 transition-colors min-w-0"
        >
          <div class="flex items-start justify-between gap-2 min-w-0">
            <span class="inline-flex items-center px-2 py-0.5 rounded-lg bg-slate-100/90 ring-1 ring-inset ring-slate-200/80 font-mono text-xs font-semibold text-slate-700 tabular-nums">
              {{ cmp.id }}
            </span>
            <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-bold ring-1 ring-inset shrink-0 ${statusColor(cmp.status)}`">
              {{ cmp.status }}
            </span>
          </div>

          <div class="min-w-0">
            <h3 class="text-sm font-bold text-slate-900 leading-snug break-words">{{ cmp.title }}</h3>
            <p class="text-xs text-slate-500 mt-0.5 break-words">{{ cmp.citizen }} • {{ cmp.area }}</p>
          </div>

          <div class="flex flex-wrap items-center gap-2 text-xs">
            <span :class="`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full font-bold ring-1 ring-inset ${priorityColor(cmp.priority)}`">
              <AlertTriangle v-if="cmp.priority === 'Emergency'" class="w-3 h-3 shrink-0" aria-hidden="true" />
              {{ cmp.priority }}
            </span>
            <span class="px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600 font-medium">
              {{ cmp.category }}
            </span>
          </div>

          <div class="flex items-center justify-between gap-2 text-xs text-slate-500 pt-0.5">
            <span :class="['truncate', cmp.worker ? 'font-medium text-slate-700' : 'italic text-slate-400']">
              {{ cmp.worker || 'Unassigned' }}
            </span>
            <span class="tabular-nums shrink-0">{{ cmp.date }}</span>
          </div>

          <div class="flex items-center gap-2 pt-2 border-t border-slate-100">
            <router-link
              :to="`/officer/complaints/${cmp.rawId}`"
              class="flex-1 min-h-[38px] inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-50/80 text-[#2563EB] hover:bg-[#2563EB] hover:text-white text-xs font-bold transition-colors"
            >
              <Eye class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
              <span>View Details</span>
            </router-link>
            <button
              v-if="!cmp.worker && cmp.status !== 'Resolved' && cmp.status !== 'Closed'"
              type="button"
              @click="openModal('assign', cmp)"
              class="min-h-[38px] w-10 inline-flex items-center justify-center rounded-xl bg-purple-50 text-purple-600 hover:bg-purple-100 transition-colors shrink-0"
              title="Assign Worker"
              aria-label="Assign Worker"
            >
              <Users class="w-4 h-4" aria-hidden="true" />
            </button>
            <button
              v-if="cmp.status === 'Assigned' && !cmp.worker"
              type="button"
              @click="openModal('return', cmp)"
              class="min-h-[38px] w-10 inline-flex items-center justify-center rounded-xl bg-amber-50 text-amber-600 hover:bg-amber-100 transition-colors shrink-0"
              title="Send Back to Admin"
              aria-label="Send Back to Admin"
            >
              <Undo2 class="w-4 h-4" aria-hidden="true" />
            </button>
          </div>
        </article>

        <div v-if="!isLoading && complaints.length === 0" class="px-4 py-12 text-center">
          <div class="w-12 h-12 rounded-2xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center mx-auto mb-3">
            <Search class="w-5 h-5 text-slate-300" aria-hidden="true" />
          </div>
          <p class="font-bold text-slate-700 text-sm">No complaints found</p>
          <p class="text-xs text-slate-500 mt-1">Try adjusting your search or filters.</p>
        </div>
      </div>
    </section>

    <!-- Teleport Modals to Body for correct z-indexing -->
    <Teleport to="body">
      <!-- Assign Worker Modal -->
      <div
        v-if="activeModal === 'assign'"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div
          role="dialog"
          aria-modal="true"
          :aria-label="`Assign Field Worker — ${activeComplaint.id}`"
          class="bg-white rounded-2xl w-full max-w-lg shadow-2xl border border-slate-200/80 overflow-hidden"
        >
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center gap-3">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight truncate">
              Assign Field Worker — {{ activeComplaint.id }}
            </h3>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <div class="p-4 bg-slate-50/80 border-b border-slate-100">
            <div class="relative">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="workerSearch"
                type="text"
                placeholder="Search available workers..."
                aria-label="Search available workers"
                class="w-full h-10 pl-10 pr-4 bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>
          </div>

          <div class="max-h-64 overflow-y-auto p-2.5 space-y-1">
            <p v-if="workersLoading" class="text-sm text-slate-400 text-center py-6">Loading workers…</p>
            <p v-else-if="filteredWorkers.length === 0" class="text-sm text-slate-400 text-center py-6">No workers found in your department.</p>
            <div
              v-for="worker in filteredWorkers"
              :key="worker.id"
              class="p-3 hover:bg-slate-50 rounded-xl flex items-center justify-between gap-3 border border-transparent hover:border-slate-200/80 transition-colors"
            >
              <div class="flex items-center gap-3 min-w-0">
                <div class="w-10 h-10 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 rounded-full flex items-center justify-center font-bold text-sm shrink-0">
                  {{ worker.name.charAt(0) }}
                </div>
                <div class="min-w-0">
                  <p class="font-bold text-slate-900 text-sm truncate">{{ worker.name }}</p>
                  <p class="text-xs text-slate-500 tabular-nums">{{ worker.activeTasks }} Active Tasks</p>
                </div>
              </div>
              <button
                type="button"
                @click="assignWorker(worker.id)"
                :disabled="isAssigning"
                class="min-h-[34px] px-3.5 py-1.5 bg-blue-50 text-[#2563EB] hover:bg-[#2563EB] hover:text-white text-xs font-bold rounded-lg ring-1 ring-inset ring-blue-600/15 hover:ring-[#2563EB] transition-colors disabled:opacity-50 shrink-0"
              >
                Assign
              </button>
            </div>
          </div>
          <p v-if="modalError" class="text-red-600 text-xs font-medium px-5 pb-4">{{ modalError }}</p>
        </div>
      </div>

      <!-- Return to Admin Modal -->
      <div
        v-if="activeModal === 'return'"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div
          role="dialog"
          aria-modal="true"
          :aria-label="`Send Back to Admin — ${activeComplaint.id}`"
          class="bg-white rounded-2xl w-full max-w-md shadow-2xl border border-slate-200/80 overflow-hidden"
        >
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center gap-3">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight truncate">
              Send Back to Admin — {{ activeComplaint.id }}
            </h3>
            <button
              type="button"
              @click="closeModal"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>
          <div class="p-5 space-y-4">
            <p class="text-sm text-slate-600 leading-relaxed">
              This unassigns the complaint from you and returns it to the admin queue for re-review.
            </p>
            <textarea
              v-model="returnRemark"
              rows="3"
              placeholder="Explain why this is being sent back (required)..."
              aria-label="Reason for sending back"
              class="w-full p-3 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
            ></textarea>
          </div>
          <p v-if="modalError" class="text-red-600 text-xs font-medium px-5 pb-3">{{ modalError }}</p>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex gap-2.5 justify-end">
            <button
              type="button"
              @click="closeModal"
              class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 hover:bg-slate-200/70 rounded-xl transition-colors"
            >
              Cancel
            </button>
            <button
              type="button"
              @click="returnToAdmin"
              :disabled="!returnRemark.trim() || isReturning"
              class="min-h-[40px] px-4 py-2 text-sm font-bold text-white bg-amber-600 hover:bg-amber-700 shadow-sm rounded-xl transition-colors disabled:opacity-50"
            >
              {{ isReturning ? 'Sending…' : 'Send Back' }}
            </button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted, watch } from 'vue'
import axios from 'axios'
import {
  Search, AlertTriangle, Eye, Users, X, Undo2, ClipboardList, Clock,
  CheckCircle, Zap, ChevronRight, ChevronDown, AlertCircle, RefreshCw, Loader2
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })

// Data State
const searchQuery = ref('')
const activeModal = ref(null)
const activeComplaint = ref({})
const modalError = ref('')

const filters = reactive({
  status: 'All',
  priority: 'All'
})

const complaints = ref([])
const isLoading = ref(false)
const loadError = ref('')

const summary = ref({ total: 0, assigned: 0, in_progress: 0, resolved: 0, emergency: 0, avg_resolution: 'N/A' })

const topStats = computed(() => ([
  { label: 'Total Complaints', value: summary.value.total, icon: ClipboardList, bg: 'bg-blue-50', color: 'text-[#2563EB]' },
  { label: 'Assigned', value: summary.value.assigned, icon: Users, bg: 'bg-purple-50', color: 'text-purple-600' },
  { label: 'In Progress', value: summary.value.in_progress, icon: Clock, bg: 'bg-amber-50', color: 'text-amber-600' },
  { label: 'Resolved', value: summary.value.resolved, icon: CheckCircle, bg: 'bg-emerald-50', color: 'text-emerald-600' },
  { label: 'Emergency', value: summary.value.emergency, icon: Zap, bg: 'bg-red-50', color: 'text-red-600' },
  { label: 'Avg. Resol. Time', value: summary.value.avg_resolution, icon: Clock, bg: 'bg-slate-100', color: 'text-slate-600' },
]))

let searchDebounce = null
const fetchComplaints = async () => {
  isLoading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/complaints`, {
      ...authHeaders(),
      params: {
        search: searchQuery.value || undefined,
        status: filters.status,
        priority: filters.priority,
      }
    })
    complaints.value = data.complaints
    summary.value = data.summary_stats
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load complaints.'
  } finally {
    isLoading.value = false
  }
}

watch(searchQuery, () => {
  clearTimeout(searchDebounce)
  searchDebounce = setTimeout(fetchComplaints, 300)
})
watch(() => [filters.status, filters.priority], fetchComplaints)

// Workers (for Assign modal)
const workers = ref([])
const workersLoading = ref(false)
const workerSearch = ref('')
const isAssigning = ref(false)
const isReturning = ref(false)
const returnRemark = ref('')

const filteredWorkers = computed(() => {
  if (!workerSearch.value) return workers.value
  const q = workerSearch.value.toLowerCase()
  return workers.value.filter(w => w.name.toLowerCase().includes(q))
})

const fetchWorkers = async () => {
  workersLoading.value = true
  try {
    const { data } = await axios.get(`${API_BASE}/workers`, authHeaders())
    workers.value = data.workers
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to load workers.'
  } finally {
    workersLoading.value = false
  }
}

// Visual Helpers
const statusColor = (status) => {
  const map = {
    'Assigned': 'bg-purple-50 text-purple-700 ring-purple-600/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20',
    'Resolved': 'bg-emerald-50 text-emerald-700 ring-emerald-600/20',
    'Closed': 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

const priorityColor = (priority) => {
  const map = {
    'Emergency': 'bg-red-50 text-red-700 ring-red-600/20',
    'High': 'bg-orange-50 text-orange-700 ring-orange-600/20',
    'Medium': 'bg-blue-50 text-blue-700 ring-blue-600/20',
    'Low': 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
  return map[priority] || 'bg-slate-100 text-slate-600 ring-slate-500/20'
}

const openModal = (type, complaint) => {
  activeComplaint.value = complaint
  activeModal.value = type
  modalError.value = ''
  returnRemark.value = ''
  if (type === 'assign') {
    workerSearch.value = ''
    fetchWorkers()
  }
}

const closeModal = () => {
  activeModal.value = null
  activeComplaint.value = {}
}

const assignWorker = async (workerId) => {
  isAssigning.value = true
  modalError.value = ''
  try {
    await axios.patch(
      `${API_BASE}/complaints/${activeComplaint.value.rawId}/assign-worker`,
      { worker_id: workerId },
      authHeaders()
    )
    closeModal()
    await fetchComplaints()
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to assign worker.'
  } finally {
    isAssigning.value = false
  }
}

const returnToAdmin = async () => {
  if (!returnRemark.value.trim()) return
  isReturning.value = true
  modalError.value = ''
  try {
    await axios.patch(
      `${API_BASE}/complaints/${activeComplaint.value.rawId}/return-to-admin`,
      { remark: returnRemark.value },
      authHeaders()
    )
    closeModal()
    await fetchComplaints()
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to send complaint back.'
  } finally {
    isReturning.value = false
  }
}

const handleKeydown = (event) => {
  if (event.key === 'Escape' && activeModal.value) {
    closeModal()
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  fetchComplaints()
})

onUnmounted(() => {
  clearTimeout(searchDebounce)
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
  .stats-grid {
    grid-template-columns: minmax(0, 1fr);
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

.animate-fade-in {
  animation: fadeIn 0.2s ease-out;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
  }
}
</style>