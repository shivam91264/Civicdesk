<template>
  <div class="max-w-[1600px] mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Welcome Header -->
    <header class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-5 sm:p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="min-w-0">
          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight leading-tight break-words">
            {{ greeting }}, {{ currentUser?.name || 'Citizen' }}
          </h1>
          <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed">
            Track your complaints and stay updated with the latest progress.
          </p>
        </div>
        <div class="flex shrink-0">
          <div class="bg-slate-50/80 px-4 py-2.5 rounded-xl border border-slate-200/80 inline-flex items-center gap-2.5 w-full sm:w-auto justify-center sm:justify-start">
            <Calendar class="w-4 h-4 text-[#2563EB] shrink-0" aria-hidden="true" />
            <span class="text-xs sm:text-sm font-semibold text-slate-700 whitespace-nowrap tabular-nums">{{ currentDate }}</span>
          </div>
        </div>
      </div>
    </header>

    <!-- Action Alerts Stack -->
    <div v-if="hasPendingFeedback || hasEscalated || hasAging" class="space-y-3 sm:space-y-3.5">
      <!-- Pending Feedback Alert -->
      <div
        v-if="hasPendingFeedback"
        role="alert"
        class="bg-gradient-to-r from-amber-50/95 via-amber-50/40 to-white border border-amber-200/80 rounded-2xl p-4 sm:p-5 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex flex-col sm:flex-row sm:items-center justify-between gap-4 relative overflow-hidden"
      >
        <div class="absolute left-0 top-0 bottom-0 w-1.5 bg-amber-500" aria-hidden="true"></div>
        <div class="flex items-start sm:items-center gap-3.5 pl-2 min-w-0">
          <div class="w-10 h-10 bg-amber-100/90 text-amber-600 ring-1 ring-inset ring-amber-600/20 rounded-xl flex items-center justify-center shrink-0">
            <Star class="w-5 h-5 fill-amber-500 text-amber-500" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 leading-snug">Action Required: Pending Feedback</h3>
            <p class="text-xs sm:text-sm text-slate-600 mt-0.5 leading-relaxed">
              You have one completed complaint awaiting your feedback. Help us improve our services.
            </p>
          </div>
        </div>
        <router-link
          :to="`/citizen/feedback/${pendingFeedbackId}`"
          class="w-full sm:w-auto min-h-[40px] px-5 py-2.5 bg-amber-500 hover:bg-amber-600 active:scale-[0.99] text-white text-xs sm:text-sm font-semibold rounded-xl shadow-sm hover:shadow transition-all duration-200 whitespace-nowrap inline-flex items-center justify-center shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/50 focus-visible:ring-offset-1"
        >
          Give Feedback
        </router-link>
      </div>

      <!-- Escalated Complaints Alert -->
      <div
        v-if="hasEscalated"
        role="alert"
        class="bg-gradient-to-r from-red-50/95 via-red-50/40 to-white border border-red-200/80 rounded-2xl p-4 sm:p-5 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex flex-col sm:flex-row sm:items-center justify-between gap-4 relative overflow-hidden"
      >
        <div class="absolute left-0 top-0 bottom-0 w-1.5 bg-red-500" aria-hidden="true"></div>
        <div class="flex items-start sm:items-center gap-3.5 pl-2 min-w-0">
          <div class="w-10 h-10 bg-red-100/90 text-red-600 ring-1 ring-inset ring-red-600/20 rounded-xl flex items-center justify-center shrink-0">
            <Siren class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 leading-snug">
              {{ escalatedCount }} Complaint{{ escalatedCount > 1 ? 's' : '' }} Escalated
            </h3>
            <p class="text-xs sm:text-sm text-slate-600 mt-0.5 leading-relaxed">
              These have been flagged for priority attention by the department.
            </p>
          </div>
        </div>
        <router-link
          to="/citizen/complaints"
          class="w-full sm:w-auto min-h-[40px] px-5 py-2.5 bg-red-500 hover:bg-red-600 active:scale-[0.99] text-white text-xs sm:text-sm font-semibold rounded-xl shadow-sm hover:shadow transition-all duration-200 whitespace-nowrap inline-flex items-center justify-center shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/50 focus-visible:ring-offset-1"
        >
          View Complaints
        </router-link>
      </div>

      <!-- Aging / Stalled Complaints Alert -->
      <div
        v-if="hasAging"
        role="alert"
        class="bg-gradient-to-r from-orange-50/95 via-orange-50/40 to-white border border-orange-200/80 rounded-2xl p-4 sm:p-5 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex flex-col sm:flex-row sm:items-center justify-between gap-4 relative overflow-hidden"
      >
        <div class="absolute left-0 top-0 bottom-0 w-1.5 bg-orange-500" aria-hidden="true"></div>
        <div class="flex items-start sm:items-center gap-3.5 pl-2 min-w-0">
          <div class="w-10 h-10 bg-orange-100/90 text-orange-600 ring-1 ring-inset ring-orange-600/20 rounded-xl flex items-center justify-center shrink-0">
            <Hourglass class="w-5 h-5" aria-hidden="true" />
          </div>
          <div class="min-w-0">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 leading-snug">
              {{ agingCount }} Complaint{{ agingCount > 1 ? 's' : '' }} Awaiting Action for 7+ Days
            </h3>
            <p class="text-xs sm:text-sm text-slate-600 mt-0.5 leading-relaxed break-words">
              <span v-if="oldestAgingComplaint">Oldest: {{ oldestAgingComplaint.title }} ({{ oldestAgingComplaint.id }}). </span>Consider following up if this needs urgent attention.
            </p>
          </div>
        </div>
        <router-link
          to="/citizen/complaints"
          class="w-full sm:w-auto min-h-[40px] px-5 py-2.5 bg-orange-500 hover:bg-orange-600 active:scale-[0.99] text-white text-xs sm:text-sm font-semibold rounded-xl shadow-sm hover:shadow transition-all duration-200 whitespace-nowrap inline-flex items-center justify-center shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-orange-500/50 focus-visible:ring-offset-1"
        >
          Review Complaints
        </router-link>
      </div>
    </div>

    <!-- Statistics Cards -->
    <section aria-label="Summary statistics" class="grid grid-cols-2 sm:grid-cols-4 xl:grid-cols-8 gap-3 sm:gap-4">
      <div
        v-for="stat in summaryStats"
        :key="stat.title"
        class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 group min-w-0 flex flex-col justify-between"
      >
        <div class="flex justify-between items-start gap-2 mb-3">
          <div
            :class="[
              'w-9 h-9 sm:w-10 sm:h-10 rounded-xl flex items-center justify-center shrink-0 ring-1 ring-inset group-hover:scale-105 transition-transform duration-200',
              stat.iconBg,
              stat.iconColor
            ]"
          >
            <component :is="stat.icon" class="w-[18px] h-[18px] sm:w-5 sm:h-5" aria-hidden="true" />
          </div>
          <span
            v-if="stat.trend"
            :class="[
              'inline-flex items-center gap-0.5 text-[10px] font-bold px-1.5 py-0.5 rounded-full ring-1 ring-inset shrink-0 tabular-nums',
              stat.trend === 'up'
                ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                : 'bg-red-50 text-red-700 ring-red-600/20'
            ]"
          >
            <TrendingUp v-if="stat.trend === 'up'" class="w-3 h-3 shrink-0" aria-hidden="true" />
            <TrendingDown v-else class="w-3 h-3 shrink-0" aria-hidden="true" />
            <span v-if="stat.trendLabel">{{ stat.trendLabel }}</span>
          </span>
        </div>
        <div class="min-w-0">
          <p class="text-2xl sm:text-[26px] font-extrabold text-slate-900 tracking-tight leading-none tabular-nums">
            {{ stat.value }}
          </p>
          <p class="text-[11px] font-semibold text-slate-500 mt-1.5 uppercase tracking-wider leading-snug break-words">
            {{ stat.title }}
          </p>
        </div>
      </div>
    </section>

    <!-- Quick Actions -->
    <section aria-label="Quick actions" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-3 sm:gap-4">
      <router-link
        v-for="action in quickActions"
        :key="action.title"
        :to="action.route"
        class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-[#2563EB]/50 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 group flex flex-col items-center text-center gap-2.5 sm:gap-3 relative overflow-hidden min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-1"
      >
        <div class="absolute inset-0 bg-gradient-to-b from-transparent to-blue-50/40 opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none" aria-hidden="true"></div>
        <div class="w-11 h-11 sm:w-12 sm:h-12 rounded-xl bg-slate-50 ring-1 ring-inset ring-slate-200/80 group-hover:bg-blue-50 group-hover:ring-blue-600/20 text-slate-500 group-hover:text-[#2563EB] flex items-center justify-center transition-all duration-200 relative z-10 group-hover:scale-105">
          <component :is="action.icon" class="w-5 h-5 sm:w-6 sm:h-6" aria-hidden="true" />
        </div>
        <div class="relative z-10 min-w-0 w-full">
          <h3 class="font-bold text-slate-900 text-xs sm:text-sm mb-0.5 group-hover:text-[#2563EB] transition-colors truncate">
            {{ action.title }}
          </h3>
          <p class="text-[11px] sm:text-xs text-slate-500 truncate">{{ action.desc }}</p>
        </div>
      </router-link>
    </section>

    <!-- Insights Row -->
    <section aria-label="Insights" class="grid grid-cols-1 sm:grid-cols-3 gap-4 sm:gap-5">
      <!-- Resolution Rate -->
      <div class="bg-white p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-4 sm:gap-5 min-w-0 hover:shadow-md transition-shadow duration-200">
        <div class="relative w-[76px] h-[76px] sm:w-20 sm:h-20 shrink-0">
          <svg viewBox="0 0 80 80" class="w-full h-full -rotate-90" aria-hidden="true">
            <circle cx="40" cy="40" r="34" fill="none" stroke="#F1F5F9" stroke-width="8" />
            <circle
              cx="40"
              cy="40"
              r="34"
              fill="none"
              stroke="#22C55E"
              stroke-width="8"
              stroke-linecap="round"
              :stroke-dasharray="`${(resolutionRate / 100) * 213.6} 213.6`"
              class="transition-all duration-700"
            />
          </svg>
          <div class="absolute inset-0 flex items-center justify-center">
            <span class="text-base sm:text-lg font-extrabold text-slate-900 tabular-nums">{{ resolutionRate }}%</span>
          </div>
        </div>
        <div class="min-w-0">
          <p class="text-[11px] font-bold text-slate-500 uppercase tracking-wider">Resolution Rate</p>
          <p class="text-xs sm:text-sm text-slate-600 mt-1 leading-relaxed">Of your complaints have been resolved or closed.</p>
        </div>
      </div>

      <!-- Avg First Response -->
      <div class="bg-white p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-4 sm:gap-5 min-w-0 hover:shadow-md transition-shadow duration-200">
        <div class="w-14 h-14 sm:w-16 sm:h-16 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
          <Zap class="w-6 h-6 sm:w-7 sm:h-7" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] font-bold text-slate-500 uppercase tracking-wider">Avg. First Response</p>
          <p class="text-2xl font-extrabold text-slate-900 tracking-tight mt-0.5 tabular-nums">{{ avgFirstResponseLabel }}</p>
          <p class="text-xs text-slate-500 mt-0.5 leading-snug">Time until the department acts on a new complaint.</p>
        </div>
      </div>

      <!-- Satisfaction Rating -->
      <div class="bg-white p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-4 sm:gap-5 min-w-0 hover:shadow-md transition-shadow duration-200">
        <div class="w-14 h-14 sm:w-16 sm:h-16 rounded-2xl bg-amber-50 text-amber-500 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
          <Star class="w-6 h-6 sm:w-7 sm:h-7 fill-amber-500" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <p class="text-[11px] font-bold text-slate-500 uppercase tracking-wider">Your Satisfaction Rating</p>
          <div v-if="avgRating != null" class="flex flex-wrap items-center gap-1.5 mt-0.5">
            <span class="text-2xl font-extrabold text-slate-900 tracking-tight tabular-nums">{{ avgRating }}</span>
            <div class="flex items-center gap-0.5" aria-hidden="true">
              <Star
                v-for="n in 5"
                :key="n"
                class="w-3.5 h-3.5"
                :class="n <= Math.round(avgRating) ? 'text-amber-500 fill-amber-500' : 'text-slate-200 fill-slate-200'"
              />
            </div>
          </div>
          <p v-else class="text-sm text-slate-500 mt-1">No feedback given yet.</p>
        </div>
      </div>
    </section>

    <!-- Main Layout Grid -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Primary Content (8 cols) -->
      <div class="xl:col-span-8 flex flex-col gap-5 sm:gap-6 min-w-0">

        <!-- Recent Complaints -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden flex flex-col min-w-0">
          <div class="px-5 py-4 border-b border-slate-200/70 flex items-center justify-between gap-3 bg-slate-50/60">
            <h3 class="text-base font-bold text-slate-900 tracking-tight flex items-center gap-2.5 min-w-0">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <ClipboardList class="w-4 h-4" aria-hidden="true" />
              </span>
              <span class="truncate">Recent Complaints</span>
            </h3>
            <router-link
              to="/citizen/complaints"
              class="text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline inline-flex items-center gap-1 whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
            >
              <span>View All</span>
              <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
            </router-link>
          </div>

          <div class="divide-y divide-slate-100">
            <div
              v-for="comp in recentComplaints"
              :key="comp.id"
              class="p-4 sm:p-5 hover:bg-slate-50/75 transition-colors group"
            >
              <div class="flex flex-col md:flex-row md:items-start justify-between gap-3.5 sm:gap-4 mb-4">
                <div class="flex-1 min-w-0">
                  <div class="flex flex-wrap items-center gap-2 mb-2">
                    <span class="px-2 py-0.5 rounded-md text-[11px] font-bold uppercase tracking-wider bg-slate-100 ring-1 ring-inset ring-slate-200/90 text-slate-700 font-mono tabular-nums">
                      {{ comp.id }}
                    </span>
                    <span :class="`px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase tracking-wide ${statusBadge(comp.status)}`">
                      {{ comp.status }}
                    </span>
                  </div>
                  <h4 class="text-sm sm:text-base font-bold text-slate-900 group-hover:text-[#2563EB] transition-colors leading-snug break-words">
                    {{ comp.title }}
                  </h4>
                  <div class="flex flex-wrap items-center gap-x-4 gap-y-1.5 text-xs text-slate-500 font-medium mt-2">
                    <span class="inline-flex items-center gap-1.5">
                      <FileText class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span>{{ comp.category }}</span>
                    </span>
                    <span class="inline-flex items-center gap-1.5 tabular-nums">
                      <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span>Submitted: {{ comp.submittedDate }}</span>
                    </span>
                  </div>
                </div>

                <!-- Action Buttons -->
                <div class="flex items-center gap-2 w-full md:w-auto shrink-0">
                  <router-link
                    :to="`/citizen/track/${comp.rawId}`"
                    class="flex-1 md:flex-initial min-h-[38px] px-4 py-2 bg-blue-50/80 text-[#2563EB] hover:bg-[#2563EB] hover:text-white ring-1 ring-inset ring-blue-600/20 hover:ring-[#2563EB] text-xs font-semibold rounded-xl transition-all duration-200 inline-flex items-center justify-center gap-1.5 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    <Navigation class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                    <span>Track</span>
                  </router-link>
                  <router-link
                    :to="`/citizen/complaintdetails/${comp.rawId}`"
                    class="flex-1 md:flex-initial min-h-[38px] px-4 py-2 bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 text-xs font-semibold rounded-xl transition-all duration-200 inline-flex items-center justify-center whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                  >
                    Details
                  </router-link>
                </div>
              </div>

              <!-- Progress Bar -->
              <div>
                <div class="flex justify-between text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-1.5 tabular-nums">
                  <span>Progress</span>
                  <span class="text-slate-700">{{ comp.progress }}%</span>
                </div>
                <div class="w-full h-2 bg-slate-100 rounded-full overflow-hidden ring-1 ring-inset ring-slate-200/50">
                  <div
                    class="h-full rounded-full transition-all duration-500 ease-out"
                    :class="comp.progress === 100 ? 'bg-gradient-to-r from-emerald-400 to-[#22C55E]' : 'bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]'"
                    :style="`width: ${comp.progress}%`"
                  ></div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- Charts Grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5 sm:gap-6">
          <!-- Activity Chart -->
          <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-4 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Activity class="w-4 h-4" aria-hidden="true" />
              </span>
              <span>Monthly Activity</span>
            </h3>
            <div class="h-[220px] w-full relative">
              <canvas ref="lineChartRef"></canvas>
            </div>
          </section>

          <!-- Progress Chart -->
          <section class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-4 flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0">
                <LayoutDashboard class="w-4 h-4" aria-hidden="true" />
              </span>
              <span>Overview</span>
            </h3>
            <div class="h-[220px] w-full relative flex items-center justify-center">
              <canvas ref="doughnutChartRef"></canvas>
            </div>
          </section>
        </div>

        <!-- Categories Summary -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 min-w-0">
          <div class="flex flex-wrap items-center justify-between gap-2.5 mb-4 sm:mb-5">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                <MapPin class="w-4 h-4" aria-hidden="true" />
              </span>
              <span>Issues by Category</span>
            </h3>
            <span
              v-if="busiestCategory"
              class="text-[11px] font-bold uppercase tracking-wide text-amber-700 bg-amber-50 ring-1 ring-inset ring-amber-600/20 px-2.5 py-1 rounded-full"
            >
              Most reported: {{ busiestCategory }}
            </span>
          </div>
          <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2.5 sm:gap-3">
            <div
              v-for="cat in categories"
              :key="cat.name"
              class="p-3 sm:p-3.5 rounded-xl text-center border transition-all duration-200 min-w-0"
              :class="cat.name === busiestCategory
                ? 'bg-amber-50/75 border-amber-200/90 shadow-[0_1px_2px_rgba(245,158,11,0.08)]'
                : 'bg-slate-50/70 border-slate-200/70 hover:border-slate-300 hover:bg-white'"
            >
              <component
                :is="cat.icon"
                class="w-5 h-5 mx-auto mb-2 shrink-0"
                :class="cat.name === busiestCategory ? 'text-amber-500' : 'text-slate-400'"
                aria-hidden="true"
              />
              <p class="text-[10px] font-semibold text-slate-500 uppercase tracking-wider truncate mb-1" :title="cat.name">
                {{ cat.name }}
              </p>
              <p class="text-lg font-extrabold text-slate-900 tabular-nums">{{ cat.count }}</p>
            </div>
          </div>
        </section>

        <!-- Priority Breakdown -->
        <section
          v-if="priorities.length"
          class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 min-w-0"
        >
          <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight flex items-center gap-2.5 mb-4 sm:mb-5">
            <span class="w-8 h-8 rounded-lg bg-indigo-50 text-indigo-600 ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
              <BarChart3 class="w-4 h-4" aria-hidden="true" />
            </span>
            <span>Priority Breakdown</span>
          </h3>
          <div class="space-y-3.5">
            <div v-for="pri in priorities" :key="pri.name">
              <div class="flex justify-between items-center text-xs font-semibold text-slate-700 mb-1.5 tabular-nums">
                <span>{{ pri.name }}</span>
                <span class="text-slate-900 font-bold">{{ pri.count }}</span>
              </div>
              <div class="w-full h-2.5 bg-slate-100 rounded-full overflow-hidden ring-1 ring-inset ring-slate-200/50">
                <div
                  class="h-full rounded-full transition-all duration-500 ease-out"
                  :class="pri.color"
                  :style="`width: ${pri.pct}%`"
                ></div>
              </div>
            </div>
          </div>
        </section>

      </div>

      <!-- Right Column: Secondary Content (4 cols) -->
      <aside class="xl:col-span-4 space-y-5 sm:space-y-6 min-w-0">

        <!-- Recent Notifications -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0">
          <div class="px-5 py-4 border-b border-slate-200/70 flex items-center justify-between bg-slate-50/60">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Bell class="w-4 h-4" aria-hidden="true" />
              </span>
              <span>Notifications</span>
            </h3>
          </div>
          <div class="divide-y divide-slate-100">
            <div
              v-for="(notif, idx) in notifications"
              :key="idx"
              class="p-4 flex gap-3 hover:bg-slate-50/80 transition-colors"
            >
              <div
                :class="`w-8 h-8 rounded-full flex items-center justify-center shrink-0 mt-0.5 ring-1 ring-inset ring-blue-600/15 ${notif.bg} ${notif.color}`"
              >
                <component :is="notif.icon" class="w-4 h-4" aria-hidden="true" />
              </div>
              <div class="min-w-0 flex-1">
                <p class="text-sm text-slate-800 leading-snug break-words">{{ notif.text }}</p>
                <p class="text-[11px] font-medium text-slate-400 mt-1.5 tabular-nums">{{ notif.time }}</p>
              </div>
            </div>
          </div>
          <div class="p-3 border-t border-slate-100 bg-slate-50/60 text-center">
            <router-link
              to="/citizen/notifications"
              class="text-xs font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline inline-flex items-center gap-1 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-2 py-1"
            >
              <span>View All Notifications</span>
              <ChevronRight class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            </router-link>
          </div>
        </section>

        <!-- Activity Timeline -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 min-w-0">
          <div class="flex items-center justify-between gap-3 mb-5">
            <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight flex items-center gap-2.5">
              <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 ring-1 ring-inset ring-purple-600/15 flex items-center justify-center shrink-0">
                <Clock class="w-4 h-4" aria-hidden="true" />
              </span>
              <span>Recent Activity</span>
            </h3>
            <router-link
              to="/citizen/activity"
              class="text-xs font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
            >
              View All
            </router-link>
          </div>
          <div v-if="timeline.length" class="space-y-4">
            <div v-for="(event, idx) in timeline" :key="idx" class="flex gap-3">
              <div
                :class="`w-8 h-8 rounded-full flex items-center justify-center shrink-0 mt-0.5 ring-1 ring-inset ring-slate-900/5 ${event.iconBg} ${event.iconColor}`"
              >
                <component :is="event.icon" class="w-4 h-4" aria-hidden="true" />
              </div>
              <div class="flex-1 min-w-0">
                <p class="text-sm font-semibold text-slate-800 leading-snug break-words">{{ event.action }}</p>
                <p class="text-[11px] font-medium text-slate-400 mt-1 tabular-nums">
                  {{ event.date }}<span v-if="event.time"> • {{ event.time }}</span>
                </p>
              </div>
            </div>
          </div>
          <p v-else class="text-sm text-slate-400">No recent activity yet.</p>
        </section>

        <!-- Tips & Awareness -->
        <section class="bg-gradient-to-br from-emerald-50/90 via-green-50/60 to-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-emerald-200/70 p-5 min-w-0">
          <div class="flex items-center gap-2.5 mb-3.5">
            <span class="w-8 h-8 rounded-lg bg-emerald-100/90 text-emerald-600 ring-1 ring-inset ring-emerald-600/20 flex items-center justify-center shrink-0">
              <Lightbulb class="w-4 h-4" aria-hidden="true" />
            </span>
            <h3 class="text-sm sm:text-base font-bold text-emerald-900 tracking-tight">Civic Awareness</h3>
          </div>
          <div class="space-y-2.5">
            <p class="text-xs sm:text-sm text-emerald-800/90 flex items-start gap-2.5 leading-relaxed">
              <CheckCircle class="w-4 h-4 text-emerald-500 shrink-0 mt-0.5" aria-hidden="true" />
              <span>Keep public areas clean and use designated dustbins.</span>
            </p>
            <p class="text-xs sm:text-sm text-emerald-800/90 flex items-start gap-2.5 leading-relaxed">
              <CheckCircle class="w-4 h-4 text-emerald-500 shrink-0 mt-0.5" aria-hidden="true" />
              <span>Report civic issues early to prevent larger damages.</span>
            </p>
            <p class="text-xs sm:text-sm text-emerald-800/90 flex items-start gap-2.5 leading-relaxed">
              <CheckCircle class="w-4 h-4 text-emerald-500 shrink-0 mt-0.5" aria-hidden="true" />
              <span>Be a responsible citizen, help keep the city safe.</span>
            </p>
          </div>
        </section>

        <!-- Emergency Contact -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 text-center min-w-0">
          <div class="w-12 h-12 rounded-2xl bg-red-50 text-red-500 ring-1 ring-inset ring-red-600/15 flex items-center justify-center mx-auto mb-3">
            <ShieldCheck class="w-6 h-6" aria-hidden="true" />
          </div>
          <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-0.5">Emergency Contacts</h3>
          <p class="text-xs text-slate-500 mb-4">For immediate assistance</p>

          <div class="space-y-2.5">
            <div class="p-3 bg-red-50/80 text-red-700 rounded-xl border border-red-200/80">
              <p class="text-[10px] font-bold uppercase tracking-wider opacity-75">Toll-Free Helpline</p>
              <p class="text-lg font-extrabold tracking-wide tabular-nums mt-0.5">1800-123-4567</p>
            </div>
            <div class="p-3 bg-slate-50/80 text-slate-700 rounded-xl border border-slate-200/80">
              <p class="text-[10px] font-bold uppercase tracking-wider opacity-75">Email Support</p>
              <p class="text-sm font-bold break-all mt-0.5">support@civicdesk.in</p>
            </div>
          </div>
          <p class="text-[11px] font-medium text-slate-400 mt-3.5 tabular-nums">Available Mon-Sat (09:00 AM - 06:00 PM)</p>
        </section>

      </aside>
    </div>

  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import Chart from 'chart.js/auto'
