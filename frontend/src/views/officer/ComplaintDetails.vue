<template>
  <div class="w-full max-w-[1400px] mx-auto space-y-5 sm:space-y-6 min-w-0 font-sans antialiased text-slate-800">

    <!-- Loading State -->
    <div
      v-if="isLoading"
      role="status"
      aria-live="polite"
      class="bg-white rounded-2xl border border-slate-200/80 shadow-sm px-6 py-20 flex flex-col items-center justify-center text-center"
    >
      <div class="w-12 h-12 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3">
        <Loader2 class="w-6 h-6 animate-spin motion-reduce:animate-none" aria-hidden="true" />
      </div>
      <p class="text-sm font-medium text-slate-500">Loading complaint…</p>
    </div>

    <!-- Error State -->
    <div
      v-else-if="loadError"
      role="alert"
      class="bg-red-50/90 border border-red-200/80 text-red-700 rounded-2xl p-6 sm:p-8 flex flex-col sm:flex-row sm:items-center justify-between gap-4 shadow-sm"
    >
      <div class="flex items-start gap-3 min-w-0">
        <AlertCircle class="w-5 h-5 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
        <p class="text-sm font-medium leading-relaxed break-words">{{ loadError }}</p>
      </div>
      <button
        type="button"
        @click="fetchComplaint"
        class="w-full sm:w-auto min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-sm font-bold shrink-0 shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
      >
        <RefreshCw class="w-4 h-4 shrink-0" aria-hidden="true" />
        <span>Retry</span>
      </button>
    </div>

    <template v-else>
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
            <router-link
              to="/officer/complaints"
              class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Complaint Management
            </router-link>
            <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span class="text-slate-900 font-semibold font-mono text-xs" aria-current="page">{{ complaint.id }}</span>
          </nav>

          <div class="flex flex-wrap items-center gap-2.5 sm:gap-3 mt-1 min-w-0">
            <h1 class="text-2xl sm:text-[28px] lg:text-[30px] font-extrabold text-slate-900 tracking-[-0.025em] leading-tight break-words">
              {{ complaint.title }}
            </h1>
            <span :class="`inline-flex items-center px-2.5 py-1 text-xs font-bold rounded-full ring-1 ring-inset whitespace-nowrap shrink-0 ${statusBadge(complaint.status)}`">
              {{ complaint.status }}
            </span>
          </div>
        </div>
      </header>

      <!-- Quick Statistics Row -->
      <section aria-label="Complaint Statistics" class="stats-grid grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-4">
        <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 sm:gap-3.5 min-w-0 hover:border-blue-200 transition-colors">
          <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
            <Clock class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Complaint Age</p>
            <p class="text-base sm:text-lg font-extrabold text-slate-900 tabular-nums leading-tight mt-0.5 truncate">{{ complaint.complaintAge }} Days</p>
          </div>
        </article>

        <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 sm:gap-3.5 min-w-0 hover:border-indigo-200 transition-colors">
          <div class="w-10 h-10 rounded-xl bg-indigo-50 text-indigo-600 ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
            <Calendar class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Target Date (7-day SLA)</p>
            <p class="text-base sm:text-lg font-extrabold text-slate-900 tabular-nums leading-tight mt-0.5 truncate">{{ complaint.targetDate }}</p>
          </div>
        </article>

        <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 sm:gap-3.5 min-w-0 hover:border-amber-200 transition-colors">
          <div class="w-10 h-10 rounded-xl bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
            <AlertCircle class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Days Remaining</p>
            <p class="text-base sm:text-lg font-extrabold text-amber-600 tabular-nums leading-tight mt-0.5 truncate">{{ complaint.daysRemaining }} Days</p>
          </div>
        </article>

        <article class="bg-white p-3.5 sm:p-4 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] flex items-center gap-3 sm:gap-3.5 min-w-0 hover:border-slate-300 transition-colors">
          <div :class="['w-10 h-10 rounded-xl ring-1 ring-inset flex items-center justify-center shrink-0', priorityIconBg(complaint.priority)]">
            <Flag class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <p class="text-[11px] sm:text-xs font-medium text-slate-500 truncate">Priority Level</p>
            <p :class="['text-base sm:text-lg font-extrabold leading-tight mt-0.5 truncate', priorityTextColor(complaint.priority)]">{{ complaint.priority }}</p>
          </div>
        </article>
      </section>

      <!-- Main Two-Column Layout -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6 items-start">

        <!-- Left Column: Main Information -->
        <div class="lg:col-span-8 space-y-5 sm:space-y-6 min-w-0">

          <!-- Complaint Description -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0">
                <FileText class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Description &amp; Details</h2>
            </div>
            <div class="p-4 sm:p-5">
              <p class="text-sm text-slate-700 leading-relaxed bg-slate-50/80 p-4 rounded-xl border border-slate-200/70 whitespace-pre-line break-words">
                {{ complaint.description }}
              </p>
            </div>
          </section>

          <!-- Uploaded Images -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Image class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">
                Evidence Attached ({{ complaint.images.length }})
              </h2>
            </div>
            <div class="p-4 sm:p-5">
              <div v-if="complaint.images.length" class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
                <button
                  v-for="(img, idx) in complaint.images"
                  :key="idx"
                  type="button"
                  @click="openImage(img)"
                  :aria-label="`View evidence image ${idx + 1}`"
                  class="aspect-square rounded-xl border border-slate-200/90 overflow-hidden cursor-pointer group relative bg-slate-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                >
                  <img
                    :src="img"
                    alt="Complaint Evidence"
                    class="w-full h-full object-cover transition-transform duration-300 group-hover:scale-105"
                  />
                  <div class="absolute inset-0 bg-slate-900/0 group-hover:bg-slate-900/25 transition-colors flex items-center justify-center">
                    <span class="w-9 h-9 rounded-full bg-white/90 text-slate-900 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity shadow-sm">
                      <Eye class="w-4 h-4" aria-hidden="true" />
                    </span>
                  </div>
                </button>
              </div>
              <p v-else class="text-sm text-slate-400">No images were attached to this complaint.</p>
            </div>
          </section>

          <!-- Location Information -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0">
                <MapPin class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Location Information</h2>
            </div>
            <div class="p-4 sm:p-5 space-y-4">
              <div class="p-3.5 rounded-xl bg-slate-50/80 border border-slate-200/70">
                <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em]">Address</p>
                <p class="text-sm font-semibold text-slate-900 mt-1 break-words">{{ complaint.location.address }}</p>
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4">
                <div class="p-3.5 rounded-xl bg-slate-50/80 border border-slate-200/70">
                  <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em]">Ward</p>
                  <p class="text-sm font-semibold text-slate-900 mt-1 break-words">{{ complaint.location.ward }}</p>
                </div>
                <div class="p-3.5 rounded-xl bg-slate-50/80 border border-slate-200/70">
                  <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em]">Area</p>
                  <p class="text-sm font-semibold text-slate-900 mt-1 break-words">{{ complaint.location.area }}</p>
                </div>
              </div>
            </div>
          </section>

          <!-- Internal Notes Workspace -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
            <div class="px-5 py-4 border-b border-amber-100/80 flex flex-wrap justify-between items-center gap-2 bg-amber-50/40">
              <div class="flex items-center gap-2.5 min-w-0">
                <span class="w-8 h-8 rounded-lg bg-amber-100/80 text-amber-600 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0">
                  <Lock class="w-4 h-4" aria-hidden="true" />
                </span>
                <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Internal Officer Notes</h2>
              </div>
              <span class="text-[11px] font-semibold text-amber-800/80">Private — never shown to citizen or worker</span>
            </div>

            <div class="p-4 sm:p-5">
              <div class="mb-5">
                <textarea
                  v-model="newNote"
                  rows="3"
                  placeholder="Add an internal note or observation..."
                  aria-label="Internal officer note"
                  class="w-full p-3.5 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
                ></textarea>
                <div class="flex justify-end mt-2.5">
                  <button
                    type="button"
                    @click="addNote"
                    :disabled="isSavingNote || !newNote.trim()"
                    class="w-full sm:w-auto min-h-[40px] px-5 py-2 bg-[#2563EB] text-white text-sm font-bold rounded-xl hover:bg-[#1E40AF] active:scale-[0.98] transition-all shadow-sm disabled:opacity-50 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                  >
                    {{ isSavingNote ? 'Saving…' : 'Save Note' }}
                  </button>
                </div>
              </div>

              <div class="space-y-3">
                <div
                  v-for="note in internalNotes"
                  :key="note.id"
                  class="p-3.5 bg-slate-50/80 border border-slate-200/70 rounded-xl group hover:border-slate-300/80 transition-colors"
                >
                  <div class="flex justify-between items-center gap-2 mb-1.5">
                    <span class="text-xs font-bold text-slate-900 truncate">{{ note.author }}</span>
                    <div class="flex items-center gap-2 shrink-0">
                      <span class="text-[11px] text-slate-500 font-medium tabular-nums">{{ note.timestamp }}</span>
                      <button
                        type="button"
                        @click="deleteNote(note.id)"
                        class="sm:opacity-0 sm:group-hover:opacity-100 focus:opacity-100 transition-opacity text-slate-400 hover:text-red-600 p-1 rounded-lg hover:bg-red-50"
                        title="Delete note"
                        aria-label="Delete note"
                      >
                        <X class="w-3.5 h-3.5" aria-hidden="true" />
                      </button>
                    </div>
                  </div>
                  <p class="text-sm text-slate-700 leading-relaxed whitespace-pre-line break-words">{{ note.text }}</p>
                </div>
                <p v-if="internalNotes.length === 0" class="text-sm text-slate-400 py-1">No notes yet.</p>
              </div>
            </div>
          </section>

          <!-- Assigned Worker & Resolution -->
          <section
            v-if="complaint.worker"
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0"
          >
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-teal-50 text-teal-600 ring-1 ring-inset ring-teal-600/15 flex items-center justify-center shrink-0">
                <UserCheck class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Assignment &amp; Resolution</h2>
            </div>

            <div class="p-4 sm:p-5 grid grid-cols-1 md:grid-cols-2 gap-5">
              <div>
                <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-1">Assigned Field Worker</p>
                <p class="font-bold text-slate-900 text-sm sm:text-base break-words">{{ complaint.worker }}</p>
              </div>

              <div
                v-if="complaint.resolution"
                class="border-t md:border-t-0 md:border-l border-slate-100 pt-4 md:pt-0 md:pl-5 space-y-1.5"
              >
                <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-2">Resolution Details</p>
                <p class="text-sm text-slate-800"><span class="font-semibold text-slate-600">Resolved On:</span> <span class="tabular-nums">{{ complaint.resolution.date }}</span></p>
                <p class="text-sm text-slate-800"><span class="font-semibold text-slate-600">Time Taken:</span> <span class="tabular-nums">{{ complaint.resolution.timeTaken }}</span></p>
                <p v-if="complaint.resolution.notes" class="text-xs font-semibold text-slate-600 pt-2">Officer Remarks:</p>
                <p v-if="complaint.resolution.notes" class="text-sm text-slate-600 italic leading-relaxed break-words">"{{ complaint.resolution.notes }}"</p>
              </div>
            </div>
          </section>

          <!-- Related Complaints Table -->
          <section
            v-if="complaint.relatedComplaints.length"
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0"
          >
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-indigo-50 text-indigo-600 ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
                <Layers class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Recent Related Complaints (Same Area)</h2>
            </div>

            <!-- Desktop & Tablet Table -->
            <div class="hidden sm:block overflow-x-auto">
              <table class="w-full text-left text-sm whitespace-nowrap border-collapse">
                <thead class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 font-semibold uppercase text-[11px] tracking-[0.06em]">
                  <tr>
                    <th scope="col" class="px-5 py-3">ID</th>
                    <th scope="col" class="px-5 py-3">Category</th>
                    <th scope="col" class="px-5 py-3">Status</th>
                    <th scope="col" class="px-5 py-3">Date</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 bg-white">
                  <tr v-for="rel in complaint.relatedComplaints" :key="rel.id" class="hover:bg-slate-50/80 transition-colors">
                    <td class="px-5 py-3.5">
                      <span class="inline-flex px-2 py-0.5 rounded-md bg-slate-100 font-mono text-xs font-semibold text-slate-800">{{ rel.id }}</span>
                    </td>
                    <td class="px-5 py-3.5 text-slate-700 font-medium">{{ rel.category }}</td>
                    <td class="px-5 py-3.5">
                      <span :class="`px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset ${statusBadge(rel.status)}`">{{ rel.status }}</span>
                    </td>
                    <td class="px-5 py-3.5 text-slate-500 tabular-nums">{{ rel.date }}</td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Mobile Cards -->
            <div class="sm:hidden divide-y divide-slate-100">
              <div v-for="rel in complaint.relatedComplaints" :key="rel.id" class="p-4 space-y-2">
                <div class="flex items-center justify-between gap-2">
                  <span class="inline-flex px-2 py-0.5 rounded-md bg-slate-100 font-mono text-xs font-semibold text-slate-800">{{ rel.id }}</span>
                  <span :class="`px-2.5 py-0.5 rounded-full text-[10px] font-bold ring-1 ring-inset ${statusBadge(rel.status)}`">{{ rel.status }}</span>
                </div>
                <p class="text-sm font-semibold text-slate-800">{{ rel.category }}</p>
                <p class="text-xs text-slate-500 tabular-nums">{{ rel.date }}</p>
              </div>
            </div>
          </section>

        </div>

        <!-- Right Column: Sidebar Actions & Context -->
        <aside class="lg:col-span-4 space-y-5 sm:space-y-6 min-w-0 lg:sticky lg:top-6">

          <!-- Quick Actions Panel -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_12px_28px_-20px_rgba(15,23,42,0.14)] overflow-hidden">
            <div class="h-1 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
            <div class="px-5 py-3.5 bg-blue-50/40 border-b border-blue-100/70">
              <h2 class="text-sm sm:text-base font-bold text-[#1E40AF] tracking-tight">Officer Actions</h2>
            </div>
            <div class="p-2.5 space-y-1">
              <button
                v-if="!complaint.worker && !['Resolved', 'Closed'].includes(complaint.status)"
                type="button"
                @click="openModal('assign')"
                class="w-full min-h-[42px] px-3.5 py-2.5 flex items-center gap-3 text-sm font-semibold text-slate-700 hover:bg-purple-50/70 hover:text-purple-800 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <UserPlus class="w-4 h-4 text-purple-600 shrink-0" aria-hidden="true" />
                <span>Assign Worker</span>
              </button>
              <button
                v-if="!['Resolved', 'Closed'].includes(complaint.status)"
                type="button"
                @click="openModal('status')"
                class="w-full min-h-[42px] px-3.5 py-2.5 flex items-center gap-3 text-sm font-semibold text-slate-700 hover:bg-blue-50/70 hover:text-[#1E40AF] rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <Activity class="w-4 h-4 text-blue-600 shrink-0" aria-hidden="true" />
                <span>Update Status</span>
              </button>
              <button
                v-if="!['Resolved', 'Closed'].includes(complaint.status)"
                type="button"
                @click="openModal('priority')"
                class="w-full min-h-[42px] px-3.5 py-2.5 flex items-center gap-3 text-sm font-semibold text-slate-700 hover:bg-amber-50/70 hover:text-amber-800 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <Flag class="w-4 h-4 text-amber-600 shrink-0" aria-hidden="true" />
                <span>Change Priority</span>
              </button>
              <div v-if="complaint.status === 'Assigned' && !complaint.worker" class="h-px bg-slate-100 my-1.5 mx-3"></div>
              <button
                v-if="complaint.status === 'Assigned' && !complaint.worker"
                type="button"
                @click="openModal('return')"
                class="w-full min-h-[42px] px-3.5 py-2.5 flex items-center gap-3 text-sm font-semibold text-amber-700 hover:bg-amber-50 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400/50"
              >
                <Undo2 class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Send Back to Admin</span>
              </button>
            </div>
          </section>

          <!-- Citizen Context Card -->
          <section
            v-if="complaint.citizenDetails"
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden"
          >
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0">
                <User class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Citizen Details</h2>
            </div>

            <div class="p-5">
              <p class="font-bold text-slate-900 text-base mb-4 break-words">{{ complaint.citizenDetails.name }}</p>
              <div class="space-y-3 text-sm">
                <div class="flex justify-between gap-2 border-b border-slate-100 pb-2.5">
                  <span class="text-slate-500 shrink-0">Phone</span>
                  <span class="font-medium text-slate-900 tabular-nums text-right">{{ complaint.citizenDetails.phone || '—' }}</span>
                </div>
                <div class="flex justify-between gap-2 border-b border-slate-100 pb-2.5">
                  <span class="text-slate-500 shrink-0">Email</span>
                  <span class="font-medium text-slate-900 truncate max-w-[180px] text-right">{{ complaint.citizenDetails.email || '—' }}</span>
                </div>
                <div class="flex justify-between gap-2 border-b border-slate-100 pb-2.5">
                  <span class="text-slate-500 shrink-0">Registered</span>
                  <span class="font-medium text-slate-900 tabular-nums text-right">{{ complaint.citizenDetails.registered }}</span>
                </div>
                <div class="flex justify-between gap-2 pt-0.5">
                  <span class="text-slate-500 shrink-0">Prior Complaints</span>
                  <span class="font-bold text-[#2563EB] tabular-nums">{{ complaint.citizenDetails.prevComplaints }} Reports</span>
                </div>
              </div>
            </div>
          </section>

          <!-- History / Timeline -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden">
            <div class="px-5 py-4 border-b border-slate-100 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0">
                <History class="w-4 h-4" aria-hidden="true" />
              </span>
              <h2 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight">Complete History</h2>
            </div>

            <div class="p-5">
              <div v-if="complaint.history.length" class="relative pl-5 border-l-2 border-slate-100 space-y-5">
                <div v-for="(hist, idx) in complaint.history" :key="idx" class="relative">
                  <div
                    class="absolute -left-[25px] top-1 w-2.5 h-2.5 rounded-full ring-4 ring-white shadow-sm"
                    :class="idx === 0 ? 'bg-[#2563EB]' : 'bg-slate-300'"
                    aria-hidden="true"
                  ></div>
                  <p class="text-sm font-bold text-slate-900 leading-snug">{{ hist.action }}</p>
                  <p class="text-[11px] text-slate-500 mt-0.5 font-medium tabular-nums">
                    {{ hist.date }} • {{ hist.time }}
                  </p>
                  <p v-if="hist.detail" class="text-xs text-slate-600 mt-2 bg-slate-50/90 p-2.5 rounded-lg border border-slate-200/70 leading-relaxed break-words">
                    {{ hist.detail }}
                  </p>
                </div>
              </div>
              <p v-else class="text-sm text-slate-400">No history yet.</p>
            </div>
          </section>

        </aside>
      </div>
    </template>

    <!-- Modals (Teleported) -->
    <Teleport to="body">

      <!-- Image Viewer Modal -->
      <div
        v-if="previewImage"
        role="dialog"
        aria-modal="true"
        aria-label="Evidence image preview"
        class="fixed inset-0 z-50 bg-slate-950/90 backdrop-blur-sm flex items-center justify-center p-4 animate-fade-in"
        @click.self="previewImage = null"
      >
        <button
          type="button"
          @click="previewImage = null"
          aria-label="Close image preview"
          class="absolute top-4 right-4 sm:top-6 sm:right-6 w-10 h-10 rounded-full bg-white/10 hover:bg-white/20 text-white flex items-center justify-center transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/60"
        >
          <X class="w-6 h-6" aria-hidden="true" />
        </button>
        <img :src="previewImage" alt="Complaint Evidence Preview" class="max-w-full max-h-[88vh] object-contain rounded-xl shadow-2xl" />
      </div>

      <!-- Update Status Modal -->
      <div
        v-if="activeModal === 'status'"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Update Status" class="bg-white rounded-2xl w-full max-w-sm shadow-2xl border border-slate-200/80 overflow-hidden">
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Update Status</h3>
            <button type="button" @click="closeModal" aria-label="Close modal" class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>
          <div class="p-5 space-y-4">
            <div>
              <label for="status-select" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">New Status</label>
              <div class="relative">
                <select
                  id="status-select"
                  v-model="statusForm.status"
                  class="w-full h-10 pl-3.5 pr-9 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] text-slate-900 text-sm font-medium rounded-xl appearance-none cursor-pointer focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                >
                  <option value="Assigned">Assigned</option>
                  <option value="In Progress">In Progress</option>
                </select>
                <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              </div>
              <p class="text-xs text-slate-400 mt-1.5">Resolved is set by the field worker; Closed is set by admin.</p>
            </div>
            <div>
              <label for="status-remark" class="block text-xs font-bold text-slate-500 uppercase tracking-[0.06em] mb-1.5">Officer Remarks</label>
              <textarea
                id="status-remark"
                v-model="statusForm.remark"
                rows="3"
                placeholder="Explain the reason for this status change..."
                class="w-full p-3 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
              ></textarea>
            </div>
          </div>
          <p v-if="modalError" class="text-red-600 text-xs font-medium px-5 pb-3">{{ modalError }}</p>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex justify-end gap-2.5">
            <button type="button" @click="closeModal" class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 hover:bg-slate-200/70 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="saveStatus" :disabled="isSaving" class="min-h-[40px] px-4 py-2 text-sm font-bold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl shadow-sm transition-colors disabled:opacity-50">Update Status</button>
          </div>
        </div>
      </div>

      <!-- Priority Modal -->
      <div
        v-if="activeModal === 'priority'"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Change Priority" class="bg-white rounded-2xl w-full max-w-sm shadow-2xl border border-slate-200/80 overflow-hidden">
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Change Priority</h3>
            <button type="button" @click="closeModal" aria-label="Close modal" class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>
          <div class="p-5 space-y-2.5">
            <label
              v-for="pri in ['Emergency', 'High', 'Medium', 'Low']"
              :key="pri"
              class="flex items-center gap-3 p-3 border rounded-xl cursor-pointer transition-all"
              :class="priorityForm === pri ? 'border-[#2563EB] bg-blue-50/40 ring-1 ring-[#2563EB]/20' : 'border-slate-200/80 hover:bg-slate-50'"
            >
              <input type="radio" :value="pri" v-model="priorityForm" class="w-4 h-4 text-[#2563EB] focus:ring-[#2563EB] border-slate-300" />
              <span class="text-sm font-bold flex-1" :class="priorityTextColor(pri)">{{ pri }}</span>
              <span v-if="priorityForm === pri" class="text-[10px] text-[#2563EB] uppercase font-bold tracking-wider">Selected</span>
            </label>
          </div>
          <p v-if="modalError" class="text-red-600 text-xs font-medium px-5 pb-3">{{ modalError }}</p>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex justify-end gap-2.5">
            <button type="button" @click="closeModal" class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 hover:bg-slate-200/70 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="savePriority" :disabled="isSaving" class="min-h-[40px] px-4 py-2 text-sm font-bold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl shadow-sm transition-colors disabled:opacity-50">Save Priority</button>
          </div>
        </div>
      </div>

      <!-- Assign Worker Modal -->
      <div
        v-if="activeModal === 'assign'"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/55 backdrop-blur-[2px] animate-fade-in"
        @click.self="closeModal"
      >
        <div role="dialog" aria-modal="true" aria-label="Assign Field Worker" class="bg-white rounded-2xl w-full max-w-2xl shadow-2xl border border-slate-200/80 overflow-hidden flex flex-col max-h-[85vh]">
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center shrink-0">
            <div>
              <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Assign Field Worker</h3>
              <p class="text-xs text-slate-500 mt-0.5">Workers in your department.</p>
            </div>
            <button type="button" @click="closeModal" aria-label="Close modal" class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <div class="p-4 bg-slate-50/80 border-b border-slate-100 shrink-0">
            <div class="relative">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="workerSearch"
                type="text"
                placeholder="Search name..."
                aria-label="Search workers"
                class="w-full h-10 pl-10 pr-4 bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
              />
            </div>
          </div>

          <div class="flex-1 overflow-y-auto p-3 sm:p-4">
            <p v-if="workersLoading" class="text-sm text-slate-400 text-center py-8">Loading workers…</p>
            <p v-else-if="filteredWorkers.length === 0" class="text-sm text-slate-400 text-center py-8">No workers found.</p>
            <table v-else class="w-full text-left text-sm whitespace-nowrap border-collapse">
              <thead class="text-slate-400 text-[11px] font-semibold uppercase tracking-[0.06em] bg-white sticky top-0">
                <tr>
                  <th scope="col" class="px-3 sm:px-4 py-2.5">Worker</th>
                  <th scope="col" class="px-3 sm:px-4 py-2.5">Current Tasks</th>
                  <th scope="col" class="px-3 sm:px-4 py-2.5 text-right">Action</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr v-for="worker in filteredWorkers" :key="worker.id" class="hover:bg-slate-50/80 transition-colors">
                  <td class="px-3 sm:px-4 py-3">
                    <p class="font-bold text-slate-900 leading-none">{{ worker.name }}</p>
                  </td>
                  <td class="px-3 sm:px-4 py-3">
                    <span
                      class="px-2.5 py-1 rounded-full text-xs font-bold ring-1 ring-inset tabular-nums"
                      :class="worker.activeTasks > 3 ? 'bg-amber-50 text-amber-700 ring-amber-600/20' : 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'"
                    >
                      {{ worker.activeTasks }} Active
                    </span>
                  </td>
                  <td class="px-3 sm:px-4 py-3 text-right">
                    <button
                      type="button"
                      @click="assignWorker(worker.id)"
                      :disabled="isSaving"
                      class="min-h-[34px] px-3.5 py-1.5 bg-blue-50 text-[#2563EB] hover:bg-[#2563EB] hover:text-white text-xs font-bold rounded-lg ring-1 ring-inset ring-blue-600/15 hover:ring-[#2563EB] transition-colors disabled:opacity-50"
                    >
                      Assign
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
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
        <div role="dialog" aria-modal="true" aria-label="Send Back to Admin" class="bg-white rounded-2xl w-full max-w-md shadow-2xl border border-slate-200/80 overflow-hidden">
          <div class="px-5 py-4 border-b border-slate-100 flex justify-between items-center">
            <h3 class="font-extrabold text-base sm:text-lg text-slate-900 tracking-tight">Send Back to Admin</h3>
            <button type="button" @click="closeModal" aria-label="Close modal" class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors">
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>
          <div class="p-5 space-y-4">
            <p class="text-sm text-slate-600 leading-relaxed">This unassigns the complaint from you and returns it to the admin queue for re-review.</p>
            <textarea
              v-model="returnRemark"
              rows="3"
              placeholder="Explain why this is being sent back (required)..."
              aria-label="Reason for sending back"
              class="w-full p-3 bg-slate-50/90 focus:bg-white border border-slate-200/90 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all resize-y"
            ></textarea>
          </div>
          <p v-if="modalError" class="text-red-600 text-xs font-medium px-5 pb-3">{{ modalError }}</p>
          <div class="px-5 py-4 bg-slate-50/80 border-t border-slate-100 flex justify-end gap-2.5">
            <button type="button" @click="closeModal" class="min-h-[40px] px-4 py-2 text-sm font-semibold text-slate-600 hover:bg-slate-200/70 rounded-xl transition-colors">Cancel</button>
            <button type="button" @click="returnToAdmin" :disabled="!returnRemark.trim() || isSaving" class="min-h-[40px] px-4 py-2 text-sm font-bold text-white bg-amber-600 hover:bg-amber-700 rounded-xl shadow-sm transition-colors disabled:opacity-50">Send Back</button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import {
  Clock, Calendar, AlertCircle, Flag, FileText, Image, Eye,
  MapPin, Lock, UserCheck, Layers, UserPlus, Activity,
  User, History, X, Search, Undo2,
  ChevronRight, ChevronDown, Loader2, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api/officer'
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } })

