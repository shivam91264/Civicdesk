<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <!-- Header & Breadcrumbs -->
      <header class="mb-6 flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div class="min-w-0">
          <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
            <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
            <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="text-slate-900 font-semibold">Complaint Management</span>
          </nav>
          <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
            Complaint Management
          </h1>
          <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
            Review every complaint platform-wide and assign it to the right Civic Officer.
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
          @click="fetchComplaints"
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
        <p class="text-sm font-medium">Loading complaints…</p>
      </div>

      <template v-else>
        <!-- Summary Cards -->
        <section class="mb-6 grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
          <div
            v-for="card in summaryCards"
            :key="card.key"
            class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col sm:flex-row sm:items-center gap-3 sm:gap-4 min-w-0 group hover:border-slate-300/90 hover:shadow-md transition-all duration-200"
          >
            <div :class="['w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 transition-transform duration-200 group-hover:scale-105', card.iconBg]">
              <component :is="card.icon" class="w-5 h-5" :class="card.iconColor" aria-hidden="true" />
            </div>
            <div class="min-w-0">
              <p class="text-2xl font-bold text-slate-900 tracking-tight leading-none tabular-nums">
                {{ card.count }}
              </p>
              <p class="text-[11px] sm:text-xs font-semibold text-slate-500 uppercase tracking-wide mt-1.5 leading-snug break-words">
                {{ card.label }}
              </p>
            </div>
          </div>
        </section>

        <!-- Search & Filter Panel -->
        <section class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-6 flex flex-col xl:flex-row gap-3 xl:items-center">
          <div class="w-full xl:flex-1 xl:min-w-[260px] relative">
            <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
            <input
              v-model="filters.search"
              type="text"
              placeholder="Search title, category, ID, citizen..."
              class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
            />
          </div>
          <div class="w-full xl:w-auto xl:shrink-0 grid grid-cols-1 sm:grid-cols-3 gap-3">
            <select
              v-model="filters.status"
              @change="fetchComplaints"
              aria-label="Filter by status"
              class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] xl:min-w-[168px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
            >
              <option value="All">All Status</option>
              <option value="Unassigned">Unassigned</option>
              <option value="Pending">Pending</option>
              <option value="Under Review">Under Review</option>
              <option value="Assigned">Assigned</option>
              <option value="In Progress">In Progress</option>
              <option value="Resolved">Resolved</option>
              <option value="Closed">Closed</option>
            </select>
            <select
              v-model="filters.department"
              @change="fetchComplaints"
              aria-label="Filter by department"
              class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] xl:min-w-[180px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
            >
              <option value="All">All Departments</option>
              <option v-for="d in departments" :key="d" :value="d">{{ d }}</option>
            </select>
            <select
              v-model="filters.priority"
              @change="fetchComplaints"
              aria-label="Filter by priority"
              class="custom-select bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] xl:min-w-[160px] hover:border-slate-300 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all w-full cursor-pointer"
            >
              <option value="All">All Priorities</option>
              <option value="Emergency">Emergency</option>
              <option value="High">High</option>
              <option value="Medium">Medium</option>
              <option value="Low">Low</option>
            </select>
          </div>
        </section>

        <!-- Complaints Table (Desktop) -->
        <section class="hidden lg:block bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden mb-4 min-w-0">
          <div class="overflow-x-auto custom-scrollbar">
            <table class="w-full text-left border-collapse min-w-[920px]">
              <thead>
                <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                  <th class="px-5 py-3.5 whitespace-nowrap">Complaint</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Citizen</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Department</th>
                  <th class="px-4 py-3.5 whitespace-nowrap text-center">Priority</th>
                  <th class="px-4 py-3.5 whitespace-nowrap text-center">Status</th>
                  <th class="px-4 py-3.5 whitespace-nowrap">Assigned Officer</th>
                  <th class="px-5 py-3.5 whitespace-nowrap text-right">Action</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-sm">
                <tr
                  v-for="c in filteredComplaints"
                  :key="c.raw_id"
                  class="hover:bg-slate-50/80 transition-colors cursor-pointer group"
                  @click="openDrawer(c)"
                >
                  <td class="px-5 py-3.5 max-w-[270px]">
                    <span class="inline-block font-semibold text-[#2563EB] bg-blue-50/80 border border-blue-100 px-2 py-0.5 rounded-md text-[11px] font-mono">
                      {{ c.id }}
                    </span>
                    <p class="font-semibold text-slate-900 mt-1 leading-snug truncate" :title="c.title">
                      {{ c.title }}
                    </p>
                    <p class="text-xs text-slate-500 mt-0.5 truncate">{{ c.category }}</p>
                  </td>
                  <td class="px-4 py-3.5 text-slate-700 font-medium">
                    {{ c.citizen?.name || 'Unknown' }}
                  </td>
                  <td class="px-4 py-3.5 text-slate-700">
                    {{ c.department }}
                  </td>
                  <td class="px-4 py-3.5 text-center whitespace-nowrap">
                    <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide', getPriorityBadge(c.priority)]">
                      {{ c.priority }}
                    </span>
                  </td>
                  <td class="px-4 py-3.5 text-center whitespace-nowrap">
                    <span :class="['px-2.5 py-1 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center justify-center gap-1.5', getStatusBadge(c.status)]">
                      <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                      {{ c.status }}
                    </span>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap">
                    <span v-if="c.officer" class="font-medium text-slate-800 inline-flex items-center gap-1.5">
                      <UserCheck class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      {{ c.officer.name }}
                    </span>
                    <span v-else class="text-slate-400 italic text-[13px]">Unassigned</span>
                  </td>
                  <td class="px-5 py-3.5 text-right whitespace-nowrap" @click.stop>
                    <button
                      @click="openDrawer(c)"
                      class="px-3.5 py-1.5 min-h-[34px] text-xs font-semibold rounded-lg border transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                      :class="c.officer
                        ? 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50 hover:border-slate-300 shadow-[0_1px_2px_rgba(15,23,42,0.03)]'
                        : 'border-[#2563EB]/30 bg-blue-50/70 text-[#2563EB] hover:bg-[#2563EB] hover:border-[#2563EB] hover:text-white'"
                    >
                      {{ c.officer ? 'Reassign' : 'Assign' }}
                    </button>
                  </td>
                </tr>
                <tr v-if="filteredComplaints.length === 0">
                  <td colspan="7" class="px-6 py-14 text-center">
                    <div class="w-11 h-11 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-3">
                      <Search class="w-5 h-5" aria-hidden="true" />
                    </div>
                    <p class="text-sm font-medium text-slate-500">No complaints found matching the current filters.</p>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- Complaints Cards (Mobile & Tablet) -->
        <section class="lg:hidden grid grid-cols-1 md:grid-cols-2 gap-3.5 mb-4">
          <div
            v-for="c in filteredComplaints"
            :key="c.raw_id"
            class="bg-white p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-slate-300 hover:shadow-sm transition-all cursor-pointer active:scale-[0.99] flex flex-col justify-between min-w-0"
            @click="openDrawer(c)"
          >
            <div>
              <div class="flex justify-between items-start gap-2.5 mb-2">
                <span class="inline-block font-mono text-[11px] text-[#2563EB] bg-blue-50/80 border border-blue-100 px-2 py-0.5 rounded-md font-semibold break-all">
                  {{ c.id }}
                </span>
                <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5 shrink-0', getStatusBadge(c.status)]">
                  <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                  {{ c.status }}
                </span>
              </div>
              <h3 class="font-semibold text-slate-900 text-sm leading-snug break-words">{{ c.title }}</h3>
              <div class="flex flex-wrap items-center gap-2 mt-2">
                <span :class="['inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide', getPriorityBadge(c.priority)]">
                  {{ c.priority }}
                </span>
                <span class="text-xs text-slate-500 break-words">{{ c.category }}</span>
              </div>
              <p class="text-xs text-slate-500 mt-2.5 break-words">
                {{ c.department }} • {{ c.citizen?.name || 'Unknown' }}
              </p>
            </div>
            <div class="flex items-center justify-between gap-2 mt-3.5 pt-3 border-t border-slate-100">
              <span v-if="c.officer" class="text-xs font-medium text-slate-700 inline-flex items-center gap-1.5 min-w-0 truncate">
                <UserCheck class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ c.officer.name }}</span>
              </span>
              <span v-else class="text-xs text-slate-400 italic">Unassigned</span>
              <button
                @click.stop="openDrawer(c)"
                class="px-3 py-1.5 min-h-[34px] rounded-lg text-xs font-semibold border transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                :class="c.officer
                  ? 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50'
                  : 'border-[#2563EB]/30 bg-blue-50/70 text-[#2563EB] hover:bg-[#2563EB] hover:border-[#2563EB] hover:text-white'"
              >
                {{ c.officer ? 'Reassign' : 'Assign' }}
              </button>
            </div>
          </div>

          <div
            v-if="filteredComplaints.length === 0"
            class="md:col-span-2 text-center py-12 px-4 bg-white rounded-2xl border border-slate-200/80 text-slate-500"
          >
            <div class="w-10 h-10 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-2.5">
              <Search class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium">No complaints found matching the current filters.</p>
          </div>
        </section>
      </template>
    </main>

    <!-- Detail / Assign Drawer -->
    <Transition name="drawer" :duration="260">
      <div
        v-if="isDrawerOpen"
        class="fixed inset-0 z-50 flex justify-end overflow-hidden font-sans"
        role="dialog"
        aria-modal="true"
        aria-labelledby="complaint-drawer-title"
      >
        <div
          class="drawer-backdrop fixed inset-0 bg-slate-900/45 backdrop-blur-[2px]"
          @click="closeDrawer"
        ></div>
        <div class="drawer-panel relative w-full sm:max-w-lg bg-white h-full shadow-2xl border-l border-slate-200/80 flex flex-col">
          <div v-if="detailLoading" class="flex-1 flex flex-col items-center justify-center gap-3 text-slate-500 p-6">
            <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
            <p class="text-sm font-medium">Loading details…</p>
          </div>

          <template v-else-if="selectedComplaint">
            <!-- Drawer Header -->
            <div class="p-5 sm:p-6 border-b border-slate-100 bg-slate-50/70 flex items-start justify-between gap-3 shrink-0">
              <div class="min-w-0">
                <span class="inline-block font-mono text-xs text-[#2563EB] bg-blue-50 border border-blue-100 px-2 py-0.5 rounded-md font-semibold break-all">
                  {{ selectedComplaint.id }}
                </span>
                <h3 id="complaint-drawer-title" class="text-lg sm:text-xl font-bold text-slate-900 mt-2 leading-snug break-words">
                  {{ selectedComplaint.title }}
                </h3>
                <div class="flex flex-wrap gap-2 mt-3">
                  <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center gap-1.5', getStatusBadge(selectedComplaint.status)]">
                    <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                    {{ selectedComplaint.status }}
                  </span>
                  <span :class="['px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide inline-flex items-center', getPriorityBadge(selectedComplaint.priority)]">
                    {{ selectedComplaint.priority }}
                  </span>
                  <span
                    v-if="selectedComplaint.is_escalated"
                    class="px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide bg-red-600 text-white shadow-sm ring-1 ring-inset ring-red-700/20"
                  >
                    Escalated
                  </span>
                </div>
              </div>
              <button
                @click="closeDrawer"
                aria-label="Close complaint details"
                class="p-2 text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <X class="w-5 h-5" />
              </button>
            </div>

            <!-- Drawer Body -->
            <div class="flex-1 overflow-y-auto custom-scrollbar p-5 sm:p-6 space-y-5">
              <!-- Details -->
              <div class="space-y-3">
                <div class="bg-slate-50/80 rounded-xl p-4 border border-slate-200/70">
                  <p class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-1.5">Description</p>
                  <p class="text-sm text-slate-700 leading-relaxed break-words">{{ selectedComplaint.description }}</p>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                  <div class="bg-slate-50/80 rounded-xl p-3.5 border border-slate-200/70 min-w-0">
                    <p class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-1">Citizen</p>
                    <p class="text-sm font-semibold text-slate-900 break-words">{{ selectedComplaint.citizen?.name }}</p>
                    <p class="text-xs text-slate-500 mt-0.5 break-all">{{ selectedComplaint.citizen?.email }}</p>
                  </div>
                  <div class="bg-slate-50/80 rounded-xl p-3.5 border border-slate-200/70 min-w-0">
                    <p class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-1">Department</p>
                    <p class="text-sm font-semibold text-slate-900 break-words">{{ selectedComplaint.department }}</p>
                  </div>
                </div>

                <div class="bg-slate-50/80 rounded-xl p-4 border border-slate-200/70">
                  <p class="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-1.5 flex items-center gap-1.5">
                    <MapPin class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    Location
                  </p>
                  <p class="text-sm text-slate-700 leading-relaxed break-words">{{ selectedComplaint.location }}</p>
                </div>

                <div v-if="selectedComplaint.images?.length" class="grid grid-cols-2 sm:grid-cols-3 gap-2.5 pt-1">
                  <img
                    v-for="(img, i) in selectedComplaint.images"
                    :key="i"
                    :src="`${API_ORIGIN}${img}`"
                    loading="lazy"
                    class="w-full aspect-[4/3] object-cover rounded-xl border border-slate-200/80 bg-slate-100"
                  />
                </div>
              </div>

              <!-- Assign / Reassign Officer -->
              <div class="border-t border-slate-100 pt-5">
                <p class="text-sm font-bold text-slate-900 mb-3 leading-snug break-words">
                  {{ selectedComplaint.officer ? `Currently assigned to ${selectedComplaint.officer.name}` : 'Assign an Officer' }}
                </p>

                <div
                  v-if="selectedComplaint.eligible_officers.length === 0"
                  class="text-sm text-amber-800 bg-amber-50/90 border border-amber-200/80 rounded-xl p-3.5 flex items-start gap-2.5"
                >
                  <AlertTriangle class="w-4 h-4 text-amber-600 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="leading-relaxed break-words">
                    No active officers found in the "{{ selectedComplaint.department }}" department yet.
                  </span>
                </div>
                <div v-else class="flex flex-col sm:flex-row gap-2.5">
                  <select
                    v-model="selectedOfficerId"
                    aria-label="Select an officer"
                    class="custom-select flex-1 min-w-0 bg-slate-50/80 border border-slate-200 text-slate-700 text-sm font-medium rounded-xl pl-3.5 pr-9 py-2.5 min-h-[42px] hover:border-slate-300 focus:bg-white focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] focus:outline-none transition-all cursor-pointer"
                  >
                    <option value="" disabled>Select an officer…</option>
                    <option v-for="o in selectedComplaint.eligible_officers" :key="o.id" :value="o.id">
                      {{ o.name }} ({{ o.empId }})
                    </option>
                  </select>
                  <button
                    @click="assignOfficer"
                    :disabled="!selectedOfficerId || isAssigning"
                    class="bg-[#2563EB] hover:bg-[#1E40AF] text-white font-semibold px-5 py-2.5 min-h-[42px] rounded-xl shadow-sm transition-colors text-sm disabled:opacity-50 disabled:cursor-not-allowed shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                  >
                    {{ isAssigning ? 'Assigning…' : (selectedComplaint.officer ? 'Reassign' : 'Assign') }}
                  </button>
                </div>
                <p v-if="assignError" role="alert" class="text-red-600 text-xs font-medium mt-2 break-words">
                  {{ assignError }}
                </p>
              </div>

              <!-- Close Complaint -->
              <div
                v-if="!['Resolved', 'Closed'].includes(selectedComplaint.status)"
                class="border-t border-slate-100 pt-5"
              >
                <div class="bg-slate-50/70 border border-slate-200/70 rounded-xl p-4">
                  <p class="text-sm font-bold text-slate-900 mb-1">Close Complaint</p>
                  <p class="text-xs text-slate-500 leading-relaxed mb-3">
                    Use this to close the complaint directly — e.g. duplicates or out-of-scope submissions — without routing it through an officer.
                  </p>
                  <textarea
                    v-model="closeRemark"
                    rows="2"
                    placeholder="Reason (optional)"
                    class="w-full bg-white border border-slate-200 text-slate-700 placeholder:text-slate-400 text-sm rounded-xl px-3.5 py-2.5 focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] focus:outline-none resize-y min-h-[72px] mb-3 transition-all"
                  ></textarea>
                  <button
                    @click="closeComplaint"
                    :disabled="isClosing"
                    class="w-full bg-slate-800 hover:bg-slate-900 text-white font-semibold px-5 py-2.5 min-h-[42px] rounded-xl shadow-sm transition-colors text-sm disabled:opacity-50 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-700/40 focus-visible:ring-offset-1"
                  >
                    {{ isClosing ? 'Closing…' : 'Close Complaint' }}
                  </button>
                  <p v-if="closeError" role="alert" class="text-red-600 text-xs font-medium mt-2 break-words">
                    {{ closeError }}
                  </p>
                </div>
              </div>

              <!-- Status History -->
              <div v-if="selectedComplaint.status_logs?.length" class="border-t border-slate-100 pt-5">
                <p class="text-sm font-bold text-slate-900 mb-3.5">Status History</p>
                <div class="relative border-l-2 border-slate-200/80 ml-2 space-y-4 py-1">
                  <div v-for="(log, i) in selectedComplaint.status_logs" :key="i" class="relative pl-5 text-sm min-w-0">
                    <span class="absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 border-[#2563EB] ring-4 ring-white"></span>
                    <p class="text-slate-800 font-semibold text-xs sm:text-sm leading-snug break-words">
                      {{ log.old_status || 'Created' }} → {{ log.new_status }}
                    </p>
                    <p class="text-xs text-slate-500 mt-0.5 leading-relaxed break-words">{{ log.remark }}</p>
                  </div>
                </div>
              </div>
            </div>
          </template>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { API_ORIGIN } from '@/config/api'