import {
  ClipboardList, Bell, CheckCircle, Clock, AlertTriangle, MapPin,
  Activity, TrendingUp, TrendingDown, Star, User, FileText, ShieldCheck,
  Calendar, Trash2, Construction, Droplets, Lightbulb, ChevronRight,
  PlusCircle, Navigation, LayoutDashboard, Siren, Timer, BarChart3,
  Hourglass, Zap, LogIn, LogOut, KeyRound, UserPlus, Camera, Mail, UserCog
} from 'lucide-vue-next'

const router = useRouter()

// The logged-in user, as stored by Login.vue after a successful /api/login call.
const currentUser = computed(() => {
  const stored = localStorage.getItem('user')
  return stored ? JSON.parse(stored) : null
})
const greeting = computed(() => {
  const hour = new Date().getHours()
  if (hour < 12) return 'Good Morning'
  if (hour < 17) return 'Good Afternoon'
  return 'Good Evening'
})
const isLoading = ref(true)
const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })

// ── reactive data (replaces hardcoded values) ─────────────────────────
const hasPendingFeedback = ref(false)
const pendingFeedbackId = ref(null)
const hasEscalated = ref(false)
const escalatedCount = ref(0)
const hasAging = ref(false)
const agingCount = ref(0)
const oldestAgingComplaint = ref(null)
const resolutionRate = ref(0)
const avgFirstResponseHours = ref(null)
const avgRating = ref(null)

