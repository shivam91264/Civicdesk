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
          <router-link
            to="/worker/tasks"
            class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            Assigned Tasks
          </router-link>
          <template v-if="route.params.id">
            <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
            <router-link
              :to="`/worker/task/${complaint.raw_id}`"
              class="hover:text-[#2563EB] transition-colors rounded focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              Task Details
            </router-link>
          </template>
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold" aria-current="page">Update Progress</span>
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
              Update Complaint
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Update task status, upload evidence, and add work notes.
            </p>
          </div>
        </div>
      </div>

      <a
        v-if="complaint.officer_phone"
        :href="`tel:${complaint.officer_phone}`"
        class="w-full sm:w-auto min-h-[42px] px-4 py-2 bg-white hover:bg-blue-50/60 active:scale-[0.98] border border-slate-200/90 hover:border-blue-200 text-slate-700 hover:text-[#1E40AF] text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
      >
        <Phone class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
        <span>Contact Officer</span>
      </a>
    </header>

    <!-- No task selected: pick one -->
    <ComplaintPicker
      v-if="!route.params.id"
      title="Select a Task to Update"
      subtitle="Choose one of your ongoing tasks"
      actionLabel="Update"
      empty-message="You have no ongoing tasks to update right now."
      fetch-url="/worker/tasks"
      data-key="tasks"
      :show-submit-cta="false"
      @select="goToUpdate"
    />

    <template v-else>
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
        <p class="text-sm font-medium text-slate-500">Loading task…</p>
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
          @click="loadTask"
          class="mt-1 min-h-[40px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-xl bg-white hover:bg-red-50 text-red-700 border border-red-200 text-xs sm:text-sm font-bold shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/50"
        >
          <RefreshCw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
          <span>Retry</span>
        </button>
      </div>

      <template v-else>
        <!-- Summary Card -->
        <section
          aria-label="Task Summary"
          class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden min-w-0"
        >
          <div class="h-[3px] w-full" :class="priorityAccent(complaint.priority)" aria-hidden="true"></div>

          <div class="p-4 sm:p-6 min-w-0">
            <div class="flex flex-col md:flex-row md:items-start justify-between gap-4 min-w-0">
              <div class="flex-1 min-w-0">
                <div class="flex flex-wrap items-center gap-1.5 sm:gap-2 mb-2.5">
                  <span class="inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-bold uppercase tracking-wider bg-slate-100/90 text-slate-700 ring-1 ring-inset ring-slate-200/80 font-mono tabular-nums">
                    {{ complaint.id }}
                  </span>
                  <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] sm:text-[11px] font-bold uppercase tracking-wider ring-1 ring-inset ${priorityBadge(complaint.priority)}`">
                    {{ complaint.priority }} Priority
                  </span>
                  <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] sm:text-[11px] font-bold uppercase tracking-wider ring-1 ring-inset ${statusBadge(complaint.status)}`">
                    {{ complaint.status }}
                  </span>
                </div>

                <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-snug break-words mb-3">
                  {{ complaint.title }}
                </h2>

                <div class="flex flex-wrap items-center gap-x-4 gap-y-2 text-xs sm:text-sm text-slate-600 font-medium">
                  <span class="inline-flex items-center gap-1.5 min-w-0">
                    <ClipboardList class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="wrap-anywhere">{{ complaint.category }}</span>
                  </span>
                  <span class="inline-flex items-center gap-1.5 min-w-0">
                    <MapPin class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="wrap-anywhere">{{ complaint.area }}</span>
                  </span>
                  <span class="inline-flex items-center gap-1.5 min-w-0">
                    <User class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="wrap-anywhere">Officer: {{ complaint.officer || 'Unassigned' }}</span>
                  </span>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- Already completed notice -->
        <section
          v-if="isFinal"
          class="bg-emerald-50/85 border border-emerald-200/80 rounded-2xl p-6 sm:p-8 text-center shadow-sm flex flex-col items-center"
        >
          <div class="w-14 h-14 rounded-2xl bg-white text-emerald-500 ring-1 ring-inset ring-emerald-200/80 flex items-center justify-center mb-4 shadow-sm">
            <CheckCircle class="w-7 h-7" aria-hidden="true" />
          </div>
          <h3 class="text-base sm:text-lg font-extrabold text-emerald-900 tracking-tight mb-1 break-words">
            This task is already {{ complaint.status }}
          </h3>
          <p class="text-sm text-emerald-700 mb-5 max-w-md break-words">
            No further updates can be made to a completed task.
          </p>
          <router-link
            :to="`/worker/task/${complaint.raw_id}`"
            class="w-full sm:w-auto min-h-[42px] inline-flex items-center justify-center gap-1.5 px-5 py-2.5 bg-white hover:bg-emerald-100/70 border border-emerald-200 text-emerald-800 text-sm font-bold rounded-xl shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
          >
            <span>View Task Details</span>
            <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
          </router-link>
        </section>

        <!-- Main Layout Grid -->
        <div v-else class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

          <!-- Left Column: Work Execution Form (8 cols) -->
          <div class="xl:col-span-8 flex flex-col gap-5 sm:gap-6 min-w-0">

            <!-- Status Controls -->
            <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
              <div class="px-4 sm:px-5 py-4 border-b border-slate-100 bg-slate-50/60">
                <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight">
                  <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                    <Activity class="w-4 h-4" />
                  </span>
                  <span>Update Status</span>
                </h3>
              </div>

              <div class="p-4 sm:p-6 space-y-6">
                <!-- Stage Tracker (centered rail, zero scroll on 320px+) -->
                <div class="w-full pt-1">
                  <div class="relative">
                    <div
                      class="absolute top-3.5 sm:top-4 -translate-y-1/2 left-[12.5%] right-[12.5%] h-1 bg-slate-100 rounded-full overflow-hidden z-0"
                      aria-hidden="true"
                    >
                      <div
                        class="h-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] rounded-full transition-all duration-500 motion-reduce:transition-none"
                        :style="{ width: `${stagePercentage}%` }"
                      ></div>
                    </div>

                    <ol aria-label="Task Progress" class="relative z-10 grid grid-cols-4 gap-1 sm:gap-2">
                      <li
                        v-for="(stage, idx) in stages"
                        :key="stage"
                        :aria-current="currentStageIndex === idx ? 'step' : undefined"
                        class="flex flex-col items-center gap-2 min-w-0"
                      >
                        <div
                          class="w-7 h-7 sm:w-8 sm:h-8 rounded-full flex items-center justify-center font-bold text-xs sm:text-sm border-2 transition-all duration-300 shrink-0"
                          :class="[
                            currentStageIndex > idx
                              ? 'bg-[#2563EB] border-[#2563EB] text-white shadow-sm'
                              : currentStageIndex === idx
                                ? 'bg-[#2563EB] border-[#2563EB] text-white ring-4 ring-blue-100 shadow-sm'
                                : 'bg-white border-slate-200 text-slate-400'
                          ]"
                        >
                          <CheckCircle v-if="currentStageIndex > idx" class="w-3.5 h-3.5 sm:w-4 sm:h-4" aria-hidden="true" />
                          <span v-else class="tabular-nums">{{ idx + 1 }}</span>
                        </div>
                        <span
                          class="text-[9px] min-[380px]:text-[10px] sm:text-[11px] font-bold uppercase tracking-[0.04em] text-center leading-tight break-words px-0.5"
                          :class="currentStageIndex >= idx ? 'text-slate-900' : 'text-slate-400'"
                        >
                          {{ stage }}
                        </span>
                      </li>
                    </ol>
                  </div>
                </div>

                <!-- Status Select -->
                <div class="pt-5 border-t border-slate-100">
                  <label for="task-status-select" class="block text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-2">
                    Set New Status
                  </label>
                  <div class="relative">
                    <select
                      id="task-status-select"
                      v-model="form.status"
                      class="w-full h-11 pl-3.5 pr-10 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] text-slate-900 text-sm font-semibold rounded-xl appearance-none cursor-pointer shadow-sm focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 transition-all"
                    >
                      <option v-for="opt in statusOptions" :key="opt" :value="opt">{{ opt }}</option>
                    </select>
                    <ChevronDown class="w-4 h-4 text-slate-400 absolute right-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                  </div>

                  <p
                    v-if="form.status === 'Resolved'"
                    class="mt-3 flex items-start gap-2 px-3 py-2.5 rounded-xl bg-amber-50/90 border border-amber-200/80 text-xs text-amber-800 font-medium leading-relaxed"
                  >
                    <Info class="w-4 h-4 text-amber-500 shrink-0 mt-0.5" aria-hidden="true" />
                    <span>A resolution note is required to mark this task Resolved.</span>
                  </p>
                </div>
              </div>
            </section>

            <!-- Evidence Uploads -->
            <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] overflow-hidden min-w-0">
              <div class="px-4 sm:px-5 py-4 border-b border-slate-100 bg-slate-50/60">
                <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight">
                  <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                    <Camera class="w-4 h-4" />
                  </span>
                  <span>Work Evidence Photos</span>
                </h3>
              </div>

              <div class="p-4 sm:p-6">
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-3.5">
                  <div
                    v-for="(img, idx) in complaint.images"
                    :key="idx"
                    class="aspect-square rounded-xl bg-slate-100 relative overflow-hidden border border-slate-200/90 shadow-sm"
                  >
                    <img
                      :src="imgSrc(img)"
                      :alt="`Work evidence photo ${idx + 1}`"
                      class="w-full h-full object-cover"
                    />
                  </div>

                  <label
                    class="aspect-square rounded-xl border-2 border-dashed border-slate-300/90 hover:border-[#2563EB]/60 bg-slate-50/80 hover:bg-blue-50/50 transition-all flex flex-col items-center justify-center gap-1.5 cursor-pointer group focus-within:ring-2 focus-within:ring-[#2563EB]/40 focus-within:border-[#2563EB]"
                    :class="photoUploading ? 'opacity-70 cursor-not-allowed' : ''"
                  >
                    <span class="w-9 h-9 rounded-xl bg-white ring-1 ring-inset ring-slate-200/80 group-hover:ring-blue-200 group-hover:bg-blue-50 flex items-center justify-center shadow-sm transition-colors">
                      <Loader2 v-if="photoUploading" class="w-4 h-4 text-[#2563EB] animate-spin motion-reduce:animate-none" aria-hidden="true" />
                      <Upload v-else class="w-4 h-4 text-slate-400 group-hover:text-[#2563EB] transition-colors" aria-hidden="true" />
                    </span>
                    <span class="text-[11px] font-bold text-slate-600 group-hover:text-[#1E40AF] uppercase tracking-[0.05em] transition-colors">
                      {{ photoUploading ? 'Uploading…' : 'Upload' }}
                    </span>
                    <input
                      type="file"
                      accept="image/jpeg, image/png, image/jpg"
                      class="sr-only"
                      @change="handlePhotoUpload"
                      :disabled="photoUploading"
                    />
                  </label>
                </div>

                <div
                  v-if="photoError"
                  role="alert"
                  class="mt-3.5 flex items-start gap-2 px-3 py-2.5 rounded-xl bg-red-50/90 border border-red-200/80 text-xs font-medium text-red-700"
                >
                  <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="break-words">{{ photoError }}</span>
                </div>
              </div>
            </section>

            <!-- Work Notes / Resolution Remark -->
            <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-6 min-w-0">
              <div class="flex flex-wrap justify-between items-center gap-2 mb-3.5">
                <h3 id="work-notes-heading" class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 tracking-tight">
                  <span class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                    <FileText class="w-4 h-4" />
                  </span>
                  <span>
                    Work Notes
                    <span :class="form.status === 'Resolved' ? 'text-amber-600' : 'text-slate-400 font-semibold'">
                      {{ form.status === 'Resolved' ? '(required)' : '(optional)' }}
                    </span>
                  </span>
                </h3>
                <span
                  class="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100/90 ring-1 ring-inset ring-slate-200/70 text-[11px] font-bold text-slate-500 tabular-nums shrink-0"
                >
                  {{ form.notes.length }}/500
                </span>
              </div>

              <textarea
                aria-labelledby="work-notes-heading"
                v-model="form.notes"
                maxlength="500"
                rows="4"
                placeholder="Describe the work completed, materials used, or remaining activities..."
                class="w-full p-3.5 sm:p-4 bg-slate-50/90 hover:bg-slate-100/70 focus:bg-white border border-slate-200/90 hover:border-slate-300 focus:border-[#2563EB] rounded-xl text-sm text-slate-800 placeholder:text-slate-400 leading-relaxed focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 resize-none transition-all custom-scrollbar"
              ></textarea>
            </section>

            <!-- Main Action Buttons -->
            <div class="flex flex-col-reverse sm:flex-row sm:items-center sm:justify-end gap-2.5 sm:gap-3 pt-1">
              <router-link
                :to="`/worker/task/${complaint.raw_id}`"
                class="w-full sm:w-auto min-h-[44px] px-6 py-2.5 bg-white hover:bg-slate-50 border border-slate-200/90 hover:border-slate-300 text-slate-700 text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Cancel
              </router-link>
              <button
                type="button"
                @click="openConfirmModal"
                class="w-full sm:w-auto min-h-[44px] px-6 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                <CheckCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Submit Update</span>
              </button>
            </div>

          </div>

          <!-- Right Column: Context & History (4 cols) -->
          <aside class="xl:col-span-4 grid grid-cols-1 md:grid-cols-12 xl:grid-cols-1 gap-5 sm:gap-6 items-start xl:sticky xl:top-6 min-w-0">

            <!-- Progress Timeline -->
            <section class="md:col-span-7 xl:col-span-1 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-5 min-w-0">
              <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-5 tracking-tight">
                <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0" aria-hidden="true">
                  <List class="w-4 h-4" />
                </span>
                <span>Status History</span>
              </h3>

              <p
                v-if="!complaint.history?.length"
                class="text-sm text-slate-500 font-medium bg-slate-50/70 border border-dashed border-slate-200 rounded-xl p-4 text-center"
              >
                No status changes recorded yet.
              </p>

              <ol v-else class="relative ml-1.5 border-l-2 border-slate-200/80 space-y-5">
                <li v-for="(event, idx) in complaint.history" :key="idx" class="relative pl-5 min-w-0">
                  <span
                    aria-hidden="true"
                    class="absolute top-1 -left-[7px] w-3 h-3 rounded-full"
                    :class="idx === 0
                      ? 'bg-[#2563EB] ring-4 ring-blue-100'
                      : 'bg-slate-300 ring-4 ring-white'"
                  ></span>
                  <p class="text-sm font-bold text-slate-900 leading-snug break-words">
                    {{ event.old_status ? `${event.old_status} → ${event.new_status}` : event.new_status }}
                  </p>
                  <time
                    :datetime="event.changed_at"
                    class="block text-[11px] font-medium text-slate-500 mt-0.5 tabular-nums"
                  >
                    {{ formatDate(event.changed_at) }}
                  </time>
                  <p
                    v-if="event.remark"
                    class="text-xs text-slate-600 mt-1.5 italic leading-relaxed bg-slate-50/85 border border-slate-100 rounded-lg px-2.5 py-1.5 break-words"
                  >
                    "{{ event.remark }}"
                  </p>
                </li>
              </ol>
            </section>

            <!-- Quick Actions -->
            <nav aria-label="Quick Actions" class="md:col-span-5 xl:col-span-1 grid grid-cols-2 gap-3">
              <router-link
                :to="`/worker/task/${complaint.raw_id}`"
                class="group p-4 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:bg-blue-50/40 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
                  <FileText class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
                </span>
                <span class="text-xs font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">Task Details</span>
              </router-link>

              <router-link
                to="/worker/tasks"
                class="group p-4 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:bg-blue-50/40 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
                  <ClipboardList class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
                </span>
                <span class="text-xs font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">All Tasks</span>
              </router-link>
            </nav>

          </aside>
        </div>
      </template>
    </template>

    <!-- Confirmation Modal -->
    <Teleport to="body">
      <div
        v-if="showConfirmModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 animate-fade-in-backdrop"
      >
        <div
          class="absolute inset-0 bg-slate-950/55 backdrop-blur-[2px]"
          @click="!isSubmitting && (showConfirmModal = false)"
        ></div>
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="confirm-update-title"
          class="relative bg-white rounded-2xl border border-slate-200/80 max-w-sm w-full shadow-2xl overflow-hidden max-h-[90vh] overflow-y-auto"
        >
          <div class="px-5 py-4 border-b border-slate-100 bg-slate-50/80 flex items-center justify-between gap-3">
            <h3 id="confirm-update-title" class="text-lg font-extrabold text-slate-900 tracking-tight">
              Confirm Update
            </h3>
            <button
              type="button"
              :disabled="isSubmitting"
              @click="showConfirmModal = false"
              aria-label="Close modal"
              class="w-8 h-8 rounded-lg inline-flex items-center justify-center text-slate-400 hover:text-slate-700 hover:bg-slate-200/70 transition-colors disabled:opacity-50 shrink-0"
            >
              <X class="w-5 h-5" aria-hidden="true" />
            </button>
          </div>

          <div class="p-5 sm:p-6">
            <p class="text-sm text-slate-600 leading-relaxed">
              You are about to update the status to
              <strong class="text-slate-900 font-bold">{{ form.status }}</strong>.
            </p>

            <div
              v-if="submitError"
              role="alert"
              class="mt-3.5 flex items-start gap-2 p-3 bg-red-50/90 border border-red-200/80 text-red-700 text-xs sm:text-sm font-medium rounded-xl"
            >
              <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="break-words">{{ submitError }}</span>
            </div>

            <div class="flex flex-col-reverse min-[320px]:flex-row gap-2.5 sm:gap-3 mt-5">
              <button
                type="button"
                @click="showConfirmModal = false"
                class="flex-1 min-h-[42px] py-2.5 px-4 bg-white hover:bg-slate-100 border border-slate-200/90 text-slate-700 text-sm font-bold rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Cancel
              </button>
              <button
                type="button"
                @click="processUpdate"
                :disabled="isSubmitting"
                class="flex-1 min-h-[42px] py-2.5 px-4 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white text-sm font-bold rounded-xl transition-all shadow-sm inline-flex justify-center items-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
              >
                <Loader2 v-if="isSubmitting" class="w-4 h-4 animate-spin motion-reduce:animate-none shrink-0" aria-hidden="true" />
                <span>Confirm</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </Teleport>

    <!-- Success Modal -->
    <Teleport to="body">
      <div
        v-if="showSuccessModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-4 animate-fade-in-backdrop"
      >
        <div class="absolute inset-0 bg-slate-950/55 backdrop-blur-[2px]"></div>
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="success-update-title"
          class="relative bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 max-w-sm w-full text-center shadow-2xl max-h-[90vh] overflow-y-auto"
        >
          <div class="w-16 h-16 bg-emerald-50 text-emerald-500 ring-1 ring-inset ring-emerald-500/20 rounded-2xl flex items-center justify-center mx-auto mb-4 shadow-sm">
            <CheckCircle class="w-8 h-8" aria-hidden="true" />
          </div>
          <h3 id="success-update-title" class="text-xl font-extrabold text-slate-900 tracking-tight mb-2">
            Update Successful
          </h3>
          <p class="text-sm text-slate-600 leading-relaxed mb-6">
            The complaint status has been updated and recorded in the system.
          </p>
          <div class="space-y-2.5">
            <router-link
              :to="`/worker/task/${complaint.raw_id}`"
              class="min-h-[42px] flex items-center justify-center w-full py-2.5 px-4 bg-[#2563EB] hover:bg-[#1E40AF] text-white text-sm font-bold rounded-xl shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
            >
              View Task
            </router-link>
            <router-link
              to="/worker/tasks"
              class="min-h-[42px] flex items-center justify-center w-full py-2.5 px-4 bg-white hover:bg-slate-50 border border-slate-200/90 text-slate-700 text-sm font-bold rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              View Assigned Tasks
            </router-link>
          </div>
        </div>
      </div>
    </Teleport>

  </div>