import { ref, computed, onMounted, onBeforeUnmount } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import {
  Calendar, Search, X, ClipboardList, UserX, Loader2, CheckCircle2,
  ChevronRight, AlertTriangle, RefreshCw, MapPin, UserCheck
} from 'lucide-vue-next';

const API_BASE = '/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });

const isLoading = ref(true);
const errorMessage = ref('');
const complaints = ref([]);
const departments = ref([]);
const summary = ref({ total: 0, unassigned: 0, in_progress: 0, resolved: 0 });
const filters = ref({ search: '', status: 'All', department: 'All', priority: 'All' });

const isDrawerOpen = ref(false);
const detailLoading = ref(false);
const selectedComplaint = ref(null);
const selectedOfficerId = ref('');
const isAssigning = ref(false);
const assignError = ref('');
let drawerCloseTimer = null;

const summaryCards = computed(() => [
  { key: 'total',       label: 'Total Complaints', count: summary.value.total,       icon: ClipboardList, iconBg: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       iconColor: 'text-[#2563EB]' },
  { key: 'unassigned',  label: 'Unassigned',       count: summary.value.unassigned,  icon: UserX,         iconBg: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         iconColor: 'text-red-600' },
  { key: 'in_progress', label: 'In Progress',      count: summary.value.in_progress, icon: Loader2,       iconBg: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     iconColor: 'text-amber-600' },
  { key: 'resolved',    label: 'Resolved/Closed',  count: summary.value.resolved,    icon: CheckCircle2,  iconBg: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', iconColor: 'text-emerald-600' },
]);

const filteredComplaints = computed(() => {
  if (!filters.value.search.trim()) return complaints.value;
  const q = filters.value.search.trim().toLowerCase();
  return complaints.value.filter(c =>
    c.title.toLowerCase().includes(q) ||
    c.category.toLowerCase().includes(q) ||
    c.id.toLowerCase().includes(q) ||
    (c.citizen?.name || '').toLowerCase().includes(q)
  );
});

const getStatusBadge = (status) => {
  switch (status) {
    case 'Pending': return 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15';
    case 'Under Review': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    case 'Assigned': return 'bg-blue-50 text-blue-700 ring-1 ring-inset ring-blue-600/20';
    case 'In Progress': return 'bg-indigo-50 text-indigo-700 ring-1 ring-inset ring-indigo-600/20';
    case 'Resolved': return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
    case 'Closed': return 'bg-slate-200/80 text-slate-600 ring-1 ring-inset ring-slate-500/20';
    default: return 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15';
  }
};

const getPriorityBadge = (priority) => {
  switch (priority) {
    case 'Emergency': return 'bg-red-600 text-white shadow-sm ring-1 ring-inset ring-red-700/25';
    case 'High': return 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
    case 'Medium': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    case 'Low': return 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20';
    default: return 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15';
  }
};

const fetchComplaints = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/complaints`, {
      params: {
        status: filters.value.status,
        department: filters.value.department,
        priority: filters.value.priority,
      },
      ...authHeaders()
    });
    complaints.value = data.complaints;
    summary.value = data.summary;
    departments.value = data.departments;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else errorMessage.value = err.response?.data?.message || 'Failed to load complaints.';
  } finally {
    isLoading.value = false;
  }
};

const closeRemark = ref('');
const isClosing = ref(false);
const closeError = ref('');

const openDrawer = async (c) => {
  if (drawerCloseTimer) {
    clearTimeout(drawerCloseTimer);
    drawerCloseTimer = null;
  }
  isDrawerOpen.value = true;
  detailLoading.value = true;
  selectedComplaint.value = null;
  selectedOfficerId.value = '';
  assignError.value = '';
  closeRemark.value = '';
  closeError.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/complaints/${c.raw_id}`, authHeaders());
    selectedComplaint.value = data.complaint;
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Failed to load complaint details.';
    isDrawerOpen.value = false;
  } finally {
    detailLoading.value = false;
  }
};