const avgFirstResponseLabel = computed(() => {
  if (avgFirstResponseHours.value == null) return '—'
  const h = avgFirstResponseHours.value
  return h < 24 ? `${h}h` : `${(h / 24).toFixed(1)}d`
})

const busiestCategory = computed(() => {
  if (!categories.value.length) return null
  return categories.value.reduce((max, c) => (c.count > max.count ? c : max), categories.value[0]).name
})

// --- Summary Stats ---
const summaryStats = ref([
  { title: 'Total Complaints', value: '0', icon: ClipboardList, iconBg: 'bg-blue-50 ring-blue-600/15', iconColor: 'text-[#2563EB]' },
  { title: 'Pending', value: '0', icon: Clock, iconBg: 'bg-amber-50 ring-amber-600/15', iconColor: 'text-amber-500' },
  { title: 'In Progress', value: '0', icon: Activity, iconBg: 'bg-purple-50 ring-purple-600/15', iconColor: 'text-purple-500' },
  { title: 'Resolved', value: '0', icon: CheckCircle, trend: 'up', iconBg: 'bg-emerald-50 ring-emerald-600/15', iconColor: 'text-[#22C55E]' },
  { title: 'Closed', value: '0', icon: FileText, iconBg: 'bg-slate-100 ring-slate-500/15', iconColor: 'text-slate-600' },
  { title: 'Unread Alerts', value: '0', icon: Bell, iconBg: 'bg-red-50 ring-red-600/15', iconColor: 'text-red-500' },
  { title: 'Escalated', value: '0', icon: Siren, iconBg: 'bg-red-50 ring-red-600/15', iconColor: 'text-red-500' },
  { title: 'Avg. Resolution', value: '—', icon: Timer, iconBg: 'bg-teal-50 ring-teal-600/15', iconColor: 'text-teal-600' }
])