</template>

<script setup>
import { ref, reactive, computed, watch, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import ComplaintPicker from '@/components/dashboard/ComplaintPicker.vue'
import {
  ClipboardList, CheckCircle, MapPin, User, Activity, FileText, Phone, Camera,
  Upload, List, ChevronRight, ChevronDown, Loader2, AlertCircle, RefreshCw, Info, X
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

defineProps({ id: { type: [String, Number], default: null } })

const route = useRoute()
const router = useRouter()

const loading = ref(true)
const loadError = ref('')
const showConfirmModal = ref(false)
const showSuccessModal = ref(false)
const isSubmitting = ref(false)
const submitError = ref('')
const photoUploading = ref(false)
const photoError = ref('')

const form = reactive({ status: 'In Progress', notes: '' })
const complaint = reactive({})

const isFinal = computed(() => ['Resolved', 'Closed'].includes(complaint.status))

const stages = ['Assigned', 'In Progress', 'Resolved', 'Closed']
const statusOptions = computed(() => ['In Progress', 'Resolved'].filter(s => s !== complaint.status))

const currentStageIndex = computed(() => {
  const map = { 'Assigned': 0, 'In Progress': 1, 'Resolved': 2, 'Closed': 3 }
  return map[complaint.status] ?? 0
})
const stagePercentage = computed(() => (currentStageIndex.value / (stages.length - 1)) * 100)

const priorityBadge = (priority) => {
  const map = {
    'Emergency': 'bg-red-50 text-red-700 ring-red-600/20',
    'High': 'bg-orange-50 text-orange-700 ring-orange-600/20',
    'Medium': 'bg-blue-50 text-blue-700 ring-blue-600/20',
    'Low': 'bg-slate-100 text-slate-600 ring-slate-500/20'
  }
  return map[priority] || 'bg-slate-100 text-slate-600 ring-slate-500/20'
}

const priorityAccent = (priority) => {
  const map = {
    'Emergency': 'bg-gradient-to-r from-red-500 via-red-600 to-rose-500',
    'High': 'bg-gradient-to-r from-orange-400 via-orange-500 to-amber-500',
    'Medium': 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]',
    'Low': 'bg-gradient-to-r from-slate-300 via-slate-400 to-slate-500'
  }
  return map[priority] || 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]'
}

