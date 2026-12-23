<template>
  <!-- Main Content Area -->
  <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0 font-sans">
    <!-- Scrollable Content -->
    <main class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
      <div class="max-w-[1400px] mx-auto">
        <!-- Header & Breadcrumbs -->
        <header class="mb-6 sm:mb-7 flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div class="min-w-0">
            <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
              <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
              <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
              <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Officer Management</span>
              <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
              <span class="text-slate-900 font-semibold">Officer Details</span>
            </nav>
            <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
              Officer Details
            </h1>
            <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
              View complete officer information, department assignments, performance, and administrative history.
            </p>
          </div>
          <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 self-start md:self-auto max-w-full sm:shrink-0">
            <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
              <Calendar class="w-3.5 h-3.5" aria-hidden="true" />
            </div>
            <span class="text-xs sm:text-sm font-medium text-slate-700 leading-snug tabular-nums">{{ currentDate }}</span>
          </div>
        </header>

        <!-- Error banner (only for real fetch failures, not the no-id picker state) -->
        <div
          v-if="errorMessage"
          role="alert"
          class="mb-6 p-4 bg-red-50/90 border border-red-200/90 rounded-2xl shadow-[0_1px_2px_rgba(220,38,38,0.05)] text-red-700 text-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3"
        >
          <div class="flex items-start sm:items-center gap-2.5 min-w-0">
            <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5 sm:mt-0" aria-hidden="true" />
            <span class="font-medium break-words">{{ errorMessage }}</span>
          </div>
          <button
            type="button"
            @click="fetchOfficer"
            class="self-start sm:self-auto inline-flex items-center gap-1.5 px-3.5 py-2 min-h-[36px] bg-white border border-red-200/90 text-red-700 hover:bg-red-100/70 rounded-xl text-xs sm:text-sm font-semibold transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
          >
            <RotateCcw class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
            <span>Retry</span>
          </button>
        </div>

        <!-- No officer selected: pick one from the roster instead of dead-ending -->
        <template v-else-if="!route.params.id">
          <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 mb-5 sm:mb-6">
            <div class="relative">
              <Search class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
              <input
                v-model="pickerSearch"
                type="text"
                placeholder="Search officers by name, email, or department…"
                class="w-full pl-10 pr-4 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
              />
            </div>
          </div>

          <div
            v-if="isPickerLoading"
            class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
          >
            <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
            <p class="text-sm font-medium">Loading officers…</p>
          </div>

          <div
            v-else-if="filteredPickerOfficers.length"
            class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 divide-y divide-slate-100 overflow-hidden"
          >
            <button
              v-for="o in filteredPickerOfficers"
              :key="o.id"
              type="button"
              @click="router.push(`/admin/officerdetails/${o.id}`)"
              class="w-full flex items-center gap-3.5 sm:gap-4 p-4 sm:px-5 hover:bg-slate-50/80 transition-colors text-left group focus-visible:outline-none focus-visible:bg-blue-50/40 focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/30"
            >
              <img
                :src="o.avatar"
                :alt="o.name"
                class="w-11 h-11 rounded-full object-cover ring-2 ring-white shadow-sm bg-slate-200 shrink-0"
              />
              <div class="flex-1 min-w-0 flex flex-col min-[440px]:flex-row min-[440px]:items-center min-[440px]:justify-between gap-2">
                <div class="min-w-0">
                  <p class="font-semibold text-sm sm:text-[15px] text-slate-900 truncate group-hover:text-[#2563EB] transition-colors">
                    {{ o.name }}
                  </p>
                  <p class="text-xs text-slate-500 truncate mt-0.5">
                    {{ o.designation }} · {{ o.department }}
                  </p>
                </div>
                <div class="flex items-center gap-2.5 shrink-0">
                  <span
                    :class="[
                      'inline-flex items-center gap-1.5 text-[10px] font-semibold uppercase tracking-wide px-2.5 py-0.5 rounded-full shrink-0',
                      o.status === 'Active'
                        ? 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20'
                        : o.status === 'Suspended'
                          ? 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20'
                          : 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20'
                    ]"
                  >
                    <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                    {{ o.status }}
                  </span>
                  <span class="hidden min-[440px]:inline-flex p-1.5 rounded-lg text-slate-300 group-hover:text-[#2563EB] group-hover:bg-blue-50 transition-colors">
                    <Eye class="w-4 h-4" aria-hidden="true" />
                  </span>
                </div>
              </div>
              <Eye class="w-4 h-4 text-slate-300 group-hover:text-[#2563EB] transition-colors shrink-0 min-[440px]:hidden" aria-hidden="true" />
            </button>
          </div>

          <div
            v-else
            class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-14 sm:py-16 px-6 text-center"
          >
            <div class="w-12 h-12 rounded-2xl bg-slate-100 ring-1 ring-inset ring-slate-500/10 flex items-center justify-center mx-auto mb-3.5 text-slate-400">
              <Search class="w-6 h-6" aria-hidden="true" />
            </div>
            <p class="text-sm font-medium text-slate-500 break-words">No officers match "{{ pickerSearch }}".</p>
          </div>
        </template>

        <!-- Loading state -->
        <div
          v-else-if="isLoading"
          class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 py-16 px-6 flex flex-col items-center justify-center gap-3 text-slate-500"
        >
          <div class="w-8 h-8 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
          <p class="text-sm font-medium">Loading officer details…</p>
        </div>

        <template v-else-if="officer.id">
          <!-- Officer Profile Card (Hero Section) -->
          <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 lg:p-8 mb-5 sm:mb-6 relative overflow-hidden flex flex-col xl:flex-row gap-6 xl:gap-8 items-start xl:items-center justify-between">
            <div class="absolute -top-4 -right-4 p-4 opacity-[0.035] text-slate-900 pointer-events-none select-none" aria-hidden="true">
              <BadgeCheck class="w-44 h-44 sm:w-52 sm:h-52" />
            </div>

            <div class="flex flex-col sm:flex-row items-center sm:items-start gap-5 sm:gap-6 relative z-10 w-full xl:w-auto text-center sm:text-left min-w-0">
              <div class="relative shrink-0">
                <img
                  :src="officer.avatar"
                  :alt="officer.name"
                  class="w-24 h-24 sm:w-28 sm:h-28 rounded-2xl object-cover ring-4 ring-slate-100 shadow-sm bg-slate-200"
                />
                <div
                  class="absolute -bottom-1 -right-1 w-6 h-6 sm:w-7 sm:h-7 bg-emerald-500 ring-4 ring-white rounded-full shadow-sm"
                  title="Online"
                ></div>
              </div>

              <div class="flex-1 min-w-0">
                <div class="flex flex-col sm:flex-row sm:items-center gap-2 sm:gap-3">
                  <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight leading-snug break-words">
                    {{ officer.name }}
                  </h2>
                  <span
                    :class="[
                      'px-2.5 py-0.5 text-[11px] font-semibold uppercase tracking-wide rounded-full inline-flex items-center gap-1.5 w-max mx-auto sm:mx-0 shrink-0',
                      getStatusBadge(officer.status)
                    ]"
                  >
                    <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                    {{ officer.status }}
                  </span>
                </div>

                <p class="text-[#2563EB] font-semibold text-sm sm:text-[15px] mt-1 leading-snug break-words">
                  {{ officer.designation }} • {{ officer.department }}
                </p>

                <div class="flex flex-wrap items-center justify-center sm:justify-start gap-y-2 gap-x-4 text-xs sm:text-sm text-slate-500 mt-3.5">
                  <span class="inline-flex items-center gap-1.5 font-mono text-xs font-semibold text-slate-700 bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2 py-0.5 rounded-md">
                    <BadgeCheck class="w-3.5 h-3.5 text-[#2563EB] shrink-0" aria-hidden="true" />
                    <span>{{ officer.empId }}</span>
                  </span>
                  <span class="inline-flex items-center gap-1.5 min-w-0 max-w-full">
                    <Mail class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span class="break-all">{{ officer.email }}</span>
                  </span>
                  <span class="inline-flex items-center gap-1.5 tabular-nums">
                    <Phone class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>{{ officer.phone }}</span>
                  </span>
                  <span class="inline-flex items-center gap-1.5 tabular-nums">
                    <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>Joined {{ officer.joinedDate }} ({{ officer.experience }})</span>
                  </span>
                </div>
              </div>
            </div>

            <div class="grid grid-cols-1 min-[360px]:grid-cols-2 sm:grid-cols-4 xl:grid-cols-2 gap-2.5 sm:gap-3 w-full xl:w-[300px] relative z-10 shrink-0">
              <button
                type="button"
                class="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 min-h-[42px] bg-white hover:bg-slate-50 hover:border-slate-300 text-slate-700 border border-slate-200 rounded-xl text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                <Pencil class="w-4 h-4 shrink-0 text-slate-500" aria-hidden="true" />
                <span>Edit Profile</span>
              </button>
              <button
                type="button"
                @click="goToTransfer"
                class="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 min-h-[42px] bg-[#2563EB] hover:bg-[#1E40AF] text-white rounded-xl text-xs sm:text-sm font-semibold transition-colors shadow-sm whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <RefreshCw class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>Transfer</span>
              </button>
              <button
                type="button"
                @click="toggleSuspension"
                :disabled="isSubmitting"
                :class="officer.status === 'Active'
                  ? 'bg-red-50 hover:bg-red-100/80 text-red-700 ring-1 ring-inset ring-red-600/20 focus-visible:ring-red-500/40'
                  : 'bg-emerald-50 hover:bg-emerald-100/80 text-emerald-700 ring-1 ring-inset ring-emerald-600/20 focus-visible:ring-emerald-500/40'"
                class="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 min-h-[42px] rounded-xl text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2"
              >
                <span v-if="isSubmitting" class="w-4 h-4 rounded-full border-2 border-current/30 border-t-current animate-spin shrink-0" aria-hidden="true"></span>
                <component v-else :is="officer.status === 'Active' ? UserX : UserCheck" class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>{{ officer.status === 'Active' ? 'Suspend' : 'Reactivate' }}</span>
              </button>
              <button
                type="button"
                class="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 min-h-[42px] bg-amber-50 hover:bg-amber-100/80 text-amber-800 ring-1 ring-inset ring-amber-600/20 rounded-xl text-xs sm:text-sm font-semibold transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-500/40"
              >
                <Key class="w-4 h-4 shrink-0 text-amber-600" aria-hidden="true" />
                <span>Reset Access</span>
              </button>
            </div>
          </section>

          <!-- Top Statistics Grid -->
          <section class="mb-5 sm:mb-6 grid grid-cols-2 sm:grid-cols-4 min-[1360px]:grid-cols-8 gap-3 sm:gap-3.5" aria-label="Officer statistics">
            <div
              v-for="(stat, index) in topStats"
              :key="index"
              class="bg-white p-3.5 sm:p-4 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col items-center text-center group hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 min-w-0"
            >
              <div :class="['w-9 h-9 rounded-xl flex items-center justify-center mb-2.5 group-hover:scale-105 transition-transform duration-200 shrink-0', stat.colorClass]">
                <component :is="stat.icon" class="w-[18px] h-[18px]" :class="stat.textClass" aria-hidden="true" />
              </div>
              <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight leading-none tabular-nums mb-1.5">
                {{ stat.value }}
              </h3>
              <span class="text-[10px] sm:text-[11px] text-slate-500 font-semibold uppercase tracking-wide leading-snug break-words">
                {{ stat.label }}
              </span>
            </div>
          </section>

          <!-- Charts Section (Doughnut & Line) -->
          <section class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <div class="xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <ClipboardList class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Complaint Statistics</h3>
              </div>
              <div class="relative h-64 w-full min-w-0 flex justify-center">
                <canvas ref="doughnutChartRef"></canvas>
              </div>
            </div>

            <div class="xl:col-span-2 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
              <div class="flex items-center gap-2.5 mb-4 sm:mb-5">
                <div class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0">
                  <TrendingUp class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Monthly Performance Trends</h3>
              </div>
              <div class="relative h-64 w-full min-w-0">
                <canvas ref="lineChartRef"></canvas>
              </div>
            </div>
          </section>

          <!-- 3-Column Split: Information, Department, Security -->
          <section class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Officer Information -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <User class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Personal Details</h3>
              </div>
              <ul class="divide-y divide-slate-100 text-sm">
                <li class="flex justify-between items-baseline gap-3 py-2.5">
                  <span class="text-slate-500 shrink-0">Full Name</span>
                  <span class="font-medium text-slate-900 text-right break-words">{{ personal.name }}</span>
                </li>
                <li class="flex justify-between items-baseline gap-3 py-2.5">
                  <span class="text-slate-500 shrink-0">Gender</span>
                  <span class="font-medium text-slate-900 text-right break-words">{{ personal.gender }}</span>
                </li>
                <li class="flex flex-col pt-3">
                  <span class="text-xs font-medium text-slate-500 mb-1">Address</span>
                  <span class="font-medium text-slate-900 leading-relaxed break-words">
                    {{ personal.address }}<template v-if="personal.city">, {{ personal.city }}, {{ personal.state }} - {{ personal.pin }}</template>
                  </span>
                </li>
              </ul>
            </div>

            <!-- Department Information -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 flex flex-col">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Building2 class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Department Details</h3>
              </div>
              <ul class="divide-y divide-slate-100 text-sm mb-5 flex-1">
                <li class="flex justify-between items-baseline gap-3 py-2.5">
                  <span class="text-slate-500 shrink-0">Current Dept</span>
                  <span class="font-bold text-[#2563EB] text-right break-words">{{ dept.name }}</span>
                </li>
                <li class="flex justify-between items-baseline gap-3 py-2.5">
                  <span class="text-slate-500 shrink-0">Dept Head</span>
                  <span class="font-medium text-slate-900 text-right break-words">{{ dept.head || 'Unassigned' }}</span>
                </li>
                <li class="flex justify-between items-baseline gap-3 py-2.5">
                  <span class="text-slate-500 shrink-0">Code &amp; Since</span>
                  <span class="font-medium text-slate-900 text-right tabular-nums break-words">{{ dept.code }} • {{ dept.since }}</span>
                </li>
                <li class="flex justify-between items-baseline gap-3 pt-2.5">
                  <span class="text-slate-500 shrink-0">Status</span>
                  <span class="font-medium text-slate-900 text-right">{{ dept.status }}</span>
                </li>
              </ul>
              <button
                type="button"
                @click="router.push('/admin/departmentmanagement')"
                class="w-full py-2.5 px-4 min-h-[40px] bg-blue-50/90 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 hover:bg-blue-100/80 rounded-xl text-xs sm:text-sm font-semibold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              >
                View Department Dashboard
              </button>
            </div>

            <!-- Security Information -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0 md:col-span-2 xl:col-span-1">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-indigo-50 text-[#1E40AF] ring-1 ring-inset ring-indigo-600/15 flex items-center justify-center shrink-0">
                  <ShieldCheck class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Security &amp; Access</h3>
              </div>
              <div class="p-4 rounded-xl bg-slate-50/80 border border-slate-200/70 text-sm">
                <span class="block text-xs font-semibold text-slate-500 uppercase tracking-wider mb-1.5">Last Login</span>
                <div v-if="lastLogin" class="space-y-1">
                  <p class="font-semibold text-slate-900 tabular-nums break-words">{{ lastLogin.at }}</p>
                  <p class="inline-block font-mono text-xs text-slate-500 bg-white border border-slate-200/80 px-2 py-0.5 rounded-md break-all">
                    (IP: {{ lastLogin.ip }})
                  </p>
                </div>
                <span v-else class="font-medium text-slate-400">No login recorded yet</span>
              </div>
            </div>
          </section>

          <!-- 2-Column Split: Performance Bars & Worker Summary -->
          <section class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Officer Performance -->
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-5">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <TrendingUp class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Officer Performance</h3>
              </div>
              <div class="space-y-5">
                <div v-for="(bar, index) in performanceBars" :key="index">
                  <div class="flex justify-between items-baseline gap-3 text-sm mb-2">
                    <span class="font-medium text-slate-700 break-words">{{ bar.label }}</span>
                    <span class="font-bold text-slate-900 tabular-nums shrink-0">{{ bar.value }}%</span>
                  </div>
                  <div class="w-full bg-slate-100 rounded-full h-2.5 overflow-hidden">
                    <div
                      :class="['h-2.5 rounded-full transition-all duration-500 ease-out', bar.color]"
                      :style="{ width: `${Math.min(100, Math.max(0, Number(bar.value) || 0))}%` }"
                    ></div>
                  </div>
                </div>
              </div>
            </div>

            <!-- Worker Management & Insights Split -->
            <div class="flex flex-col gap-5 sm:gap-6 min-w-0">
              <!-- Worker Summary -->
              <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex-1 min-w-0">
                <div class="flex justify-between items-center gap-3 mb-4">
                  <div class="flex items-center gap-2.5 min-w-0">
                    <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                      <Users class="w-4 h-4" aria-hidden="true" />
                    </div>
                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider truncate">Worker Management</h3>
                  </div>
                  <button
                    type="button"
                    class="text-[#2563EB] text-xs font-semibold hover:text-[#1E40AF] hover:underline shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded"
                  >
                    View All
                  </button>
                </div>
                <div class="grid grid-cols-2 min-[520px]:grid-cols-4 lg:grid-cols-2 xl:grid-cols-4 gap-2.5 sm:gap-3">
                  <div class="p-3 bg-slate-50/80 border border-slate-200/70 rounded-xl text-center min-w-0">
                    <p class="text-[11px] font-medium text-slate-500 mb-1 leading-snug">Assigned</p>
                    <p class="text-lg font-bold text-slate-900 tabular-nums">{{ workerSummary.assigned }}</p>
                  </div>
                  <div class="p-3 bg-emerald-50/70 border border-emerald-200/70 rounded-xl text-center min-w-0">
                    <p class="text-[11px] font-medium text-emerald-700 mb-1 leading-snug">Active Now</p>
                    <p class="text-lg font-bold text-emerald-700 tabular-nums">{{ workerSummary.active }}</p>
                  </div>
                  <div class="p-3 bg-slate-50/80 border border-slate-200/70 rounded-xl text-center min-w-0">
                    <p class="text-[11px] font-medium text-slate-500 mb-1 leading-snug">Completed</p>
                    <p class="text-lg font-bold text-slate-900 tabular-nums">{{ workerSummary.completed }}</p>
                  </div>
                  <div class="p-3 bg-amber-50/80 border border-amber-200/70 rounded-xl text-center min-w-0">
                    <p class="text-[11px] font-medium text-amber-700 mb-1 leading-snug">Pending App.</p>
                    <p class="text-lg font-bold text-amber-700 tabular-nums">{{ workerSummary.pending }}</p>
                  </div>
                </div>
              </div>

              <!-- Quick Insights -->
              <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex-1 min-w-0">
                <div class="flex items-center gap-2.5 mb-4">
                  <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                    <Lightbulb class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Quick Insights</h3>
                </div>
                <div class="grid grid-cols-1 min-[360px]:grid-cols-2 gap-3">
                  <div class="p-3.5 bg-blue-50/70 border border-blue-100/90 rounded-xl min-w-0">
                    <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-1">Best Month</p>
                    <p class="font-bold text-[#2563EB] text-sm tabular-nums break-words">{{ quickInsights.bestMonth || 'N/A' }}</p>
                  </div>
                  <div class="p-3.5 bg-blue-50/70 border border-blue-100/90 rounded-xl min-w-0">
                    <p class="text-[11px] font-semibold text-slate-500 uppercase tracking-wider mb-1">Fastest Res.</p>
                    <p class="font-bold text-[#2563EB] text-sm tabular-nums break-words">{{ quickInsights.fastestResolution || 'N/A' }}</p>
                  </div>
                </div>
              </div>
            </div>
          </section>

          <!-- Complex Grid: Recent Complaints Table & Timelines -->
          <section class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Recent Complaint Activity -->
            <div class="xl:col-span-2 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden flex flex-col min-w-0">
              <div class="px-4 sm:px-5 py-4 border-b border-slate-100 flex justify-between items-center gap-3 bg-slate-50/70">
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Recent Complaint Activity</h3>
                <button
                  type="button"
                  class="text-xs sm:text-sm text-[#2563EB] font-semibold hover:text-[#1E40AF] hover:underline shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded"
                >
                  View All
                </button>
              </div>

              <!-- Desktop & Tablet Table -->
              <div class="hidden md:block overflow-x-auto custom-scrollbar">
                <table class="w-full text-left border-collapse min-w-[580px]">
                  <thead>
                    <tr class="bg-slate-50/50 text-slate-500 text-[11px] uppercase tracking-wider border-b border-slate-200/80">
                      <th class="px-5 py-3.5 font-semibold whitespace-nowrap">ID &amp; Category</th>
                      <th class="px-4 py-3.5 font-semibold whitespace-nowrap">Priority</th>
                      <th class="px-4 py-3.5 font-semibold whitespace-nowrap">Status</th>
                      <th class="px-4 py-3.5 font-semibold whitespace-nowrap">Worker</th>
                      <th class="px-5 py-3.5 font-semibold whitespace-nowrap text-right">Action</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 text-sm">
                    <tr v-if="recentComplaints.length === 0">
                      <td colspan="5" class="px-6 py-12 text-center text-slate-400 font-medium">
                        No complaints assigned yet.
                      </td>
                    </tr>
                    <tr
                      v-for="comp in recentComplaints"
                      :key="comp.id"
                      class="hover:bg-slate-50/80 transition-colors"
                    >
                      <td class="px-5 py-3.5">
                        <p class="font-mono font-semibold text-slate-900 text-[13px]">{{ comp.id }}</p>
                        <p class="text-xs text-slate-500 mt-0.5">{{ comp.category }}</p>
                      </td>
                      <td class="px-4 py-3.5 whitespace-nowrap">
                        <span :class="['inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide', getPriorityClass(comp.priority)]">
                          <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                          {{ comp.priority }}
                        </span>
                      </td>
                      <td class="px-4 py-3.5 text-slate-700 font-medium whitespace-nowrap">{{ comp.status }}</td>
                      <td class="px-4 py-3.5 whitespace-nowrap">
                        <span v-if="comp.worker" class="text-slate-700">{{ comp.worker }}</span>
                        <span v-else class="text-slate-400 italic text-[13px]">Unassigned</span>
                      </td>
                      <td class="px-5 py-3.5 text-right whitespace-nowrap">
                        <button
                          type="button"
                          aria-label="View complaint"
                          class="p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center text-slate-400 hover:text-[#2563EB] hover:bg-blue-50 rounded-lg transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                        >
                          <Eye class="w-4 h-4" />
                        </button>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>

              <!-- Mobile Card List -->
              <div class="md:hidden divide-y divide-slate-100">
                <div v-if="recentComplaints.length === 0" class="px-4 py-12 text-center text-sm text-slate-400 font-medium">
                  No complaints assigned yet.
                </div>
                <article
                  v-for="comp in recentComplaints"
                  :key="comp.id"
                  class="p-4 space-y-2.5 min-w-0"
                >
                  <div class="flex items-start justify-between gap-2.5">
                    <div class="min-w-0">
                      <p class="font-mono font-semibold text-sm text-slate-900 break-all">{{ comp.id }}</p>
                      <p class="text-xs text-slate-500 mt-0.5 break-words">{{ comp.category }}</p>
                    </div>
                    <span :class="['inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide shrink-0', getPriorityClass(comp.priority)]">
                      <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                      {{ comp.priority }}
                    </span>
                  </div>
                  <div class="flex items-center justify-between gap-3 pt-1">
                    <div class="text-xs text-slate-600 space-y-0.5 min-w-0">
                      <p><span class="text-slate-400 font-medium">Status:</span> <span class="font-semibold text-slate-800">{{ comp.status }}</span></p>
                      <p>
                        <span class="text-slate-400 font-medium">Worker:</span>
                        <span v-if="comp.worker" class="ml-1 text-slate-700 font-medium break-words">{{ comp.worker }}</span>
                        <span v-else class="ml-1 text-slate-400 italic">Unassigned</span>
                      </p>
                    </div>
                    <button
                      type="button"
                      aria-label="View complaint"
                      class="p-2 min-h-[38px] min-w-[38px] inline-flex items-center justify-center bg-blue-50/80 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 rounded-xl hover:bg-blue-100/80 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                    >
                      <Eye class="w-4 h-4" />
                    </button>
                  </div>
                </article>
              </div>
            </div>

            <!-- Administrative Activities Timeline -->
            <div class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-w-0 overflow-hidden">
              <div class="px-4 sm:px-5 py-4 border-b border-slate-100 bg-slate-50/70">
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Administrative History</h3>
              </div>
              <div class="p-4 sm:p-6 flex-1 overflow-y-auto max-h-[400px] custom-scrollbar">
                <p v-if="adminActivities.length === 0" class="text-sm text-slate-400 text-center py-8 font-medium">
                  No administrative actions recorded yet.
                </p>
                <div v-else class="relative border-l-2 border-slate-200/80 ml-2 space-y-5 py-1">
                  <div v-for="act in adminActivities" :key="act.id" class="relative pl-5 min-w-0">
                    <span class="absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 border-[#2563EB] ring-4 ring-white"></span>
                    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-baseline gap-0.5 sm:gap-3 mb-0.5">
                      <h4 class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ act.action }}</h4>
                      <span class="text-[11px] font-medium text-slate-400 whitespace-nowrap shrink-0 tabular-nums">{{ act.date }}</span>
                    </div>
                    <p class="text-xs text-[#2563EB] font-semibold mt-1 break-words">By: {{ act.admin }}</p>
                  </div>
                </div>
              </div>
            </div>
          </section>

          <!-- Citizen Feedback -->
          <section class="grid grid-cols-1 lg:grid-cols-2 gap-5 sm:gap-6 mb-2">
            <div class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
              <div class="flex items-center gap-2.5 mb-4">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <MessageSquare class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Citizen Feedback</h3>
              </div>

              <div class="flex items-center gap-4 mb-5 p-4 bg-slate-50/80 rounded-xl border border-slate-200/70">
                <div class="text-3xl font-bold text-[#2563EB] tracking-tight tabular-nums leading-none">
                  {{ feedbackSummary.rating ?? 'N/A' }}
                </div>
                <div class="min-w-0">
                  <div class="flex items-center gap-0.5 text-amber-400" aria-hidden="true">
                    <Star class="w-4 h-4 fill-current" v-for="i in 4" :key="i" />
                    <StarHalf class="w-4 h-4 fill-current" />
                  </div>
                  <p class="text-xs font-medium text-slate-500 mt-1.5 tabular-nums">
                    Based on {{ feedbackSummary.totalReviews }} reviews
                  </p>
                </div>
              </div>

              <div class="space-y-3">
                <p v-if="recentFeedbacks.length === 0" class="text-sm text-slate-400 text-center py-4 font-medium">
                  No feedback received yet.
                </p>
                <article
                  v-for="(fb, i) in recentFeedbacks"
                  :key="i"
                  class="p-3.5 border border-slate-200/70 bg-white hover:border-slate-300/80 rounded-xl transition-colors min-w-0"
                >
                  <div class="flex justify-between items-baseline gap-3 mb-1">
                    <p class="text-sm font-semibold text-slate-900 truncate">{{ fb.name }}</p>
                    <span class="text-[11px] font-medium text-slate-400 whitespace-nowrap shrink-0 tabular-nums">{{ fb.date }}</span>
                  </div>
                  <p class="text-xs sm:text-sm text-slate-600 leading-relaxed line-clamp-2 break-words">
                    "{{ fb.comment }}"
                  </p>
                </article>
              </div>
            </div>
          </section>
        </template>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch, nextTick } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import axios from 'axios';