const quickActions = [
  { title: 'New Complaint', desc: 'Report an issue', icon: PlusCircle, route: '/citizen/submit' },
  { title: 'My Complaints', desc: 'View history', icon: ClipboardList, route: '/citizen/complaints' },
  { title: 'Track Status', desc: 'Live updates', icon: Navigation, route: '/citizen/complaints' }, // Usually routes to list, then track
  { title: 'Notifications', desc: 'Recent alerts', icon: Bell, route: '/citizen/notifications' },
  { title: 'My Profile', desc: 'Manage account', icon: User, route: '/citizen/profile' }
]

const recentComplaints = ref([])
const notifications = ref([])
const categories = ref([])
const timeline = ref([])
const priorities = ref([])

const ACTIVITY_META = {
  register:                 { icon: UserPlus,       bg: 'bg-blue-50',     color: 'text-[#2563EB]' },
  login:                    { icon: LogIn,          bg: 'bg-emerald-50',  color: 'text-emerald-600' },
  logout:                   { icon: LogOut,         bg: 'bg-slate-100',   color: 'text-slate-500' },
  password_changed:         { icon: KeyRound,       bg: 'bg-amber-50',    color: 'text-amber-600' },
  password_reset_requested: { icon: Mail,           bg: 'bg-amber-50',    color: 'text-amber-600' },
  password_reset_completed: { icon: KeyRound,       bg: 'bg-emerald-50',  color: 'text-emerald-600' },
  profile_updated:          { icon: UserCog,        bg: 'bg-purple-50',   color: 'text-purple-600' },
  profile_photo_updated:    { icon: Camera,         bg: 'bg-purple-50',   color: 'text-purple-600' },
  profile_photo_removed:    { icon: Camera,         bg: 'bg-slate-100',   color: 'text-slate-500' },
  complaint_submitted:      { icon: ClipboardList,  bg: 'bg-blue-50',     color: 'text-[#2563EB]' },
  feedback_submitted:       { icon: Star,           bg: 'bg-amber-50',    color: 'text-amber-600' },
  default:                  { icon: Clock,          bg: 'bg-slate-100',   color: 'text-slate-500' },
}