const route = useRoute()
const router = useRouter()

// Complaint state
const complaint = ref({
  id: '', title: '', status: '', priority: '', description: '', images: [],
  location: { address: '', ward: '', area: '' }, worker: null, resolution: null,
  history: [], relatedComplaints: [], citizenDetails: null, complaintAge: 0,
  targetDate: '', daysRemaining: 0,
})
const isLoading = ref(true)
const loadError = ref('')

const fetchComplaint = async () => {
  isLoading.value = true
  loadError.value = ''
  try {
    let id = route.params.id
    if (!id) {
      const { data: listData } = await axios.get(`${API_BASE}/complaints`, { ...authHeaders(), params: { status: 'All' } })
      const openRows = (listData.complaints || []).filter(c => c.status === 'Assigned' || c.status === 'In Progress')
      const target = openRows[openRows.length - 1]
      if (!target) {
        loadError.value = 'You have no complaints to show yet.'
        isLoading.value = false
        return
      }
      id = target.rawId
      await router.replace(`/officer/complaintdetails/${id}`)
    }
    const { data } = await axios.get(`${API_BASE}/complaints/${id}`, authHeaders())
    complaint.value = data.complaint
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load this complaint.'
  } finally {
    isLoading.value = false
  }
}

// Modals State
const previewImage = ref(null)
const activeModal = ref(null)
const modalError = ref('')
const isSaving = ref(false)
const openImage = (url) => { previewImage.value = url }
const openModal = (type) => {
  activeModal.value = type
  modalError.value = ''
  if (type === 'status') { statusForm.status = complaint.value.status === 'Assigned' ? 'In Progress' : complaint.value.status; statusForm.remark = '' }
  if (type === 'priority') priorityForm.value = complaint.value.priority
  if (type === 'return') returnRemark.value = ''
  if (type === 'assign') { workerSearch.value = ''; fetchWorkers() }
}
const closeModal = () => { activeModal.value = null }

