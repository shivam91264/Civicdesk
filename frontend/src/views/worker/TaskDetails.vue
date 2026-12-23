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
          <ChevronRight class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
          <span class="text-slate-900 font-semibold font-mono tabular-nums break-all" aria-current="page">
            {{ task.id || '...' }}
          </span>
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
              Task Details
            </h1>
            <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed break-words">
              Review task information and complete assigned work.
            </p>
          </div>
        </div>
      </div>

      <div v-if="task.officer_phone" class="flex shrink-0 w-full sm:w-auto">
        <a
          :href="`tel:${task.officer_phone}`"
          class="w-full sm:w-auto min-h-[42px] px-4 py-2 bg-white hover:bg-blue-50/60 active:scale-[0.98] border border-slate-200/90 hover:border-blue-200 text-slate-700 hover:text-[#1E40AF] text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
        >
          <Phone class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
          <span>Call Officer</span>
        </a>
      </div>
    </header>

    <!-- No task selected: pick one -->
    <ComplaintPicker
      v-if="!route.params.id"
      title="Select a Task"
      subtitle="Choose one of your tasks to view its full details"
      actionLabel="View Details"
      empty-message="You have no assigned tasks yet."
      fetch-url="/worker/tasks?status=all"
      data-key="tasks"
      :show-submit-cta="false"
      @select="goToTask"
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

      <!-- Main Layout Grid -->
      <div v-else class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

        <!-- Left Column: Task Workspace (8 cols) -->
        <div class="xl:col-span-8 flex flex-col gap-5 sm:gap-6 min-w-0">

          <!-- Task Overview Card -->
          <section
            aria-label="Task Overview"
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] overflow-hidden min-w-0"
          >
            <!-- Priority Accent Strip -->
            <div class="h-[3px] w-full" :class="priorityAccent(task.priority)" aria-hidden="true"></div>

            <div class="p-4 sm:p-6 min-w-0">
              <!-- Top Badges, Title & CTA -->
              <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-4 mb-5 sm:mb-6 min-w-0">
                <div class="min-w-0 flex-1">
                  <div class="flex flex-wrap items-center gap-1.5 sm:gap-2 mb-2.5">
                    <span class="inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-bold uppercase tracking-wider bg-slate-100/90 text-slate-700 ring-1 ring-inset ring-slate-200/80 font-mono tabular-nums">
                      {{ task.id }}
                    </span>
                    <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] sm:text-[11px] font-bold uppercase tracking-wider ring-1 ring-inset ${priorityBadge(task.priority)}`">
                      {{ task.priority }} Priority
                    </span>
                    <span :class="`inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] sm:text-[11px] font-bold uppercase tracking-wider ring-1 ring-inset ${statusBadge(task.status)}`">
                      {{ task.status }}
                    </span>
                  </div>
                  <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-[-0.02em] leading-snug break-words">
                    {{ task.title }}
                  </h2>
                </div>

                <div v-if="!['Resolved', 'Closed'].includes(task.status)" class="shrink-0 w-full sm:w-auto">
                  <router-link
                    :to="`/worker/update/${task.raw_id}`"
                    class="w-full sm:w-auto min-h-[42px] px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] text-white text-sm font-bold rounded-xl transition-all shadow-sm inline-flex items-center justify-center gap-2 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50"
                  >
                    <PlayCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
                    <span>Update Task</span>
                  </router-link>
                </div>
              </div>

              <!-- Key Metadata Panel -->
              <dl class="meta-grid grid grid-cols-1 min-[420px]:grid-cols-2 md:grid-cols-3 gap-3.5 sm:gap-4 p-3.5 sm:p-4 rounded-xl bg-slate-50/80 border border-slate-100 mb-6">
                <div class="min-w-0">
                  <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Category</dt>
                  <dd class="text-sm font-semibold text-slate-900 mt-1 flex items-start gap-1.5 min-w-0">
                    <ClipboardList class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                    <span class="break-words">{{ task.category }}</span>
                  </dd>
                </div>
                <div class="min-w-0">
                  <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Location</dt>
                  <dd class="text-sm font-semibold text-slate-900 mt-1 flex items-start gap-1.5 min-w-0">
                    <MapPin class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                    <span class="break-words">{{ [task.ward, task.area].filter(Boolean).join(', ') || '—' }}</span>
                  </dd>
                </div>
                <div class="min-w-0 min-[420px]:col-span-2 md:col-span-1">
                  <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Officer</dt>
                  <dd class="text-sm font-semibold text-slate-900 mt-1 flex items-start gap-1.5 min-w-0">
                    <User class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                    <span class="break-words">{{ task.officer || 'Unassigned' }}</span>
                  </dd>
                </div>
              </dl>

              <!-- Visual Progress Tracker (centered rail, zero scroll on 320px+) -->
              <div class="w-full pt-1">
                <div class="relative">
                  <!-- Rail aligned through the exact vertical center of the stage circles -->
                  <div
                    class="absolute top-3.5 sm:top-4 -translate-y-1/2 left-[12.5%] right-[12.5%] h-1 bg-slate-100 rounded-full overflow-hidden z-0"
                    aria-hidden="true"
                  >
                    <div
                      class="h-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] rounded-full transition-all duration-500 motion-reduce:transition-none"
                      :style="{ width: `${progressPercentage}%` }"
                    ></div>
                  </div>

                  <ol aria-label="Task Progress" class="relative z-10 grid grid-cols-4 gap-1 sm:gap-2">
                    <li
                      v-for="(stage, idx) in progressStages"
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
            </div>
          </section>

          <!-- Complaint Description & Images -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-6 min-w-0">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <FileText class="w-4 h-4" />
              </span>
              <span>Complaint Details</span>
            </h3>

            <p class="text-sm text-slate-700 leading-relaxed bg-slate-50/85 p-4 rounded-xl border border-slate-200/70 whitespace-pre-wrap break-words">
              {{ task.description || 'No description provided.' }}
            </p>

            <template v-if="task.images?.length">
              <h4 class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] mb-3 mt-6">
                Complaint Photos
              </h4>
              <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
                <button
                  v-for="(img, idx) in task.images"
                  :key="idx"
                  type="button"
                  @click="openImagePreview(imgSrc(img))"
                  :aria-label="`Preview complaint photo ${idx + 1}`"
                  class="aspect-square rounded-xl overflow-hidden cursor-pointer group relative border border-slate-200/90 bg-slate-100 shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB] focus-visible:ring-offset-2"
                >
                  <img
                    :src="imgSrc(img)"
                    :alt="`Complaint photo ${idx + 1}`"
                    class="w-full h-full object-cover transition-transform duration-300 group-hover:scale-110 motion-reduce:transition-none motion-reduce:group-hover:scale-100"
                  />
                  <span
                    class="absolute inset-0 bg-slate-900/0 group-hover:bg-slate-900/35 group-focus-visible:bg-slate-900/35 transition-colors flex items-center justify-center"
                    aria-hidden="true"
                  >
                    <span class="w-9 h-9 rounded-full bg-white/90 text-slate-800 shadow-md flex items-center justify-center opacity-0 group-hover:opacity-100 group-focus-visible:opacity-100 scale-90 group-hover:scale-100 transition-all">
                      <ImageIcon class="w-4 h-4" />
                    </span>
                  </span>
                </button>
              </div>
            </template>
          </section>

          <!-- Location Details -->
          <section class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-6 min-w-0">
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
              <span class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <MapPin class="w-4 h-4" />
              </span>
              <span>Location Information</span>
            </h3>

            <dl class="location-grid grid grid-cols-1 min-[360px]:grid-cols-2 gap-3 sm:gap-3.5 text-sm">
              <div class="p-3 sm:p-3.5 rounded-xl bg-slate-50/75 border border-slate-100 min-w-0">
                <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Street</dt>
                <dd class="font-semibold text-slate-900 mt-1 wrap-anywhere">{{ task.street || '—' }}</dd>
              </div>
              <div class="p-3 sm:p-3.5 rounded-xl bg-slate-50/75 border border-slate-100 min-w-0">
                <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Landmark</dt>
                <dd class="font-semibold text-slate-900 mt-1 wrap-anywhere">{{ task.landmark || '—' }}</dd>
              </div>
              <div class="p-3 sm:p-3.5 rounded-xl bg-slate-50/75 border border-slate-100 min-w-0">
                <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">City</dt>
                <dd class="font-semibold text-slate-900 mt-1 wrap-anywhere">{{ task.city || '—' }}</dd>
              </div>
              <div class="p-3 sm:p-3.5 rounded-xl bg-slate-50/75 border border-slate-100 min-w-0">
                <dt class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Ward</dt>
                <dd class="font-semibold text-slate-900 mt-1 wrap-anywhere">{{ task.ward || '—' }}</dd>
              </div>
            </dl>
          </section>

        </div>

        <!-- Right Column: Context & Metadata (4 cols) -->
        <aside class="xl:col-span-4 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-5 sm:gap-6 items-start xl:sticky xl:top-6 min-w-0">

          <!-- Citizen Feedback (only for resolved/closed tasks) -->
          <section
            v-if="['Resolved', 'Closed'].includes(task.status)"
            class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-5 min-w-0"
          >
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-4 tracking-tight">
              <span class="w-8 h-8 rounded-lg bg-amber-50 text-amber-500 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0" aria-hidden="true">
                <Star class="w-4 h-4" />
              </span>
              <span>Citizen Feedback</span>
            </h3>

            <template v-if="task.feedback">
              <!-- Overall rating -->
              <div class="flex flex-wrap items-center justify-between gap-2 bg-amber-50/55 border border-amber-100/90 rounded-xl px-3.5 py-2.5 mb-4">
                <div
                  class="flex items-center gap-1"
                  role="img"
                  :aria-label="`Rated ${task.feedback.rating} out of 5 stars`"
                >
                  <Star
                    v-for="i in 5"
                    :key="i"
                    class="w-4 h-4 sm:w-5 sm:h-5 shrink-0"
                    :class="i <= task.feedback.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-200 fill-slate-200'"
                    aria-hidden="true"
                  />
                </div>
                <span class="inline-flex items-center px-2 py-0.5 rounded-md bg-white ring-1 ring-inset ring-amber-200/80 text-xs font-extrabold text-amber-800 tabular-nums">
                  {{ task.feedback.rating }}/5
                </span>
              </div>

              <!-- Per-service ratings -->
              <div
                v-if="Object.keys(task.feedback.service_ratings || {}).length"
                class="space-y-2.5 mb-4 pt-4 border-t border-slate-100"
              >
                <div
                  v-for="(score, label) in task.feedback.service_ratings"
                  :key="label"
                  class="flex flex-wrap items-center justify-between gap-2 text-xs sm:text-sm"
                >
                  <span class="text-slate-600 font-medium capitalize break-words">{{ label }}</span>
                  <div
                    class="flex items-center gap-0.5 shrink-0"
                    role="img"
                    :aria-label="`${label}: rated ${score} out of 5 stars`"
                  >
                    <Star
                      v-for="i in 5"
                      :key="i"
                      class="w-3.5 h-3.5 shrink-0"
                      :class="i <= score ? 'text-amber-400 fill-amber-400' : 'text-slate-200 fill-slate-200'"
                      aria-hidden="true"
                    />
                  </div>
                </div>
              </div>

              <!-- Highlighted categories -->
              <div
                v-if="task.feedback.categories?.length"
                class="flex flex-wrap gap-1.5 mb-4 pt-4 border-t border-slate-100"
              >
                <span
                  v-for="cat in task.feedback.categories"
                  :key="cat"
                  class="inline-flex items-center px-2.5 py-1 rounded-full text-[11px] font-bold bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15"
                >
                  {{ cat }}
                </span>
              </div>

              <!-- Written comment -->
              <div class="pt-4 border-t border-slate-100">
                <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-2">Comments</p>
                <p
                  v-if="task.feedback.comment"
                  class="text-sm text-slate-700 leading-relaxed bg-slate-50/85 border border-slate-100 border-l-2 border-l-amber-400 rounded-r-xl p-3 whitespace-pre-wrap break-words"
                >
                  {{ task.feedback.comment }}
                </p>
                <p v-else class="text-sm text-slate-400 italic">No written comments.</p>
              </div>

              <!-- What could be improved -->
              <div v-if="task.feedback.improvement" class="pt-4 mt-4 border-t border-slate-100">
                <p class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em] mb-2">Suggested Improvement</p>
                <p class="text-sm text-slate-700 leading-relaxed bg-slate-50/85 p-3 rounded-xl border border-slate-200/70 whitespace-pre-wrap break-words">
                  {{ task.feedback.improvement }}
                </p>
              </div>

              <!-- Would recommend + submitted date -->
              <div class="flex flex-wrap items-center justify-between gap-2 mt-4 pt-4 border-t border-slate-100">
                <div v-if="task.feedback.would_recommend" class="flex flex-wrap items-center gap-1.5">
                  <span class="text-[11px] font-bold text-slate-500 uppercase tracking-[0.05em]">Would Recommend</span>
                  <span :class="`inline-flex items-center px-2 py-0.5 rounded-full text-[11px] font-bold ring-1 ring-inset ${recommendBadge(task.feedback.would_recommend)}`">
                    {{ task.feedback.would_recommend }}
                  </span>
                </div>
                <time
                  v-if="task.feedback.submitted_at"
                  :datetime="task.feedback.submitted_at"
                  class="text-[11px] font-medium text-slate-400 tabular-nums"
                >
                  {{ formatDate(task.feedback.submitted_at) }}
                </time>
              </div>

              <p v-if="task.feedback.is_anonymous" class="text-[11px] text-slate-400 italic mt-3">
                Submitted anonymously
              </p>
            </template>

            <p
              v-else
              class="text-sm text-slate-500 font-medium bg-slate-50/70 border border-dashed border-slate-200 rounded-xl p-4 text-center"
            >
              Feedback is yet to submit.
            </p>
          </section>

          <!-- Task Timeline -->
          <section
            :class="[
              'bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] p-4 sm:p-5 min-w-0',
              ['Resolved', 'Closed'].includes(task.status) ? 'md:col-span-1 xl:col-span-1' : 'md:col-span-2 xl:col-span-1'
            ]"
          >
            <h3 class="font-bold text-sm sm:text-base text-slate-900 flex items-center gap-2.5 mb-5 tracking-tight">
              <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0" aria-hidden="true">
                <Activity class="w-4 h-4" />
              </span>
              <span>Task Timeline</span>
            </h3>

            <p
              v-if="!task.history?.length"
              class="text-sm text-slate-500 font-medium bg-slate-50/70 border border-dashed border-slate-200 rounded-xl p-4 text-center"
            >
              No status changes recorded yet.
            </p>

            <ol v-else class="relative ml-1.5 border-l-2 border-slate-200/80 space-y-5">
              <li v-for="(event, idx) in task.history" :key="idx" class="relative pl-5 min-w-0">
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

          <!-- Quick Navigation -->
          <nav aria-label="Quick Navigation" class="md:col-span-2 xl:col-span-1 grid grid-cols-2 gap-3">
            <router-link
              to="/worker/dashboard"
              class="group p-4 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:bg-blue-50/40 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
                <LayoutDashboard class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
              </span>
              <span class="text-xs font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">Dashboard</span>
            </router-link>

            <router-link
              to="/worker/tasks"
              class="group p-4 bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.04)] hover:border-blue-300/80 hover:bg-blue-50/40 hover:shadow-md hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 transition-all duration-200 flex flex-col items-center justify-center text-center gap-2.5 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <span class="w-10 h-10 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/15 flex items-center justify-center transition-colors shrink-0" aria-hidden="true">
                <Building class="w-5 h-5 text-slate-400 group-hover:text-[#2563EB] transition-colors" />
              </span>
              <span class="text-xs font-bold text-slate-700 group-hover:text-[#1E40AF] leading-tight transition-colors">My Tasks</span>
            </router-link>
          </nav>

        </aside>
      </div>
    </template>

    <!-- Image Preview Modal -->
    <Teleport to="body">
      <div
        v-if="previewImage"
        role="dialog"
        aria-modal="true"
        aria-label="Image preview"
        class="fixed inset-0 z-[60] bg-slate-950/90 backdrop-blur-sm flex items-center justify-center p-4 animate-fade-in-backdrop"
        @click="previewImage = null"
      >
        <button
          type="button"
          @click="previewImage = null"
          aria-label="Close image preview"
          class="absolute top-4 right-4 sm:top-6 sm:right-6 w-10 h-10 rounded-full bg-white/10 hover:bg-white/20 text-white inline-flex items-center justify-center transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/80"
        >
          <X class="w-6 h-6" aria-hidden="true" />
        </button>
        <img
          :src="previewImage"
          alt="Full size complaint photo"
          class="max-w-full max-h-[88vh] object-contain rounded-xl shadow-2xl"
          @click.stop
        />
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
  ClipboardList, CheckCircle, MapPin, Building, Activity, PlayCircle,
  Image as ImageIcon, FileText, Phone, X, User, LayoutDashboard, Star,
  ChevronRight, Loader2, AlertCircle, RefreshCw
} from 'lucide-vue-next'

const API_BASE = '/api'
const authHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

defineProps({ id: { type: [String, Number], default: null } })

const route = useRoute()
const router = useRouter()
const loading = ref(true)
const loadError = ref('')
const previewImage = ref(null)

const task = reactive({})

const progressStages = ['Assigned', 'In Progress', 'Resolved', 'Closed']
const currentStageIndex = computed(() => {
  const map = { 'Assigned': 0, 'In Progress': 1, 'Resolved': 2, 'Closed': 3 }
  return map[task.status] ?? 0
})
const progressPercentage = computed(() => (currentStageIndex.value / (progressStages.length - 1)) * 100)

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

const recommendBadge = (value) => {
  const map = {
    'Yes': 'bg-emerald-50 text-emerald-700 ring-emerald-600/20',
    'No': 'bg-red-50 text-red-700 ring-red-600/20',
    'Maybe': 'bg-amber-50 text-amber-700 ring-amber-600/20'
  }
  return map[value] || 'bg-slate-100 text-slate-600 ring-slate-500/20'
}

const imgSrc = (path) => (path?.startsWith('http') ? path : `${API_BASE}/uploads/${path}`)
const openImagePreview = (img) => previewImage.value = img

function formatDate(iso) {
  if (!iso) return ''
  return new Date(iso).toLocaleString('en-IN', { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}

function handleKeydown(event) {
  if (event.key === 'Escape' && previewImage.value) {
    previewImage.value = null
  }
}

async function loadTask() {
  loading.value = true
  loadError.value = ''
  try {
    const { data } = await axios.get(`${API_BASE}/worker/tasks/${route.params.id}`, { headers: authHeaders() })
    Object.assign(task, data.task)
  } catch (err) {
    loadError.value = err.response?.data?.message || 'Failed to load this task.'
  } finally {
    loading.value = false
  }
}

const goToTask = (rawId) => router.push(`/worker/task/${rawId}`)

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
</style>