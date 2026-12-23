<template>
  <div class="font-sans animate-fade-in w-full min-w-0">
    <!-- Welcome Header -->
    <header class="mb-6 sm:mb-8 flex flex-col md:flex-row md:items-end justify-between gap-4">
      <div class="min-w-0">
        <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight break-words">
          Good Morning, System Administrator
        </h1>
        <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
          Monitor platform performance, manage departments, and oversee system operations.
        </p>
      </div>
      <div class="bg-white px-4 py-3 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-3.5 self-start md:self-auto max-w-full sm:shrink-0">
        <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
          <Clock class="w-5 h-5" aria-hidden="true" />
        </div>
        <div class="min-w-0">
          <span class="flex items-center gap-1.5 text-[11px] font-semibold text-slate-500 uppercase tracking-wider leading-snug break-words">
            <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
            <span>{{ currentDate }}</span>
          </span>
          <span class="block text-xl sm:text-2xl font-bold text-[#2563EB] tracking-tight leading-tight tabular-nums mt-0.5">
            {{ currentTime }}
          </span>
        </div>
      </div>
    </header>

    <!-- Top Statistics Grid -->
    <section
      class="mb-6 sm:mb-8 grid grid-cols-1 min-[360px]:grid-cols-2 md:grid-cols-3 xl:grid-cols-5 gap-3 sm:gap-4"
      aria-label="System Statistics"
    >
      <div
        v-for="(stat, index) in topStats"
        :key="stat.key"
        :class="[
          'bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-slate-300/90 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 group flex flex-col min-w-0',
          index === topStats.length - 1 ? 'min-[360px]:col-span-2 md:col-span-1' : ''
        ]"
      >
        <div class="flex justify-between items-start gap-2 mb-3.5 sm:mb-4">
          <div :class="['w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200', stat.colorClass]">
            <component :is="stat.icon" class="w-5 h-5" :class="stat.textClass" aria-hidden="true" />
          </div>
          <span
            :class="[
              'text-[11px] font-semibold px-2 py-0.5 rounded-full tabular-nums shrink-0 whitespace-nowrap ring-1 ring-inset',
              stat.trend === '—'
                ? 'bg-slate-100 text-slate-500 ring-slate-500/15'
                : stat.trendUp
                  ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                  : 'bg-red-50 text-red-700 ring-red-600/20'
            ]"
          >
            {{ stat.trend }}
          </span>
        </div>
        <h3 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-none tabular-nums mb-1.5">
          {{ stat.value }}
        </h3>
        <p class="text-[11px] sm:text-xs font-semibold text-slate-500 uppercase tracking-wide leading-snug break-words">
          {{ stat.label }}
        </p>
      </div>
    </section>

    <!-- System Health & Quick Actions -->
    <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-6 sm:mb-8">
      <!-- System Health -->
      <section class="xl:col-span-2 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
        <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
          <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
            <Activity class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">System Health</h2>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3 sm:gap-4">
          <div
            v-for="(health, index) in systemHealth"
            :key="index"
            class="p-3.5 sm:p-4 rounded-xl bg-slate-50/70 border border-slate-200/70 hover:bg-slate-50 hover:border-slate-300/80 transition-colors flex items-center gap-3.5 min-w-0"
          >
            <span
              :class="['w-2.5 h-2.5 rounded-full shrink-0 ring-4 ring-slate-200/70', health.statusColor]"
              aria-hidden="true"
            ></span>
            <div class="min-w-0">
              <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider leading-snug break-words">
                {{ health.label }}
              </p>
              <p class="text-sm font-semibold text-slate-800 mt-0.5 leading-snug break-words">
                {{ health.value }}
              </p>
            </div>
          </div>
        </div>
      </section>

      <!-- Quick Actions -->
      <section class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
        <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
          <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
            <Zap class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Quick Actions</h2>
        </div>
        <div class="grid grid-cols-2 sm:grid-cols-4 xl:grid-cols-2 gap-3 flex-1">
          <button
            v-for="(action, index) in quickActions"
            :key="index"
            type="button"
            @click="router.push(action.route)"
            class="group flex flex-col items-center justify-center gap-2.5 p-3.5 sm:p-4 min-h-[96px] rounded-xl bg-slate-50/70 border border-slate-200/70 hover:border-[#2563EB]/40 hover:bg-blue-50/60 text-slate-700 hover:text-[#2563EB] active:scale-[0.98] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
          >
            <span class="w-10 h-10 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-600 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
              <component :is="action.icon" class="w-5 h-5" aria-hidden="true" />
            </span>
            <span class="text-xs font-semibold text-center leading-snug break-words">{{ action.label }}</span>
          </button>
        </div>
      </section>
    </div>

    <!-- Charts Overview -->
    <section class="grid grid-cols-1 xl:grid-cols-2 gap-5 sm:gap-6 mb-6 sm:mb-8">
      <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
        <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
          <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
            <TrendingUp class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Monthly User Growth</h2>
        </div>
        <div class="relative h-60 sm:h-64 lg:h-72 w-full min-w-0">
          <canvas ref="growthChartRef"></canvas>
        </div>
      </div>

      <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
        <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
          <div class="w-8 h-8 rounded-lg bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
            <PieChart class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Complaint Category Distribution</h2>
        </div>
        <div ref="categoryWrapperRef" class="relative h-72 sm:h-64 lg:h-72 w-full min-w-0 flex justify-center">
          <canvas ref="categoryChartRef"></canvas>
        </div>
      </div>
    </section>

    <!-- Complex Data Tables Section -->
    <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-6 sm:mb-8">
      <!-- Department Performance -->
      <section class="xl:col-span-2 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0 flex flex-col">
        <div class="p-4 sm:p-6 border-b border-slate-100 flex items-center justify-between gap-3">
          <div class="flex items-center gap-2.5 min-w-0">
            <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
              <Building2 class="w-4 h-4" aria-hidden="true" />
            </div>
            <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight truncate">Department Performance</h2>
          </div>
          <button
            type="button"
            @click="router.push('/admin/departmentmanagement')"
            class="inline-flex items-center gap-1 text-xs sm:text-sm text-[#2563EB] font-semibold hover:text-[#1E40AF] hover:underline whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded-md px-1.5 py-1"
          >
            <span>View All</span>
            <ArrowRight class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
          </button>
        </div>

        <!-- Tablet & Desktop Table -->
        <div class="hidden md:block overflow-x-auto custom-scrollbar flex-1">
          <table class="w-full text-left border-collapse min-w-[620px]">
            <thead>
              <tr class="bg-slate-50/90 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                <th class="px-5 py-3.5 whitespace-nowrap">Department</th>
                <th class="px-4 py-3.5 text-center whitespace-nowrap">Complaints (Total/Pending)</th>
                <th class="px-4 py-3.5 text-center whitespace-nowrap">Avg. Resolution</th>
                <th class="px-4 py-3.5 text-center whitespace-nowrap">Score</th>
                <th class="px-5 py-3.5 text-right whitespace-nowrap">Actions</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 text-sm">
              <tr v-if="!departmentPerformance.length">
                <td colspan="5" class="px-6 py-12 text-center">
                  <div class="w-10 h-10 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-2.5">
                    <Building2 class="w-5 h-5" aria-hidden="true" />
                  </div>
                  <p class="text-sm font-medium text-slate-500">No complaint activity yet.</p>
                </td>
              </tr>
              <tr
                v-for="dept in departmentPerformance"
                :key="dept.name"
                class="hover:bg-slate-50/80 transition-colors"
              >
                <td class="px-5 py-3.5 font-semibold text-slate-900 whitespace-nowrap">
                  <div class="flex items-center gap-3">
                    <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                      <Building2 class="w-4 h-4" aria-hidden="true" />
                    </div>
                    <span>{{ dept.name }}</span>
                  </div>
                </td>
                <td class="px-4 py-3.5 text-center whitespace-nowrap tabular-nums">
                  <span class="text-slate-900 font-semibold">{{ dept.total }}</span>
                  <span class="text-slate-300 mx-1">/</span>
                  <span class="text-red-600 font-semibold">{{ dept.pending }}</span>
                </td>
                <td class="px-4 py-3.5 text-center text-slate-600 whitespace-nowrap tabular-nums">
                  {{ dept.avgTime }}
                </td>
                <td class="px-4 py-3.5 text-center whitespace-nowrap">
                  <span
                    :class="[
                      'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold tabular-nums ring-1 ring-inset',
                      dept.score >= 90
                        ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                        : 'bg-amber-50 text-amber-700 ring-amber-600/20'
                    ]"
                  >
                    {{ dept.score }}%
                  </span>
                </td>
                <td class="px-5 py-3.5 text-right whitespace-nowrap">
                  <button
                    type="button"
                    @click="router.push('/admin/departmentmanagement')"
                    class="px-3 py-1.5 min-h-[32px] text-xs font-semibold rounded-lg border border-slate-200 bg-white text-[#2563EB] hover:bg-blue-50 hover:border-blue-200 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    Manage
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Mobile Card List -->
        <div class="md:hidden divide-y divide-slate-100">
          <div v-if="!departmentPerformance.length" class="px-4 py-10 text-center">
            <div class="w-10 h-10 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mx-auto mb-2.5">
              <Building2 class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500">No complaint activity yet.</p>
          </div>
          <div
            v-for="dept in departmentPerformance"
            :key="dept.name"
            class="p-4 space-y-3"
          >
            <div class="flex items-start justify-between gap-2.5">
              <div class="flex items-center gap-2.5 min-w-0">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Building2 class="w-4 h-4" aria-hidden="true" />
                </div>
                <span class="font-semibold text-sm text-slate-900 leading-snug break-words">{{ dept.name }}</span>
              </div>
              <span
                :class="[
                  'inline-flex items-center px-2.5 py-0.5 rounded-full text-[11px] font-semibold tabular-nums shrink-0 ring-1 ring-inset',
                  dept.score >= 90
                    ? 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
                    : 'bg-amber-50 text-amber-700 ring-amber-600/20'
                ]"
              >
                {{ dept.score }}%
              </span>
            </div>
            <div class="flex items-center justify-between gap-3 pt-2 border-t border-slate-100 text-xs">
              <div class="space-y-0.5 min-w-0">
                <p class="text-slate-500">
                  <span class="font-semibold text-slate-900 tabular-nums">{{ dept.total }}</span>
                  <span class="text-slate-300 mx-1">/</span>
                  <span class="font-semibold text-red-600 tabular-nums">{{ dept.pending }}</span>
                </p>
                <p class="text-slate-500 tabular-nums">{{ dept.avgTime }}</p>
              </div>
              <button
                type="button"
                @click="router.push('/admin/departmentmanagement')"
                class="px-3 py-1.5 min-h-[34px] text-xs font-semibold rounded-lg border border-slate-200 bg-white text-[#2563EB] hover:bg-blue-50 hover:border-blue-200 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                Manage
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- System Alerts -->
      <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0 overflow-hidden">
        <div class="p-4 sm:p-6 border-b border-slate-100 flex items-center gap-2.5">
          <div class="w-8 h-8 rounded-lg bg-red-50 text-[#EF4444] ring-1 ring-inset ring-red-600/15 flex items-center justify-center shrink-0">
            <AlertTriangle class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">System Alerts</h2>
        </div>
        <div class="p-4 sm:p-6 flex-1 overflow-y-auto space-y-3 max-h-[400px] custom-scrollbar">
          <div v-if="!systemAlerts.length" class="text-center py-8 px-4 flex flex-col items-center justify-center h-full">
            <div class="w-11 h-11 rounded-xl bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center mb-3">
              <ShieldCheck class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500 leading-relaxed max-w-[220px]">
              No active alerts. Everything looks normal.
            </p>
          </div>
          <div
            v-for="alert in systemAlerts"
            :key="alert.id"
            :class="`p-4 rounded-xl border border-l-4 ${alert.borderClass} ${alert.bgClass}`"
          >
            <div class="flex justify-between items-start gap-2">
              <h4 :class="`font-semibold text-sm leading-snug break-words ${alert.textClass}`">
                {{ alert.title }}
              </h4>
              <span v-if="alert.time" class="text-[11px] text-slate-500 font-medium shrink-0 tabular-nums">
                {{ alert.time }}
              </span>
            </div>
            <p class="text-xs sm:text-sm mt-1 text-slate-600 leading-relaxed break-words">
              {{ alert.message }}
            </p>
          </div>
        </div>
      </section>
    </div>

    <!-- Approvals & Activity Log -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-2">
      <!-- Pending Approvals -->
      <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 overflow-hidden flex flex-col">
        <div class="p-4 sm:p-6 border-b border-slate-100 flex items-center gap-2.5">
          <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
            <UserCheck class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Pending Approvals</h2>
        </div>
        <div class="divide-y divide-slate-100 flex-1">
          <div v-if="!pendingApprovals.length" class="p-8 sm:p-10 text-center flex flex-col items-center justify-center h-full">
            <div class="w-11 h-11 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mb-3">
              <UserCheck class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500">No pending approvals.</p>
          </div>
          <div
            v-for="approval in pendingApprovals"
            :key="approval.id"
            class="p-4 sm:p-5 flex flex-col sm:flex-row lg:flex-col xl:flex-row sm:items-center lg:items-stretch xl:items-center justify-between hover:bg-slate-50/70 transition-colors gap-3.5"
          >
            <div class="flex items-center gap-3.5 min-w-0">
              <div class="w-10 h-10 rounded-xl bg-slate-100 ring-1 ring-inset ring-slate-500/10 flex items-center justify-center text-slate-600 shrink-0">
                <UserCog v-if="approval.type === 'Officer'" class="w-5 h-5" aria-hidden="true" />
                <FolderKanban v-else class="w-5 h-5" aria-hidden="true" />
              </div>
              <div class="min-w-0">
                <p class="font-semibold text-slate-900 text-sm leading-snug break-words">{{ approval.name }}</p>
                <p class="text-xs text-slate-500 mt-0.5 leading-snug break-words">
                  {{ approval.role }} • {{ approval.department || 'Not assigned' }}
                </p>
              </div>
            </div>
            <div class="flex gap-2 w-full sm:w-auto lg:w-full xl:w-auto shrink-0">
              <button
                type="button"
                @click="approveUser(approval.id)"
                :disabled="approval.busy"
                class="flex-1 sm:flex-initial lg:flex-1 xl:flex-initial justify-center px-3.5 py-2 min-h-[38px] text-xs font-semibold bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20 hover:bg-emerald-100 rounded-xl transition-colors flex items-center gap-1.5 disabled:opacity-50 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-emerald-500/40"
              >
                <CheckCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Approve</span>
              </button>
              <button
                type="button"
                @click="rejectUser(approval.id)"
                :disabled="approval.busy"
                class="flex-1 sm:flex-initial lg:flex-1 xl:flex-initial justify-center px-3.5 py-2 min-h-[38px] text-xs font-semibold bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20 hover:bg-red-100 rounded-xl transition-colors flex items-center gap-1.5 disabled:opacity-50 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
              >
                <XCircle class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Reject</span>
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- Platform Activity Timeline -->
      <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 overflow-hidden flex flex-col">
        <div class="p-4 sm:p-6 border-b border-slate-100 flex items-center gap-2.5">
          <div class="w-8 h-8 rounded-lg bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
            <History class="w-4 h-4" aria-hidden="true" />
          </div>
          <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">Recent Platform Activity</h2>
        </div>
        <div class="p-4 sm:p-6 flex-1 lg:max-h-[440px] lg:overflow-y-auto custom-scrollbar">
          <div v-if="!platformActivity.length" class="py-6 text-center flex flex-col items-center justify-center h-full">
            <div class="w-11 h-11 rounded-xl bg-slate-100 text-slate-400 flex items-center justify-center mb-3">
              <History class="w-5 h-5" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500">No recent activity.</p>
          </div>
          <div v-else class="relative border-l-2 border-slate-200/80 ml-2 space-y-5 py-1">
            <div
              v-for="activity in platformActivity"
              :key="activity.id"
              class="relative pl-5 min-w-0"
            >
              <span class="absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 border-[#2563EB] ring-4 ring-white"></span>
              <div class="flex flex-col sm:flex-row sm:justify-between sm:items-baseline gap-0.5 sm:gap-3 mb-1">
                <h4 class="text-sm font-semibold text-slate-900 leading-snug break-words">
                  {{ activity.action }}
                </h4>
                <span class="text-[11px] font-medium text-slate-400 whitespace-nowrap shrink-0 tabular-nums">
                  {{ activity.time }}
                </span>
              </div>
              <p class="text-xs sm:text-sm text-slate-500 leading-relaxed break-words">
                {{ activity.description }}
              </p>
            </div>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  Users, UserCog, HardHat, Building2, ClipboardList,
  CheckCircle, Megaphone, Activity, Server, Zap,
  AlertTriangle, ShieldCheck, XCircle, FolderKanban,
  Calendar, Clock, ArrowRight, TrendingUp, PieChart,
  History, UserCheck
} from 'lucide-vue-next';