const PRIORITY_ORDER = ['Emergency', 'High', 'Medium', 'Low']
const PRIORITY_COLOR = {
  Emergency: 'bg-red-500',
  High: 'bg-orange-500',
  Medium: 'bg-amber-400',
  Low: 'bg-slate-300'
}

// ── API fetch ─────────────────────────────────────────────────────────
const fetchDashboard = async () => {
  isLoading.value = true
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/dashboard', {
      headers: { Authorization: `Bearer ${token}` }
    })

    // Update summary stats values from API
    const s = data.summary
    summaryStats.value[0].value = String(s.total)
    summaryStats.value[1].value = String(s.pending)
    summaryStats.value[2].value = String(s.in_progress)
    summaryStats.value[3].value = String(s.resolved)
    summaryStats.value[4].value = String(s.closed)
    summaryStats.value[5].value = String(s.unread_notifications)
    summaryStats.value[6].value = String(s.escalated)
    summaryStats.value[7].value = s.avg_resolution_days != null ? `${s.avg_resolution_days}d` : '—'

    hasEscalated.value = s.escalated > 0
    escalatedCount.value = s.escalated

    resolutionRate.value = s.resolution_rate ?? 0
    avgFirstResponseHours.value = s.avg_first_response_hours ?? null
    avgRating.value = s.avg_rating ?? null

    hasAging.value = (s.aging_open || 0) > 0
    agingCount.value = s.aging_open || 0
    oldestAgingComplaint.value = data.oldest_aging_complaint
      ? { title: data.oldest_aging_complaint.title, id: data.oldest_aging_complaint.id }
      : null

    // Real month-over-month trend for the Total Complaints card, using the
    // last two points of the monthly trend series (this month vs last month).
    if (Array.isArray(data.monthly_trend) && data.monthly_trend.length >= 2) {
      const trend = data.monthly_trend
      const curr = trend[trend.length - 1].count
      const prev = trend[trend.length - 2].count
      if (prev > 0) {
        const changePct = Math.round(((curr - prev) / prev) * 100)
        summaryStats.value[0].trend = changePct >= 0 ? 'up' : 'down'
        summaryStats.value[0].trendLabel = `${changePct >= 0 ? '+' : ''}${changePct}%`
      } else if (curr > 0) {
        summaryStats.value[0].trend = 'up'
        summaryStats.value[0].trendLabel = 'New'
      }
    }
    // Resolved card: reflect whether resolution rate is trending healthy (>=50%) or not.
    summaryStats.value[3].trend = resolutionRate.value >= 50 ? 'up' : 'down'
    summaryStats.value[3].trendLabel = `${resolutionRate.value}%`

    // Priority breakdown, ordered by urgency, with a % width for the bars
    const prioData = data.priority_breakdown || {}
    const prioMax = Math.max(1, ...Object.values(prioData))
    priorities.value = PRIORITY_ORDER
      .filter(name => prioData[name] > 0)
      .map(name => ({
        name,
        count: prioData[name],
        pct: Math.round((prioData[name] / prioMax) * 100),
        color: PRIORITY_COLOR[name]
      }))

    recentComplaints.value = data.recent_complaints.map(c => ({
      id: c.id,
      rawId: c.raw_id,
      title: c.title,
      category: c.category,
      status: c.status,
      submittedDate: c.created_at ? new Date(c.created_at).toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' }) : '',
      progress: c.status === 'Resolved' || c.status === 'Closed' ? 100
        : c.status === 'In Progress' ? 65
          : c.status === 'Assigned' ? 30 : 5,
    }))

    notifications.value = data.recent_notifications.map(n => ({
      text: n.message,
      time: new Date(n.created_at).toLocaleString(),
      icon: CheckCircle,
      bg: 'bg-blue-50',
      color: 'text-[#2563EB]',
    }))

    // Recent Activity — backed by ActivityLog via the dashboard's
    // recent_activity field. Falls back to an empty list on older backends
    // that don't send it yet, so this never throws.
    timeline.value = (data.recent_activity || []).map(a => {
      const meta = ACTIVITY_META[a.type] || ACTIVITY_META.default
      const dt = a.created_at ? new Date(a.created_at) : null
      return {
        action: a.description,
        date: dt ? dt.toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' }) : '',
        time: dt ? dt.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' }) : '',
        complaintId: a.complaint_id || '',
        icon: meta.icon,
        iconBg: meta.bg,
        iconColor: meta.color,
      }
    })

    if (data.pending_feedback_complaint_id) {
      hasPendingFeedback.value = true
      pendingFeedbackId.value = parseInt(data.pending_feedback_complaint_id.replace('CMP-', ''), 10)
    }

    // Category breakdown
    const catIcons = {
      'Garbage Collection': Trash2,
      'Overflowing Dustbin': Trash2,
      'Illegal Waste Dumping': Trash2,
      'Potholes': Construction,
      'Road Damage': Construction,
      'Public Property Damage': Construction,
      'Broken Streetlight': Lightbulb,
      'Water Leakage': Droplets,
      'Blocked Drainage': AlertTriangle,
    }
    categories.value = Object.entries(data.category_breakdown || {}).map(([name, count]) => ({
      name, count, icon: catIcons[name] || ShieldCheck
    }))

    // Push real data into the charts (created in onMounted, populated here
    // once the API response is in).
    if (lineChart && Array.isArray(data.monthly_trend)) {
      lineChart.data.labels = data.monthly_trend.map(m => m.month)
      lineChart.data.datasets[0].data = data.monthly_trend.map(m => m.count)
      lineChart.update()
    }
    if (doughnutChart) {
      doughnutChart.data.datasets[0].data = [s.resolved, s.in_progress, s.pending, s.closed]
      doughnutChart.update()
    }

  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    console.error('Dashboard fetch error:', err)
  } finally {
    isLoading.value = false
  }
}