const statusForm = reactive({ status: 'In Progress', remark: '' })
const priorityForm = ref('Medium')
const returnRemark = ref('')

const saveStatus = async () => {
  isSaving.value = true
  modalError.value = ''
  try {
    await axios.patch(`${API_BASE}/complaints/${route.params.id}/status`,
      { status: statusForm.status, remark: statusForm.remark }, authHeaders())
    closeModal()
    await fetchComplaint()
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to update status.'
  } finally {
    isSaving.value = false
  }
}

const savePriority = async () => {
  isSaving.value = true
  modalError.value = ''
  try {
    await axios.patch(`${API_BASE}/complaints/${route.params.id}/priority`,
      { priority: priorityForm.value }, authHeaders())
    closeModal()
    await fetchComplaint()
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to update priority.'
  } finally {
    isSaving.value = false
  }
}

const returnToAdmin = async () => {
  if (!returnRemark.value.trim()) return
  isSaving.value = true
  modalError.value = ''
  try {
    await axios.patch(`${API_BASE}/complaints/${route.params.id}/return-to-admin`,
      { remark: returnRemark.value }, authHeaders())
    router.push('/officer/complaints')
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to send complaint back.'
    isSaving.value = false
  }
}

// Workers (Assign modal)
const workers = ref([])
const workersLoading = ref(false)
const workerSearch = ref('')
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
const assignWorker = async (workerId) => {
  isSaving.value = true
  modalError.value = ''
  try {
    await axios.patch(`${API_BASE}/complaints/${route.params.id}/assign-worker`,
      { worker_id: workerId }, authHeaders())
    closeModal()
    await fetchComplaint()
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to assign worker.'
  } finally {
    isSaving.value = false
  }
}