const router = useRouter();

// Layout State
const isLoading = ref(true);

// Clock Logic
const currentTime = ref('');
const currentDate = ref('');
let timerInterval = null;

const updateClock = () => {
  const now = new Date();
  currentTime.value = now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
  currentDate.value = now.toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
};

// --- Top Stats: labels/icons are static, values come from the API ---
const STAT_META = [
  { key: 'total_citizens',   label: 'Total Citizens',   icon: Users,         colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  { key: 'total_officers',   label: 'Total Officers',   icon: UserCog,       colorClass: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',   textClass: 'text-[#1E40AF]' },
  { key: 'total_workers',    label: 'Total Workers',    icon: HardHat,       colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-[#F59E0B]' },
  { key: 'total_complaints', label: 'Total Complaints', icon: ClipboardList, colorClass: 'bg-red-50 ring-1 ring-inset ring-red-600/15',         textClass: 'text-[#EF4444]' },
  { key: 'resolved_today',   label: 'Resolved Today',   icon: CheckCircle,   colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-[#22C55E]' },
];
const topStats = ref(STAT_META.map(m => ({ ...m, value: '0', trend: '—', trendUp: true })));

// System Health has no real backing data source (no server/infra monitoring
// exists in this app) — kept as a static placeholder rather than fabricated.
const systemHealth = ref([
  { label: 'Server Status', value: 'Not monitored', statusColor: 'bg-slate-300' },
  { label: 'Database Status', value: 'Not monitored', statusColor: 'bg-slate-300' },
  { label: 'API Uptime', value: 'Not monitored', statusColor: 'bg-slate-300' },
  { label: 'Storage Usage', value: 'Not monitored', statusColor: 'bg-slate-300' },
  { label: 'Active Sessions', value: 'Not monitored', statusColor: 'bg-slate-300' },
  { label: 'Last Backup', value: 'Not monitored', statusColor: 'bg-slate-300' },
]);

const quickActions = ref([
  { label: 'Add Department', icon: Building2, route: '/admin/departmentmanagement' },
  { label: 'Approve Officers', icon: ShieldCheck, route: '/admin/officermanagement' },
  { label: 'Announcement', icon: Megaphone, route: '/admin/announcements' },
  { label: 'System Settings', icon: Server, route: '/admin/systemanalytics' },
]);

const departmentPerformance = ref([]);
const systemAlerts = ref([]);
const pendingApprovals = ref([]);
const platformActivity = ref([]);

const ALERT_STYLES = {
  critical: { borderClass: 'border-red-200/80 border-l-[#EF4444]', bgClass: 'bg-red-50/70', textClass: 'text-red-700' },
  warning:  { borderClass: 'border-amber-200/80 border-l-[#F59E0B]', bgClass: 'bg-amber-50/70', textClass: 'text-amber-700' },
  info:     { borderClass: 'border-blue-200/80 border-l-[#2563EB]', bgClass: 'bg-blue-50/70', textClass: 'text-[#1E40AF]' },
};

const formatRelativeTime = (isoString) => {
  if (!isoString) return '';
  const diffMs = Date.now() - new Date(isoString).getTime();
  const mins = Math.floor(diffMs / 60000);
  if (mins < 1) return 'Just now';
  if (mins < 60) return `${mins} min${mins > 1 ? 's' : ''} ago`;
  const hrs = Math.floor(mins / 60);
  if (hrs < 24) return `${hrs} hr${hrs > 1 ? 's' : ''} ago`;
  const days = Math.floor(hrs / 24);
  return `${days} day${days > 1 ? 's' : ''} ago`;
};

// --- Charts ---
const growthChartRef = ref(null);
const categoryChartRef = ref(null);
const categoryWrapperRef = ref(null);
let growthChart = null;
let categoryChart = null;
let categoryResizeObserver = null;

const getLegendPosition = () => {
  const width = categoryWrapperRef.value?.clientWidth || window.innerWidth;
  return width < 440 ? 'bottom' : 'right';
};

const initializeCharts = () => {
  if (growthChartRef.value) {
    growthChart = new Chart(growthChartRef.value, {
      type: 'line',
      data: {
        labels: [],
        datasets: [
          {
            label: 'New Citizens',
            data: [],
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37, 99, 235, 0.08)',
            borderWidth: 2.5,
            pointRadius: 3,
            pointHoverRadius: 5,
            pointBackgroundColor: '#FFFFFF',
            pointBorderWidth: 2,
            tension: 0.35,
            fill: true
          },
          {
            label: 'New Workers',
            data: [],
            borderColor: '#22C55E',
            backgroundColor: 'transparent',
            borderWidth: 2.5,
            pointRadius: 3,
            pointHoverRadius: 5,
            pointBackgroundColor: '#FFFFFF',
            pointBorderWidth: 2,
            tension: 0.35
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: {
            position: 'bottom',
            labels: {
              usePointStyle: true,
              boxWidth: 8,
              padding: 16,
              color: '#475569',
              font: { family: 'Inter, sans-serif', size: 12, weight: '500' }
            }
          },
          tooltip: {
            backgroundColor: '#0F172A',
            padding: 10,
            cornerRadius: 8,
            titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
            bodyFont: { family: 'Inter, sans-serif', size: 12 }
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            grid: { color: '#E2E8F0' },
            border: { display: false },
            ticks: {
              precision: 0,
              color: '#64748B',
              font: { family: 'Inter, sans-serif', size: 11 }
            }
          },
          x: {
            grid: { display: false },
            border: { display: false },
            ticks: {
              color: '#64748B',
              font: { family: 'Inter, sans-serif', size: 11 },
              maxRotation: 0,
              autoSkipPadding: 8
            }
          }
        }
      }
    });
  }

  if (categoryChartRef.value) {
    categoryChart = new Chart(categoryChartRef.value, {
      type: 'doughnut',
      data: {
        labels: [],
        datasets: [{
          data: [],
          backgroundColor: ['#2563EB', '#1E40AF', '#F59E0B', '#EF4444', '#22C55E', '#94A3B8', '#A855F7', '#EC4899', '#14B8A6'],
          borderColor: '#FFFFFF',
          borderWidth: 2,
          hoverOffset: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '68%',
        plugins: {
          legend: {
            position: getLegendPosition(),
            labels: {
              usePointStyle: true,
              boxWidth: 8,
              padding: 12,
              color: '#475569',
              font: { family: 'Inter, sans-serif', size: 12, weight: '500' }
            }
          },
          tooltip: {
            backgroundColor: '#0F172A',
            padding: 10,
            cornerRadius: 8,
            titleFont: { family: 'Inter, sans-serif', size: 12, weight: '600' },
            bodyFont: { family: 'Inter, sans-serif', size: 12 }
          }
        }
      }
    });

    if (typeof ResizeObserver !== 'undefined' && categoryWrapperRef.value) {
      categoryResizeObserver = new ResizeObserver(() => {
        if (!categoryChart) return;
        const nextPos = getLegendPosition();
        if (categoryChart.options.plugins.legend.position !== nextPos) {
          categoryChart.options.plugins.legend.position = nextPos;
          categoryChart.update('none');
        }
      });
      categoryResizeObserver.observe(categoryWrapperRef.value);
    }
  }
};

const fetchDashboard = async () => {
  isLoading.value = true;
  try {
    const token = localStorage.getItem('token');
    const { data } = await axios.get('http://127.0.0.1:5000/api/admin/dashboard', {
      headers: { Authorization: `Bearer ${token}` }
    });

    topStats.value = STAT_META.map(m => {
      const s = data.top_stats[m.key] || { value: 0, trend_pct: null };
      return {
        ...m,
        value: s.value.toLocaleString(),
        trend: s.trend_pct == null ? '—' : `${s.trend_pct >= 0 ? '+' : ''}${s.trend_pct}%`,
        trendUp: s.trend_pct == null ? true : s.trend_pct >= 0,
      };
    });

    departmentPerformance.value = data.department_performance || [];

    systemAlerts.value = (data.alerts || []).map((a, idx) => ({
      id: idx,
      title: a.title,
      message: a.message,
      time: '',
      ...(ALERT_STYLES[a.severity] || ALERT_STYLES.info),
    }));

    pendingApprovals.value = (data.pending_approvals || []).map(a => ({
      ...a, type: a.role, busy: false,
    }));

    platformActivity.value = (data.platform_activity || []).map(a => ({
      ...a, time: formatRelativeTime(a.created_at),
    }));

    if (growthChart && data.growth_chart) {
      growthChart.data.labels = data.growth_chart.labels;
      growthChart.data.datasets[0].data = data.growth_chart.new_citizens;
      growthChart.data.datasets[1].data = data.growth_chart.new_workers;
      growthChart.update();
    }
    if (categoryChart && data.category_breakdown) {
      categoryChart.data.labels = Object.keys(data.category_breakdown);
      categoryChart.data.datasets[0].data = Object.values(data.category_breakdown);
      categoryChart.update();
    }
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    console.error('Admin dashboard fetch error:', err);
  } finally {
    isLoading.value = false;
  }
};

const approveUser = async (userId) => {
  const target = pendingApprovals.value.find(a => a.id === userId);
  if (target) target.busy = true;
  try {
    const token = localStorage.getItem('token');
    await axios.patch(`http://127.0.0.1:5000/api/admin/users/${userId}/approve`, {}, {
      headers: { Authorization: `Bearer ${token}` }
    });
    pendingApprovals.value = pendingApprovals.value.filter(a => a.id !== userId);
  } catch (err) {
    console.error('Approve failed:', err);
    if (target) target.busy = false;
  }
};

const rejectUser = async (userId) => {
  const target = pendingApprovals.value.find(a => a.id === userId);
  if (target) target.busy = true;
  try {
    const token = localStorage.getItem('token');
    await axios.patch(`http://127.0.0.1:5000/api/admin/users/${userId}/reject`, {}, {
      headers: { Authorization: `Bearer ${token}` }
    });
    pendingApprovals.value = pendingApprovals.value.filter(a => a.id !== userId);
  } catch (err) {
    console.error('Reject failed:', err);
    if (target) target.busy = false;
  }
};

onMounted(() => {
  updateClock();
  timerInterval = setInterval(updateClock, 1000);
  initializeCharts();
  fetchDashboard();
});

onUnmounted(() => {
  if (timerInterval) clearInterval(timerInterval);
  if (categoryResizeObserver) categoryResizeObserver.disconnect();
  if (growthChart) growthChart.destroy();
  if (categoryChart) categoryChart.destroy();
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Custom Scrollbars */
.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #CBD5E1;
  border-radius: 999px;
}
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: #94A3B8;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}
</style>