const closeDrawer = () => {
  isDrawerOpen.value = false;
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
  drawerCloseTimer = setTimeout(() => {
    selectedComplaint.value = null;
    drawerCloseTimer = null;
  }, 260);
};

const handleKeydown = (e) => {
  if (e.key === 'Escape' && isDrawerOpen.value) closeDrawer();
};

const assignOfficer = async () => {
  if (!selectedOfficerId.value || !selectedComplaint.value) return;
  isAssigning.value = true;
  assignError.value = '';
  try {
    await axios.patch(
      `${API_BASE}/complaints/${selectedComplaint.value.raw_id}/assign`,
      { officer_id: selectedOfficerId.value },
      authHeaders()
    );
    closeDrawer();
    await fetchComplaints();
  } catch (err) {
    assignError.value = err.response?.data?.message || 'Failed to assign officer.';
  } finally {
    isAssigning.value = false;
  }
};

const closeComplaint = async () => {
  if (!selectedComplaint.value) return;
  isClosing.value = true;
  closeError.value = '';
  try {
    await axios.patch(
      `${API_BASE}/complaints/${selectedComplaint.value.raw_id}/close`,
      { remark: closeRemark.value },
      authHeaders()
    );
    closeRemark.value = '';
    closeDrawer();
    await fetchComplaints();
  } catch (err) {
    closeError.value = err.response?.data?.message || 'Failed to close complaint.';
  } finally {
    isClosing.value = false;
  }
};

onMounted(() => {
  fetchComplaints();
  window.addEventListener('keydown', handleKeydown);
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (drawerCloseTimer) clearTimeout(drawerCloseTimer);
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

/* Drawer Enter / Leave Transition */
.drawer-enter-active .drawer-backdrop,
.drawer-leave-active .drawer-backdrop { transition: opacity 0.22s ease; }
.drawer-enter-from .drawer-backdrop,
.drawer-leave-to .drawer-backdrop { opacity: 0; }

.drawer-enter-active .drawer-panel,
.drawer-leave-active .drawer-panel { transition: transform 0.26s cubic-bezier(0.16, 1, 0.3, 1); }
.drawer-enter-from .drawer-panel,
.drawer-leave-to .drawer-panel { transform: translateX(100%); }
</style>