// Internal officer notes — persisted via /complaints/<id>/notes
const newNote = ref('')
const internalNotes = computed(() => complaint.value.officerNotes || [])
const isSavingNote = ref(false)
const addNote = async () => {
  if (!newNote.value.trim() || isSavingNote.value) return
  isSavingNote.value = true
  try {
    const { data } = await axios.post(`${API_BASE}/complaints/${route.params.id}/notes`,
      { text: newNote.value.trim() }, authHeaders())
    complaint.value.officerNotes = [data.note, ...(complaint.value.officerNotes || [])]
    newNote.value = ''
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to save note.'
  } finally {
    isSavingNote.value = false
  }
}
const deleteNote = async (noteId) => {
  try {
    await axios.delete(`${API_BASE}/complaints/${route.params.id}/notes/${noteId}`, authHeaders())
    complaint.value.officerNotes = (complaint.value.officerNotes || []).filter(n => n.id !== noteId)
  } catch (err) {
    modalError.value = err.response?.data?.message || 'Failed to delete note.'
  }
}

// Helper methods
const statusBadge = (status) => {
  const map = {
    'Assigned': 'bg-purple-50 text-purple-700 ring-purple-600/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20',
    'Resolved': 'bg-emerald-50 text-emerald-700 ring-emerald-600/20',
    'Closed': 'bg-slate-100 text-slate-600 ring-slate-500/20',
    'Under Review': 'bg-blue-50 text-blue-700 ring-blue-600/20',
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

const priorityTextColor = (priority) => {
  const map = {
    'Emergency': 'text-red-600',
    'High': 'text-orange-600',
    'Medium': 'text-blue-600',
    'Low': 'text-slate-600'
  }
  return map[priority] || 'text-slate-600'
}

const priorityIconBg = (priority) => {
  const map = {
    'Emergency': 'bg-red-50 text-red-600 ring-red-600/15',
    'High': 'bg-orange-50 text-orange-600 ring-orange-600/15',
    'Medium': 'bg-blue-50 text-blue-600 ring-blue-600/15',
    'Low': 'bg-slate-100 text-slate-600 ring-slate-500/15'
  }
  return map[priority] || 'bg-slate-100 text-slate-600 ring-slate-500/15'
}

const handleKeydown = (event) => {
  if (event.key === 'Escape') {
    if (previewImage.value) previewImage.value = null
    else if (activeModal.value) closeModal()
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
  fetchComplaint()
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
  .stats-grid {
    grid-template-columns: minmax(0, 1fr);
  }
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