// --- Visual Helpers ---
const statusBadge = (status) => {
  const map = {
    'Submitted': 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15',
    'Under Review': 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15',
    'Assigned': 'bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20',
    'In Progress': 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20',
    'Resolved': 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20',
    'Closed': 'bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/15'
  }
  return map[status] || 'bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15'
}

// --- Charts Setup ---
const lineChartRef = ref(null)
const doughnutChartRef = ref(null)
let lineChart, doughnutChart

onMounted(() => {
  fetchDashboard()
  // 1. Monthly Activity Line Chart
  if (lineChartRef.value) {
    lineChart = new Chart(lineChartRef.value, {
      type: 'line',
      data: {
        labels: [],
        datasets: [{
          label: 'Complaints',
          data: [],
          borderColor: '#2563EB',
          backgroundColor: 'rgba(37,99,235,0.1)',
          fill: true,
          tension: 0.4,
          pointBackgroundColor: '#2563EB'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { beginAtZero: true, grid: { color: '#f1f5f9' }, ticks: { stepSize: 1 } },
          x: { grid: { display: false } }
        }
      }
    })
  }

  // 2. Progress Overview Doughnut Chart
  if (doughnutChartRef.value) {
    doughnutChart = new Chart(doughnutChartRef.value, {
      type: 'doughnut',
      data: {
        labels: ['Resolved', 'In Progress', 'Pending', 'Closed'],
        datasets: [{
          data: [0, 0, 0, 0],
          backgroundColor: ['#22C55E', '#F59E0B', '#2563EB', '#94A3B8'],
          borderWidth: 0,
          hoverOffset: 4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '70%',
        plugins: {
          legend: { position: 'right', labels: { boxWidth: 10, font: { size: 11 } } }
        }
      }
    })
  }
})

onUnmounted(() => {
  if (lineChart) lineChart.destroy()
  if (doughnutChart) doughnutChart.destroy()
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 10px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #94a3b8; }
</style>