import Chart from 'chart.js/auto';

// Icons
import {
  BadgeCheck, Calendar, Mail, Phone, Pencil, RefreshCw, UserX, UserCheck, Key,
  ClipboardList, CheckCircle, Clock, Users, Building2, User,
  ShieldCheck, TrendingUp, Eye, Activity, Search,
  MessageSquare, Star, StarHalf, Lightbulb,
  ChevronRight, AlertTriangle, RotateCcw
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const route = useRoute();
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

// View State
const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
const isLoading = ref(true);
const errorMessage = ref('');
const isSubmitting = ref(false);

// --- Live data — populated from GET /api/admin/officers/:id ---
const officer = ref({});
const topStats = ref([]);
const personal = ref({});
const dept = ref({});
const lastLogin = ref(null);
const workerSummary = ref({ total: 0, active: 0, completed: 0, pending: 0 });
const performanceBars = ref([]);
const recentComplaints = ref([]);
const adminActivities = ref([]);
const feedbackSummary = ref({ rating: null, totalReviews: 0 });
const recentFeedbacks = ref([]);
const quickInsights = ref({ bestMonth: null, fastestResolution: null });
const statusBreakdown = ref({});
const monthlyTrend = ref([]);

// --- Officer picker — shown when this page is opened with no :id ---
const isPickerLoading = ref(false);
const pickerSearch = ref('');
const pickerOfficers = ref([]);

const fetchPickerOfficers = async () => {
  isPickerLoading.value = true;
  try {
    const { data } = await axios.get(`${API_BASE}/officers`, authHeaders());
    pickerOfficers.value = data.officers;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else errorMessage.value = err.response?.data?.message || 'Failed to load officer list.';
  } finally {
    isPickerLoading.value = false;
  }
};

const filteredPickerOfficers = computed(() => {
  const q = pickerSearch.value.trim().toLowerCase();
  if (!q) return pickerOfficers.value;
  return pickerOfficers.value.filter(o =>
    o.name.toLowerCase().includes(q) ||
    o.email.toLowerCase().includes(q) ||
    (o.department || '').toLowerCase().includes(q)
  );
});

const STAT_META = {
  total_managed: { label: 'Total Managed', icon: ClipboardList, colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  resolved:      { label: 'Resolved',      icon: CheckCircle,   colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  pending:       { label: 'Pending',       icon: Clock,         colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-amber-600' },
  avg_time:      { label: 'Avg Time',      icon: Activity,      colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   textClass: 'text-purple-600' },
  satisfaction:  { label: 'Satisfaction',  icon: Star,          colorClass: 'bg-amber-50 ring-1 ring-inset ring-amber-600/15',     textClass: 'text-amber-600' },
  workers:       { label: 'Workers',       icon: Users,         colorClass: 'bg-indigo-50 ring-1 ring-inset ring-indigo-600/15',   textClass: 'text-[#1E40AF]' },
  dept_rank:     { label: 'Dept Rank',     icon: Building2,     colorClass: 'bg-pink-50 ring-1 ring-inset ring-pink-600/15',       textClass: 'text-pink-600' },
  score:         { label: 'Score',         icon: TrendingUp,    colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
};

const fetchOfficer = async () => {
  isLoading.value = true;
  errorMessage.value = '';
  try {
    const { data } = await axios.get(`${API_BASE}/officers/${route.params.id}`, authHeaders());

    officer.value = {
      ...data.officer,
      joinedDate: data.officer.joined,
    };

    topStats.value = [
      { ...STAT_META.total_managed, value: data.top_stats.total_managed },
      { ...STAT_META.resolved,      value: data.top_stats.resolved },
      { ...STAT_META.pending,       value: data.top_stats.pending },
      { ...STAT_META.avg_time,      value: data.top_stats.avg_time || 'N/A' },
      { ...STAT_META.satisfaction,  value: data.top_stats.satisfaction != null ? `${data.top_stats.satisfaction}/5` : 'N/A' },
      { ...STAT_META.workers,       value: data.worker_summary.total },
      { ...STAT_META.dept_rank,     value: data.top_stats.dept_rank ? `#${data.top_stats.dept_rank}` : 'N/A' },
      { ...STAT_META.score,         value: `${data.performance.resolution_rate}%` },
    ];

    personal.value = {
      name: data.officer.name,
      gender: data.officer.gender ? data.officer.gender.charAt(0).toUpperCase() + data.officer.gender.slice(1) : 'Not provided',
      address: data.officer.address || 'Not provided',
      city: data.officer.city || '',
      state: data.officer.state || '',
      pin: data.officer.pincode || '',
    };

    dept.value = data.department;
    lastLogin.value = data.last_login;

    workerSummary.value = {
      total: data.worker_summary.total,
      active: data.worker_summary.active,
      completed: data.worker_summary.completed,
      pending: data.worker_summary.pending,
    };

    performanceBars.value = [
      { label: 'Complaint Resolution Rate', value: data.performance.resolution_rate, color: 'bg-emerald-500' },
      ...(data.performance.citizen_satisfaction_pct != null
        ? [{ label: 'Citizen Satisfaction', value: data.performance.citizen_satisfaction_pct, color: 'bg-indigo-500' }]
        : []),
    ];

    recentComplaints.value = data.recent_complaints;
    adminActivities.value = data.admin_activities.map(a => ({
      id: a.id, action: a.action, date: a.date, admin: a.admin,
    }));

    feedbackSummary.value = { rating: data.feedback.avg_rating, totalReviews: data.feedback.total_reviews };
    recentFeedbacks.value = data.feedback.recent;

    quickInsights.value = {
      bestMonth: data.quick_insights.best_month,
      fastestResolution: data.quick_insights.fastest_resolution,
    };

    statusBreakdown.value = data.complaint_status_breakdown;
    monthlyTrend.value = data.monthly_trend;
  } catch (err) {
    if (err.response?.status === 401) router.push('/login');
    else if (err.response?.status === 404) errorMessage.value = 'Officer not found.';
    else errorMessage.value = err.response?.data?.message || 'Failed to load officer details.';
  } finally {
    isLoading.value = false;
  }

  if (officer.value.id) {
    await nextTick();
    renderCharts();
  }
};

// --- Suspend / Reactivate — same endpoints OfficerManagement.vue uses.
// Transfer is intentionally NOT duplicated here (it needs the full department
// picker built for OfficerManagement.vue); this page links there instead. ---
const toggleSuspension = async () => {
  if (!officer.value.id) return;
  const suspending = officer.value.status === 'Active';
  if (!window.confirm(suspending ? `Suspend ${officer.value.name}?` : `Reactivate ${officer.value.name}?`)) return;

  isSubmitting.value = true;
  try {
    const action = suspending ? 'suspend' : 'reactivate';
    await axios.patch(`${API_BASE}/officers/${officer.value.id}/${action}`, {}, authHeaders());
    await fetchOfficer();
  } catch (err) {
    errorMessage.value = err.response?.data?.message || 'Action failed.';
  } finally {
    isSubmitting.value = false;
  }
};

const goToTransfer = () => router.push('/admin/officermanagement');

// --- UI Helpers ---
const getStatusBadge = (status) => {
  return status === 'Active'
    ? 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20'
    : 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
};
const getPriorityClass = (priority) => {
  switch (priority) {
    case 'Emergency': return 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20';
    case 'High': return 'bg-orange-50 text-orange-700 ring-1 ring-inset ring-orange-600/20';
    case 'Medium': return 'bg-amber-50 text-amber-700 ring-1 ring-inset ring-amber-600/20';
    default: return 'bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20';
  }
};

// --- Charts — driven by the officer's real complaint data once it loads ---
const doughnutChartRef = ref(null);
const lineChartRef = ref(null);
let doughnutChart = null;
let lineChart = null;
const STATUS_COLORS = {
  'Resolved': '#22C55E', 'Closed': '#16A34A', 'In Progress': '#3B82F6',
  'Assigned': '#8B5CF6', 'Under Review': '#F59E0B', 'Pending': '#EF4444',
};

const destroyCharts = () => {
  doughnutChart?.destroy();
  doughnutChart = null;
  lineChart?.destroy();
  lineChart = null;
};

const renderCharts = () => {
  if (!doughnutChartRef.value || !lineChartRef.value) return;

  const labels = Object.keys(statusBreakdown.value);
  doughnutChart?.destroy();
  doughnutChart = null;
  if (labels.length) {
    doughnutChart = new Chart(doughnutChartRef.value, {
      type: 'doughnut',
      data: {
        labels,
        datasets: [{
          data: labels.map(l => statusBreakdown.value[l]),
          backgroundColor: labels.map(l => STATUS_COLORS[l] || '#94A3B8'),
          borderWidth: 2,
          borderColor: '#FFFFFF',
          hoverOffset: 5,
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '66%',
        plugins: {
          legend: {
            position: 'bottom',
            labels: {
              usePointStyle: true,
              boxWidth: 8,
              padding: 12,
              color: '#475569',
              font: { family: 'Inter, sans-serif', size: 11, weight: '500' }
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
  }

  lineChart?.destroy();
  lineChart = new Chart(lineChartRef.value, {
    type: 'line',
    data: {
      labels: monthlyTrend.value.map(m => m.month),
      datasets: [
        {
          label: 'Complaints Managed',
          data: monthlyTrend.value.map(m => m.managed),
          borderColor: '#2563EB',
          backgroundColor: 'rgba(37, 99, 235, 0.1)',
          pointBackgroundColor: '#FFFFFF',
          pointBorderColor: '#2563EB',
          pointBorderWidth: 2,
          pointRadius: 3.5,
          pointHoverRadius: 5,
          borderWidth: 2,
          tension: 0.4,
          fill: true,
        },
        {
          label: 'Resolution Rate (%)',
          data: monthlyTrend.value.map(m => m.resolution_rate),
          borderColor: '#10B981',
          pointBackgroundColor: '#FFFFFF',
          pointBorderColor: '#10B981',
          pointBorderWidth: 2,
          pointRadius: 3.5,
          pointHoverRadius: 5,
          borderWidth: 2,
          borderDash: [5, 5],
          tension: 0.4,
          fill: false,
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: 'index', intersect: false },
      plugins: {
        legend: {
          position: 'top',
          align: 'end',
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
            autoSkipPadding: 8
          }
        }
      }
    }
  });
};

const loadForCurrentRoute = () => {
  errorMessage.value = '';
  if (!route.params.id) {
    destroyCharts();
    isLoading.value = false;
    fetchPickerOfficers();
  } else {
    fetchOfficer();
  }
};

watch(() => route.params.id, loadForCurrentRoute);
onMounted(loadForCurrentRoute);
onBeforeUnmount(destroyCharts);
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Custom Scrollbars */
.custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 999px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background: #94A3B8; }

/* Line Clamp for Feedback */
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* Animations */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}
</style>