const statusBadge = (status) => {
  const map = {
    'Assigned': 'bg-slate-100 text-slate-700 ring-slate-500/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-amber-600/20',
    'Resolved': 'bg-emerald-50 text-emerald-700 ring-emerald-600/20',
    'Closed': 'bg-slate-200/80 text-slate-700 ring-slate-500/25'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-slate-500/20'
}

const imgSrc = (path) => (path?.startsWith('http') ? path : `${API_BASE}/uploads/${path}`)

function formatDate(iso) {
  if (!iso) return ''
  return new Date(iso).toLocaleString('en-IN', { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}

function handleKeydown(event) {
  if (event.key === 'Escape' && showConfirmModal.value && !isSubmitting.value) {
    showConfirmModal.value = false
  }
}

const openConfirmModal = () => {
  submitError.value = ''
  if (form.status === 'Resolved' && !form.notes.trim()) {
    submitError.value = 'A resolution note is required to mark this task Resolved.'
  }
  showConfirmModal.value = true
}

async function processUpdate() {
  if (form.status === 'Resolved' && !form.notes.trim()) {
    submitError.value = 'A resolution note is required to mark this task Resolved.'
    return
  }
  isSubmitting.value = true
  submitError.value = ''
  try {
    const { data } = await axios.patch(
      `${API_BASE}/worker/tasks/${route.params.id}/status`,
      { status: form.status, notes: form.notes },
      { headers: authHeaders() }
    )
    Object.assign(complaint, data.task)
    showConfirmModal.value = false
    showSuccessModal.value = true
  } catch (error) {
    submitError.value = error.response?.data?.message || 'Unable to update this task. Please try again.'
  } finally {
    isSubmitting.value = false
  }
}

async function handlePhotoUpload(event) {
  const file = event.target.files?.[0]
  if (!file) return
  photoUploading.value = true
  photoError.value = ''
  try {
    const formData = new FormData()
    formData.append('image', file)
    const { data } = await axios.post(`${API_BASE}/worker/tasks/${route.params.id}/photos`, formData, { headers: authHeaders() })
    complaint.images = [...(complaint.images || []), data.image_url]
  } catch (error) {
    photoError.value = error.response?.data?.message || 'Failed to upload photo.'
  } finally {
    photoUploading.value = false
    event.target.value = ''
  }
}

async function loadTask() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/tasks/${route.params.id}`, { headers: authHeaders() })
    Object.assign(complaint, data.task)
    form.status = data.task.status === 'In Progress' ? 'Resolved' : 'In Progress'
  } catch (error) {
    loadError.value = error.response?.data?.message || 'Unable to load this task.'
  } finally {
    loading.value = false
  }
}

const goToUpdate = (rawId) => router.push(`/worker/update/${rawId}`)

watch(() => route.params.id, (id) => {
  if (id) loadTask()
}, { immediate: true })

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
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

.wrap-anywhere {
  overflow-wrap: anywhere;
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

.custom-scrollbar {
  scrollbar-width: thin;
  scrollbar-color: rgba(148, 163, 184, 0.5) transparent;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}

.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: rgba(148, 163, 184, 0.5);
  border-radius: 9999px;
}

.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background-color: rgba(100, 116, 139, 0.7);
}
</style>