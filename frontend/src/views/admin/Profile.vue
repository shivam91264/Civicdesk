<template>
  <div class="flex h-screen overflow-hidden bg-[#F8FAFC] font-sans w-full min-w-0">
    <!-- Main Content Area -->
    <div class="flex-1 flex flex-col relative overflow-hidden w-full min-w-0">
      <!-- Loading State -->
      <div v-if="isLoading" class="flex-1 flex flex-col items-center justify-center gap-3 p-6 text-slate-500">
        <div class="w-9 h-9 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></div>
        <p class="text-sm font-medium">Loading profile...</p>
      </div>

      <!-- Scrollable Dashboard Content -->
      <main v-else class="flex-1 overflow-x-hidden overflow-y-auto px-3.5 py-4 sm:p-6 lg:p-8 animate-fade-in custom-scrollbar">
        <div class="max-w-[1400px] mx-auto">
          <!-- Header & Breadcrumbs -->
          <header class="mb-6 sm:mb-7 flex flex-col md:flex-row md:items-end justify-between gap-4">
            <div class="min-w-0">
              <nav aria-label="Breadcrumb" class="flex items-center flex-wrap gap-y-1 text-xs sm:text-sm text-slate-500 mb-2 font-medium">
                <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
                <ChevronRight class="w-3.5 h-3.5 mx-1.5 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="text-slate-900 font-semibold">Profile</span>
              </nav>
              <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight leading-tight">
                Administrator Profile
              </h1>
              <p class="text-slate-500 mt-1.5 text-sm sm:text-[15px] leading-relaxed max-w-2xl">
                Manage your account information, security settings, and personal preferences.
              </p>
            </div>
            <div class="bg-white px-3.5 py-2.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex items-center gap-2.5 self-start md:self-auto max-w-full sm:shrink-0">
              <div class="w-7 h-7 rounded-lg bg-blue-50 text-[#2563EB] flex items-center justify-center shrink-0">
                <Calendar class="w-3.5 h-3.5" aria-hidden="true" />
              </div>
              <span class="text-xs sm:text-sm font-medium text-slate-700 leading-snug tabular-nums">{{ currentDate }}</span>
            </div>
          </header>

          <!-- Top Section: Banner, Profile Hero & Completion -->
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Banner & Profile Card -->
            <section class="xl:col-span-2 bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden flex flex-col min-w-0">
              <!-- Cover Banner (gradient — no stock image dependency) -->
              <div class="h-28 sm:h-36 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] relative overflow-hidden shrink-0">
                <div class="absolute inset-0 banner-pattern opacity-20 pointer-events-none" aria-hidden="true"></div>
                <div class="absolute -right-12 -top-12 w-56 h-56 rounded-full bg-white/10 blur-2xl pointer-events-none" aria-hidden="true"></div>
              </div>

              <!-- Profile Info -->
              <div class="px-4 sm:px-6 pb-5 sm:pb-6 relative flex-1 flex flex-col min-w-0">
                <!-- Avatar + Action Row -->
                <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 -mt-12 sm:-mt-14 mb-4">
                  <div class="relative group w-24 h-24 sm:w-28 sm:h-28 shrink-0">
                    <img
                      :src="avatarSrc"
                      alt="Avatar"
                      class="w-full h-full rounded-2xl ring-4 ring-white object-cover shadow-md bg-white"
                    />
                    <button
                      type="button"
                      @click="triggerAvatarPick"
                      :disabled="isUploadingPhoto"
                      aria-label="Upload avatar"
                      title="Upload avatar"
                      class="absolute bottom-1.5 right-1.5 p-2 min-h-[34px] min-w-[34px] inline-flex items-center justify-center bg-slate-900/90 text-white rounded-lg shadow-sm opacity-100 sm:opacity-0 sm:group-hover:opacity-100 sm:focus-visible:opacity-100 transition-all hover:bg-[#2563EB] disabled:opacity-60 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white"
                    >
                      <span v-if="isUploadingPhoto" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                      <Upload v-else class="w-4 h-4" aria-hidden="true" />
                    </button>
                    <input
                      ref="avatarInput"
                      type="file"
                      accept="image/png,image/jpeg"
                      class="hidden"
                      @change="onAvatarChosen"
                    />
                  </div>

                  <div class="flex flex-wrap sm:flex-nowrap items-center gap-2.5 w-full sm:w-auto sm:pb-1">
                    <button
                      type="button"
                      @click="isEditing ? cancelEdit() : startEdit()"
                      class="flex-1 sm:flex-none px-4 py-2.5 min-h-[40px] bg-white border border-slate-200 text-slate-700 text-xs sm:text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors inline-flex items-center justify-center gap-2 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                    >
                      <component :is="isEditing ? X : Pencil" class="w-4 h-4 shrink-0 text-slate-500" aria-hidden="true" />
                      <span>{{ isEditing ? 'Cancel' : 'Edit' }}</span>
                    </button>
                    <button
                      type="button"
                      @click="showPasswordModal = true"
                      class="flex-1 sm:flex-none px-4 py-2.5 min-h-[40px] bg-[#2563EB] text-white text-xs sm:text-sm font-semibold rounded-xl hover:bg-[#1E40AF] transition-colors shadow-sm inline-flex items-center justify-center gap-2 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                    >
                      <KeyRound class="w-4 h-4 shrink-0" aria-hidden="true" />
                      <span>Password</span>
                    </button>
                  </div>
                </div>

                <!-- Name, Role Badges & Subtitle -->
                <div class="mb-5 min-w-0">
                  <div class="flex flex-wrap items-center gap-2.5 mb-1.5">
                    <h2 class="text-xl sm:text-2xl font-bold text-slate-900 tracking-tight leading-snug break-words">
                      {{ profile.name }}
                    </h2>
                    <div class="flex flex-wrap items-center gap-2">
                      <span class="px-2.5 py-0.5 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 text-[10px] font-semibold uppercase tracking-wide rounded-full inline-flex items-center gap-1 shrink-0">
                        <ShieldCheck class="w-3 h-3 shrink-0" aria-hidden="true" />
                        <span>System Admin</span>
                      </span>
                      <span class="px-2.5 py-0.5 bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20 text-[10px] font-semibold uppercase tracking-wide rounded-full inline-flex items-center gap-1 shrink-0">
                        <CheckCircle class="w-3 h-3 shrink-0" aria-hidden="true" />
                        <span>Active</span>
                      </span>
                    </div>
                  </div>
                  <p class="text-[#2563EB] font-semibold text-sm sm:text-[15px] leading-snug break-words">
                    {{ profile.designation }} • {{ profile.department }}
                  </p>
                </div>

                <!-- Contact Details Grid -->
                <div class="grid grid-cols-1 min-[440px]:grid-cols-2 lg:grid-cols-4 gap-4 mt-auto pt-4 border-t border-slate-100">
                  <div class="min-w-0">
                    <p class="text-[10px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Admin ID</p>
                    <p class="text-xs font-mono font-semibold text-slate-700 inline-flex items-center gap-1.5 bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2 py-0.5 rounded-md max-w-full">
                      <BadgeCheck class="w-3.5 h-3.5 text-[#2563EB] shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ profile.id }}</span>
                    </p>
                  </div>
                  <div class="min-w-0">
                    <p class="text-[10px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Email</p>
                    <p class="text-xs sm:text-sm font-semibold text-slate-900 flex items-center gap-1.5 min-w-0">
                      <Mail class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate" :title="profile.email">{{ profile.email }}</span>
                    </p>
                  </div>
                  <div class="min-w-0">
                    <p class="text-[10px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Phone</p>
                    <p v-if="!isEditing" class="text-xs sm:text-sm font-semibold text-slate-900 flex items-center gap-1.5 tabular-nums min-w-0">
                      <Phone class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ profile.phone }}</span>
                    </p>
                    <input
                      v-else
                      v-model="editForm.phone"
                      aria-label="Phone"
                      placeholder="10-digit phone"
                      class="w-full text-sm px-2.5 py-1.5 min-h-[36px] bg-slate-50/80 border border-slate-200 rounded-lg text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all tabular-nums"
                    />
                  </div>
                  <div class="min-w-0">
                    <p class="text-[10px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Joining Date</p>
                    <p class="text-xs sm:text-sm font-semibold text-slate-900 flex items-center gap-1.5 tabular-nums min-w-0">
                      <Calendar class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                      <span class="truncate">{{ profile.joinDate }}</span>
                    </p>
                  </div>
                </div>

                <!-- Inline Profile Edit Fields -->
                <div v-if="isEditing" class="pt-4 mt-4 border-t border-slate-100 grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label for="profile-edit-name" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Full Name</label>
                    <input
                      id="profile-edit-name"
                      v-model="editForm.name"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                  </div>
                  <div>
                    <label for="profile-edit-designation" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Designation</label>
                    <input
                      id="profile-edit-designation"
                      v-model="editForm.designation"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                  </div>
                </div>
              </div>
            </section>

            <!-- Profile Completion & Access Summary -->
            <section class="xl:col-span-1 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-5 sm:gap-6 min-w-0">
              <!-- Completion Card -->
              <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col min-[340px]:flex-row items-center gap-4 sm:gap-5 min-w-0">
                <div class="relative w-20 h-20 sm:w-[88px] sm:h-[88px] shrink-0 flex items-center justify-center">
                  <svg class="w-full h-full transform -rotate-90" viewBox="0 0 36 36" aria-hidden="true">
                    <path
                      class="text-slate-100"
                      stroke-width="3.2"
                      stroke="currentColor"
                      fill="none"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                    <path
                      :class="[completionPct > 0 ? 'text-emerald-500' : 'text-transparent', 'transition-all duration-700 ease-out']"
                      stroke-width="3.2"
                      :stroke-dasharray="`${completionPct}, 100`"
                      stroke-linecap="round"
                      stroke="currentColor"
                      fill="none"
                      d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <div class="absolute flex flex-col items-center justify-center">
                    <span class="text-lg sm:text-xl font-bold text-slate-900 tabular-nums tracking-tight">{{ completionPct }}%</span>
                  </div>
                </div>

                <div class="flex-1 min-w-0 w-full">
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider mb-2.5 text-center min-[340px]:text-left">
                    Profile Completion
                  </h3>
                  <ul class="space-y-1.5 text-xs">
                    <li class="flex items-center gap-2" :class="profile.avatar ? 'text-slate-700 font-medium' : 'text-slate-400'">
                      <component :is="profile.avatar ? CheckCircle : EmptyDot" class="w-3.5 h-3.5 shrink-0" :class="profile.avatar ? 'text-emerald-500' : 'text-slate-300'" aria-hidden="true" />
                      <span class="leading-snug">Avatar uploaded</span>
                    </li>
                    <li class="flex items-center gap-2" :class="personal.emergency ? 'text-slate-700 font-medium' : 'text-slate-400'">
                      <component :is="personal.emergency ? CheckCircle : EmptyDot" class="w-3.5 h-3.5 shrink-0" :class="personal.emergency ? 'text-emerald-500' : 'text-slate-300'" aria-hidden="true" />
                      <span class="leading-snug">Emergency contact added</span>
                    </li>
                    <li class="flex items-center gap-2" :class="personal.address ? 'text-slate-700 font-medium' : 'text-slate-400'">
                      <component :is="personal.address ? CheckCircle : EmptyDot" class="w-3.5 h-3.5 shrink-0" :class="personal.address ? 'text-emerald-500' : 'text-slate-300'" aria-hidden="true" />
                      <span class="leading-snug">Address complete</span>
                    </li>
                    <li class="flex items-center gap-2" :class="personal.dob ? 'text-slate-700 font-medium' : 'text-slate-400'">
                      <component :is="personal.dob ? CheckCircle : EmptyDot" class="w-3.5 h-3.5 shrink-0" :class="personal.dob ? 'text-emerald-500' : 'text-slate-300'" aria-hidden="true" />
                      <span class="leading-snug">Date of birth added</span>
                    </li>
                  </ul>
                </div>
              </div>

              <!-- Access Summary -->
              <div class="bg-white p-5 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex-1 min-w-0 flex flex-col">
                <div class="flex items-center gap-2.5 mb-4">
                  <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <ShieldCheck class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">System Access Summary</h3>
                </div>
                <div class="space-y-2.5 my-auto">
                  <div class="flex flex-wrap justify-between items-center gap-2 p-3 bg-slate-50/80 rounded-xl border border-slate-200/70">
                    <span class="text-xs font-medium text-slate-600">Permission Level</span>
                    <span class="text-[11px] font-semibold text-purple-700 bg-purple-50 ring-1 ring-inset ring-purple-600/20 px-2 py-0.5 rounded-md whitespace-nowrap">
                      Full Access (Admin)
                    </span>
                  </div>
                  <div class="flex justify-between items-center gap-2 p-3 bg-slate-50/80 rounded-xl border border-slate-200/70">
                    <span class="text-xs font-medium text-slate-600">Managed Departments</span>
                    <span class="text-xs sm:text-sm font-bold text-slate-900 tabular-nums">{{ statValue('Depts Managed') }}</span>
                  </div>
                  <div class="flex justify-between items-center gap-2 p-3 bg-slate-50/80 rounded-xl border border-slate-200/70">
                    <span class="text-xs font-medium text-slate-600">Managed Officers</span>
                    <span class="text-xs sm:text-sm font-bold text-slate-900 tabular-nums">{{ statValue('Officers Managed') }}</span>
                  </div>
                </div>
              </div>
            </section>
          </div>

          <!-- Profile Statistics Cards -->
          <section class="grid grid-cols-2 sm:grid-cols-3 min-[1360px]:grid-cols-6 gap-3 sm:gap-4 mb-5 sm:mb-6" aria-label="Profile statistics">
            <div
              v-for="(stat, index) in decoratedStats"
              :key="index"
              class="bg-white p-3.5 sm:p-4 lg:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col group hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 min-w-0"
            >
              <div class="flex items-center justify-between mb-3">
                <div :class="['w-9 h-9 sm:w-10 sm:h-10 rounded-xl flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200', stat.colorClass]">
                  <component :is="stat.icon" class="w-[18px] h-[18px] sm:w-5 sm:h-5" :class="stat.textClass" aria-hidden="true" />
                </div>
              </div>
              <h3 class="text-lg sm:text-xl lg:text-2xl font-bold text-slate-900 tracking-tight leading-tight tabular-nums break-words">
                {{ stat.value }}
              </h3>
              <span class="text-[11px] text-slate-500 font-semibold uppercase tracking-wide mt-1.5 leading-snug truncate" :title="stat.label">
                {{ stat.label }}
              </span>
            </div>
          </section>

          <!-- Main Content Layout (Two Columns) -->
          <div class="grid grid-cols-1 xl:grid-cols-3 gap-5 sm:gap-6 mb-5 sm:mb-6">
            <!-- Left Column (Personal Info, Permissions, Login History) -->
            <div class="xl:col-span-2 space-y-5 sm:space-y-6 min-w-0">
              <!-- Personal Information -->
              <section class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
                <div class="flex justify-between items-center gap-3 mb-5">
                  <div class="flex items-center gap-2.5 min-w-0">
                    <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                      <User class="w-4 h-4" aria-hidden="true" />
                    </div>
                    <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider truncate">Personal Information</h3>
                  </div>
                  <button
                    type="button"
                    @click="isEditing ? cancelEdit() : startEdit()"
                    class="text-xs font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
                  >
                    {{ isEditing ? 'Cancel' : 'Edit Info' }}
                  </button>
                </div>

                <!-- View mode -->
                <div v-if="!isEditing" class="grid grid-cols-1 sm:grid-cols-2 gap-x-6 gap-y-4">
                  <div class="flex flex-col border-b border-slate-100 pb-3 min-w-0">
                    <span class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Full Name</span>
                    <span class="text-sm font-semibold text-slate-900 break-words">{{ personal.name || '—' }}</span>
                  </div>
                  <div class="flex flex-col border-b border-slate-100 pb-3 min-w-0">
                    <span class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Date of Birth</span>
                    <span class="text-sm font-semibold tabular-nums" :class="personal.dob ? 'text-slate-900' : 'text-slate-400 font-medium'">{{ personal.dob || 'Not set' }}</span>
                  </div>
                  <div class="flex flex-col border-b border-slate-100 pb-3 min-w-0">
                    <span class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Gender</span>
                    <span class="text-sm font-semibold" :class="personal.gender ? 'text-slate-900' : 'text-slate-400 font-medium'">{{ personal.gender || 'Not set' }}</span>
                  </div>
                  <div class="flex flex-col border-b border-slate-100 pb-3 min-w-0">
                    <span class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Nationality</span>
                    <span class="text-sm font-semibold" :class="personal.nationality ? 'text-slate-900' : 'text-slate-400 font-medium'">{{ personal.nationality || 'Not set' }}</span>
                  </div>
                  <div class="flex flex-col border-b border-slate-100 pb-3 sm:col-span-2 min-w-0">
                    <span class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Residential Address</span>
                    <span class="text-sm font-semibold leading-relaxed break-words" :class="formattedAddress !== 'Not set' ? 'text-slate-900' : 'text-slate-400 font-medium'">{{ formattedAddress }}</span>
                  </div>
                  <div class="flex flex-col pt-0.5 sm:col-span-2 min-w-0">
                    <span class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider mb-1">Emergency Contact</span>
                    <span class="text-sm font-semibold break-words tabular-nums" :class="personal.emergency ? 'text-red-600' : 'text-slate-400 font-medium'">{{ personal.emergency || 'Not set' }}</span>
                  </div>
                </div>

                <!-- Edit mode -->
                <div v-else class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label for="personal-dob" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Date of Birth</label>
                    <input
                      id="personal-dob"
                      type="date"
                      v-model="editForm.dob"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                  </div>
                  <div>
                    <label for="personal-gender" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Gender</label>
                    <select
                      id="personal-gender"
                      v-model="editForm.gender"
                      class="custom-select w-full text-sm font-medium pl-3.5 pr-9 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all cursor-pointer"
                    >
                      <option value="">Select</option>
                      <option>Male</option>
                      <option>Female</option>
                      <option>Other</option>
                    </select>
                  </div>
                  <div>
                    <label for="personal-nationality" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Nationality</label>
                    <input
                      id="personal-nationality"
                      v-model="editForm.nationality"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                  </div>
                  <div>
                    <label for="personal-recovery-email" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Recovery Email</label>
                    <input
                      id="personal-recovery-email"
                      v-model="editForm.recoveryEmail"
                      type="email"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                  </div>
                  <div class="sm:col-span-2">
                    <label for="personal-address" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Address</label>
                    <input
                      id="personal-address"
                      v-model="editForm.address"
                      placeholder="Street address"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 placeholder:text-slate-400 mb-2.5 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                    <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
                      <input
                        v-model="editForm.city"
                        aria-label="City"
                        placeholder="City"
                        class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                      />
                      <input
                        v-model="editForm.state"
                        aria-label="State"
                        placeholder="State"
                        class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                      />
                      <input
                        v-model="editForm.zip"
                        aria-label="Pincode"
                        placeholder="Pincode"
                        class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all tabular-nums"
                      />
                    </div>
                  </div>
                  <div class="sm:col-span-2">
                    <label for="personal-emergency" class="block text-[11px] text-slate-500 font-semibold uppercase tracking-wider mb-1.5">Emergency Contact</label>
                    <input
                      id="personal-emergency"
                      v-model="editForm.emergency"
                      placeholder="Name and phone"
                      class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 placeholder:text-slate-400 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
                    />
                  </div>
                  <div class="sm:col-span-2 flex flex-col-reverse min-[360px]:flex-row gap-2.5 pt-3 border-t border-slate-100">
                    <button
                      type="button"
                      @click="cancelEdit"
                      class="px-5 py-2.5 min-h-[42px] bg-white border border-slate-200 text-slate-700 text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                    >
                      Cancel
                    </button>
                    <button
                      type="button"
                      @click="saveEdit"
                      :disabled="isSaving"
                      class="px-5 py-2.5 min-h-[42px] bg-[#2563EB] text-white text-sm font-semibold rounded-xl hover:bg-[#1E40AF] shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                    >
                      <span v-if="isSaving" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                      <Save v-else class="w-4 h-4 shrink-0" aria-hidden="true" />
                      <span>{{ isSaving ? 'Saving...' : 'Save Changes' }}</span>
                    </button>
                  </div>
                </div>
              </section>

              <!-- Administrator Permissions -->
              <section class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
                <div class="flex items-center gap-2.5 mb-5">
                  <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <BadgeCheck class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Administrator Permissions</h3>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3.5 sm:gap-4">
                  <div
                    v-for="perm in permissions"
                    :key="perm.name"
                    class="p-4 border border-slate-200/70 rounded-xl bg-slate-50/70 hover:bg-white hover:border-[#2563EB]/40 hover:shadow-sm transition-all group min-w-0"
                  >
                    <div class="flex justify-between items-start gap-2 mb-2">
                      <h4 class="font-semibold text-slate-900 text-sm group-hover:text-[#2563EB] transition-colors leading-snug break-words">
                        {{ perm.name }}
                      </h4>
                      <span class="px-2 py-0.5 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 text-[9px] font-semibold uppercase tracking-wide rounded-md shrink-0 whitespace-nowrap">
                        {{ perm.level }}
                      </span>
                    </div>
                    <p class="text-xs text-slate-500 leading-relaxed break-words">{{ perm.desc }}</p>
                  </div>
                </div>
              </section>

              <!-- Recent Login History Table -->
              <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden flex flex-col min-w-0">
                <div class="px-4 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/70 flex items-center gap-2.5">
                  <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <History class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Recent Login History</h3>
                </div>

                <div v-if="!loginHistory.length" class="p-10 text-sm text-slate-400 text-center font-medium">
                  No login activity recorded yet.
                </div>

                <template v-else>
                  <!-- Tablet & Desktop Table -->
                  <div class="hidden md:block overflow-x-auto custom-scrollbar">
                    <table class="w-full text-left border-collapse min-w-[620px]">
                      <thead>
                        <tr class="bg-slate-50/50 border-b border-slate-200/80 text-slate-500 text-[11px] uppercase tracking-wider font-semibold">
                          <th class="px-5 py-3.5 whitespace-nowrap">Date &amp; Time</th>
                          <th class="px-4 py-3.5 whitespace-nowrap">Device / OS</th>
                          <th class="px-4 py-3.5 whitespace-nowrap">Browser</th>
                          <th class="px-4 py-3.5 whitespace-nowrap">IP Address</th>
                          <th class="px-5 py-3.5 whitespace-nowrap text-center">Status</th>
                        </tr>
                      </thead>
                      <tbody class="divide-y divide-slate-100 text-sm">
                        <tr v-for="log in loginHistory" :key="log.id" class="hover:bg-slate-50/80 transition-colors">
                          <td class="px-5 py-3.5 whitespace-nowrap tabular-nums">
                            <p class="font-semibold text-slate-900 leading-snug">{{ log.date }}</p>
                            <p class="text-xs text-slate-500 mt-0.5">{{ log.time }}</p>
                          </td>
                          <td class="px-4 py-3.5 whitespace-nowrap">
                            <p class="font-medium text-slate-900 flex items-center gap-1.5">
                              <Laptop v-if="log.device === 'Desktop'" class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                              <Smartphone v-else class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                              <span>{{ log.device }}</span>
                            </p>
                            <p class="text-xs text-slate-500 mt-0.5">{{ log.os }}</p>
                          </td>
                          <td class="px-4 py-3.5 text-slate-600 font-medium whitespace-nowrap">{{ log.browser }}</td>
                          <td class="px-4 py-3.5 whitespace-nowrap">
                            <span class="font-mono text-xs text-slate-600 bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2 py-0.5 rounded-md">
                              {{ log.ip }}
                            </span>
                          </td>
                          <td class="px-5 py-3.5 text-center whitespace-nowrap">
                            <span
                              :class="[
                                'inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide',
                                log.status === 'Success'
                                  ? 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20'
                                  : 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20'
                              ]"
                            >
                              <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                              {{ log.status }}
                            </span>
                          </td>
                        </tr>
                      </tbody>
                    </table>
                  </div>

                  <!-- Mobile Cards -->
                  <div class="md:hidden divide-y divide-slate-100">
                    <article v-for="log in loginHistory" :key="log.id" class="p-4 space-y-2.5 min-w-0">
                      <div class="flex items-start justify-between gap-2.5">
                        <div class="min-w-0 tabular-nums">
                          <p class="font-semibold text-sm text-slate-900">{{ log.date }}</p>
                          <p class="text-xs text-slate-500 mt-0.5">{{ log.time }}</p>
                        </div>
                        <span
                          :class="[
                            'inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide shrink-0',
                            log.status === 'Success'
                              ? 'bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20'
                              : 'bg-red-50 text-red-700 ring-1 ring-inset ring-red-600/20'
                          ]"
                        >
                          <span class="w-1.5 h-1.5 rounded-full bg-current shrink-0"></span>
                          {{ log.status }}
                        </span>
                      </div>
                      <div class="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-600 pt-0.5">
                        <div class="flex items-center gap-1.5 min-w-0">
                          <Laptop v-if="log.device === 'Desktop'" class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                          <Smartphone v-else class="w-3.5 h-3.5 text-slate-400 shrink-0" aria-hidden="true" />
                          <span class="font-medium text-slate-800 break-words">{{ log.device }}</span>
                          <span class="text-slate-300">·</span>
                          <span class="break-words">{{ log.os }}</span>
                          <span class="text-slate-300">·</span>
                          <span class="break-words">{{ log.browser }}</span>
                        </div>
                        <span class="font-mono text-[11px] text-slate-600 bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2 py-0.5 rounded-md break-all">
                          {{ log.ip }}
                        </span>
                      </div>
                    </article>
                  </div>
                </template>
              </section>
            </div>

            <!-- Right Column (Quick Actions, Security, Preferences) -->
            <div class="xl:col-span-1 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-5 sm:gap-6 content-start min-w-0">
              <!-- Quick Actions -->
              <section class="bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
                <div class="flex items-center gap-2.5 mb-4">
                  <div class="w-8 h-8 rounded-lg bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0">
                    <Zap class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Quick Actions</h3>
                </div>
                <div class="grid grid-cols-2 gap-2.5 sm:gap-3">
                  <button
                    v-for="action in quickActions"
                    :key="action.name"
                    type="button"
                    @click="action.handler"
                    class="flex flex-col items-center justify-center gap-2 p-3.5 min-h-[88px] bg-slate-50/70 border border-slate-200/70 rounded-xl hover:bg-blue-50/60 hover:border-[#2563EB]/40 hover:text-[#2563EB] active:scale-[0.98] transition-all text-slate-700 group focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 min-w-0"
                  >
                    <span class="w-9 h-9 rounded-xl bg-white border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] flex items-center justify-center text-slate-500 group-hover:bg-[#2563EB] group-hover:border-[#2563EB] group-hover:text-white transition-colors shrink-0">
                      <component :is="action.icon" class="w-[18px] h-[18px]" aria-hidden="true" />
                    </span>
                    <span class="text-[11px] font-semibold text-center leading-tight">{{ action.name }}</span>
                  </button>
                </div>
              </section>

              <!-- Account Security Section -->
              <section
                id="security-section"
                class="scroll-mt-6 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0"
              >
                <div class="flex items-center gap-2.5 mb-5">
                  <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <Lock class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Account Security</h3>
                </div>

                <ul class="divide-y divide-slate-100 text-sm mb-5">
                  <li class="flex flex-col gap-0.5 pb-3">
                    <span class="font-semibold text-slate-900">Password</span>
                    <span class="text-xs text-slate-500 tabular-nums">Last changed: {{ security.lastPasswordChange }}</span>
                  </li>
                  <li class="flex flex-col gap-0.5 py-3 min-w-0">
                    <span class="font-semibold text-slate-900">Recovery Email</span>
                    <span class="text-xs text-slate-500 break-all">{{ security.recoveryEmail || 'Not set' }}</span>
                  </li>
                  <li class="flex justify-between items-center gap-3 py-3">
                    <span class="font-semibold text-slate-900">Active Sessions</span>
                    <span class="text-xs text-slate-700 font-bold bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2.5 py-0.5 rounded-full tabular-nums">
                      {{ security.activeSessions }}
                    </span>
                  </li>
                  <li class="flex justify-between items-center gap-3 pt-3">
                    <span class="font-semibold text-slate-900">Trusted Devices</span>
                    <span class="text-xs text-slate-700 font-bold bg-slate-100 ring-1 ring-inset ring-slate-500/15 px-2.5 py-0.5 rounded-full tabular-nums">
                      {{ security.trustedDevices }}
                    </span>
                  </li>
                </ul>

                <!-- Active sessions list, shown when "Manage Devices" is toggled -->
                <div v-if="showSessions" class="space-y-2.5 mb-4">
                  <div v-if="isLoadingSessions" class="flex items-center justify-center gap-2 text-xs text-slate-500 py-3 font-medium">
                    <span class="w-3.5 h-3.5 rounded-full border-2 border-slate-200 border-t-[#2563EB] animate-spin" aria-hidden="true"></span>
                    <span>Loading sessions...</span>
                  </div>
                  <div
                    v-for="s in sessions"
                    :key="s.id"
                    class="flex items-center justify-between gap-2.5 p-3 bg-slate-50/80 rounded-xl border border-slate-200/70 min-w-0"
                  >
                    <div class="flex items-start gap-2.5 min-w-0">
                      <component :is="s.device === 'Desktop' ? Laptop : Smartphone" class="w-4 h-4 text-slate-400 shrink-0 mt-0.5" aria-hidden="true" />
                      <div class="min-w-0">
                        <p class="text-xs font-semibold text-slate-900 truncate">{{ s.device }} • {{ s.os }} • {{ s.browser }}</p>
                        <p class="text-[11px] text-slate-500 font-mono break-all mt-0.5">{{ s.ip }} · active {{ s.last_active }}</p>
                      </div>
                    </div>
                    <button
                      type="button"
                      @click="endSession(s.id)"
                      class="px-2.5 py-1.5 min-h-[32px] text-[11px] font-semibold text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-500/40"
                    >
                      End
                    </button>
                  </div>
                  <div v-if="!isLoadingSessions && !sessions.length" class="text-xs text-slate-400 text-center py-3 font-medium">
                    No active sessions.
                  </div>
                </div>

                <button
                  type="button"
                  @click="toggleSessions"
                  class="w-full py-2.5 px-4 min-h-[40px] bg-white border border-slate-200 text-slate-700 text-xs sm:text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                >
                  {{ showSessions ? 'Hide Devices' : 'Manage Devices' }}
                </button>
              </section>

              <!-- Notification Preferences -->
              <section class="md:col-span-2 xl:col-span-1 bg-white p-4 sm:p-6 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 min-w-0">
                <div class="flex items-center gap-2.5 mb-5">
                  <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                    <Bell class="w-4 h-4" aria-hidden="true" />
                  </div>
                  <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Notification Preferences</h3>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-x-8 gap-y-3.5 mb-6">
                  <div
                    v-for="pref in notificationPrefList"
                    :key="pref.key"
                    class="flex items-center justify-between gap-4 py-1"
                  >
                    <label :for="`pref-${pref.key}`" class="text-sm font-medium text-slate-700 cursor-pointer select-none">
                      {{ pref.label }}
                    </label>
                    <label class="relative inline-flex items-center cursor-pointer shrink-0">
                      <input
                        :id="`pref-${pref.key}`"
                        type="checkbox"
                        v-model="notificationPrefs[pref.key]"
                        class="sr-only peer"
                      />
                      <div class="w-10 h-[22px] bg-slate-200 rounded-full peer peer-focus-visible:ring-4 peer-focus-visible:ring-[#2563EB]/20 peer-checked:after:translate-x-[18px] peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-[18px] after:w-[18px] after:shadow-sm after:transition-all peer-checked:bg-[#2563EB]"></div>
                    </label>
                  </div>
                </div>

                <button
                  type="button"
                  @click="savePrefs"
                  :disabled="isSavingPrefs"
                  class="w-full py-2.5 px-4 min-h-[42px] bg-white border border-slate-200 text-slate-700 text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                >
                  <span v-if="isSavingPrefs" class="w-4 h-4 rounded-full border-2 border-slate-300 border-t-[#2563EB] animate-spin" aria-hidden="true"></span>
                  <Save v-else class="w-4 h-4 shrink-0 text-slate-500" aria-hidden="true" />
                  <span>{{ isSavingPrefs ? 'Saving...' : 'Save Preferences' }}</span>
                </button>
              </section>
            </div>
          </div>

          <!-- Bottom Timelines: Account Activity & Recent Notifications -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-5 sm:gap-6 mb-2">
            <!-- Recent Account Activity -->
            <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col max-h-[420px] md:h-[420px] overflow-hidden min-w-0">
              <div class="px-4 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/70 flex items-center gap-2.5 shrink-0">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Activity class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Recent Account Activity</h3>
              </div>

              <div v-if="!accountActivities.length" class="flex-1 flex items-center justify-center py-12 px-6 text-sm text-slate-400 font-medium">
                No activity yet.
              </div>
              <div v-else class="flex-1 overflow-y-auto p-4 sm:p-6 custom-scrollbar">
                <div class="relative border-l-2 border-slate-200/80 ml-2 space-y-5 py-1">
                  <div v-for="act in accountActivities" :key="act.id" class="relative pl-5 min-w-0">
                    <span class="absolute -left-[7px] top-1 w-3 h-3 rounded-full bg-white border-2 border-[#2563EB] ring-4 ring-white"></span>
                    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-baseline gap-0.5 sm:gap-3 mb-0.5">
                      <h4 class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ act.action }}</h4>
                      <span class="text-[11px] text-slate-400 font-medium whitespace-nowrap shrink-0 tabular-nums">
                        {{ act.date }} • {{ act.time }}
                      </span>
                    </div>
                    <p class="text-xs sm:text-sm text-slate-500 mt-0.5 leading-relaxed break-words">{{ act.desc }}</p>
                  </div>
                </div>
              </div>
            </section>

            <!-- Recent Notifications -->
            <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 flex flex-col max-h-[420px] md:h-[420px] overflow-hidden min-w-0">
              <div class="px-4 sm:px-6 py-4 border-b border-slate-100 bg-slate-50/70 flex items-center gap-2.5 shrink-0">
                <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <Bell class="w-4 h-4" aria-hidden="true" />
                </div>
                <h3 class="text-xs sm:text-sm font-bold text-slate-900 uppercase tracking-wider">Recent Notifications</h3>
              </div>

              <div v-if="!notifications.length" class="flex-1 flex items-center justify-center py-12 px-6 text-sm text-slate-400 font-medium">
                Nothing new.
              </div>
              <div v-else class="flex-1 overflow-y-auto p-4 sm:p-5 custom-scrollbar space-y-2.5">
                <div
                  v-for="noti in notifications"
                  :key="noti.id"
                  class="flex items-start gap-3 p-3.5 bg-slate-50/70 hover:bg-slate-50 rounded-xl border border-slate-200/70 transition-colors min-w-0"
                >
                  <div class="mt-0.5 w-7 h-7 rounded-lg bg-[#2563EB] text-white flex items-center justify-center shrink-0 shadow-sm">
                    <Bell class="w-3.5 h-3.5" aria-hidden="true" />
                  </div>
                  <div class="min-w-0 flex-1">
                    <p class="text-sm font-semibold text-slate-900 leading-snug break-words">{{ noti.title }}</p>
                    <p class="text-[11px] text-slate-500 mt-1 tabular-nums">{{ noti.time }}</p>
                  </div>
                </div>
              </div>

              <div class="p-3.5 sm:px-5 border-t border-slate-100 bg-slate-50/50 shrink-0">
                <router-link
                  to="/admin/notifications"
                  class="w-full py-2.5 px-4 min-h-[38px] text-[#2563EB] text-xs sm:text-sm font-semibold hover:bg-blue-50/80 rounded-xl transition-colors text-center inline-flex items-center justify-center gap-1.5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                >
                  <span>View All Notifications</span>
                  <ChevronRight class="w-4 h-4 shrink-0" aria-hidden="true" />
                </router-link>
              </div>
            </section>
          </div>
        </div>
      </main>
    </div>
  </div>

  <!-- Toast -->
  <Teleport to="body">
    <Transition name="toast">
      <div
        v-if="toast"
        role="status"
        aria-live="polite"
        :class="[
          'fixed top-4 sm:top-6 inset-x-3.5 sm:inset-x-auto sm:right-6 z-[70] px-4 py-3 rounded-xl shadow-lg border text-sm font-semibold text-white flex items-center gap-2.5 sm:max-w-sm font-sans',
          toast.type === 'error'
            ? 'bg-red-600 border-red-500/80'
            : 'bg-emerald-600 border-emerald-500/80'
        ]"
      >
        <AlertTriangle v-if="toast.type === 'error'" class="w-4 h-4 shrink-0" aria-hidden="true" />
        <CheckCircle v-else class="w-4 h-4 shrink-0" aria-hidden="true" />
        <span class="leading-snug break-words">{{ toast.message }}</span>
      </div>
    </Transition>
  </Teleport>

  <!-- Change Password Modal -->
  <Teleport to="body">
    <Transition name="modal" :duration="220">
      <div
        v-if="showPasswordModal"
        class="fixed inset-0 z-[60] flex items-center justify-center p-3.5 sm:p-4 font-sans"
        role="dialog"
        aria-modal="true"
        aria-labelledby="password-modal-title"
      >
        <div
          class="modal-backdrop fixed inset-0 bg-slate-900/55 backdrop-blur-[2px]"
          @click="handlePasswordBackdropClose"
        ></div>

        <div class="modal-panel relative bg-white rounded-2xl shadow-2xl border border-slate-200/80 w-full max-w-md max-h-[90vh] overflow-y-auto custom-scrollbar">
          <div class="p-4 sm:p-5 border-b border-slate-100 bg-slate-50/80 flex items-center justify-between gap-3">
            <div class="flex items-center gap-2.5 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <KeyRound class="w-4 h-4" aria-hidden="true" />
              </div>
              <h3 id="password-modal-title" class="text-lg font-bold text-slate-900 truncate">Change Password</h3>
            </div>
            <button
              type="button"
              @click="closePasswordModal"
              aria-label="Close modal"
              class="p-2 text-slate-400 rounded-lg hover:text-slate-700 hover:bg-slate-200/70 transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            >
              <X class="w-4 h-4" />
            </button>
          </div>

          <form @submit.prevent="submitPasswordChange" class="p-4 sm:p-6 space-y-4">
            <div>
              <label for="pw-current" class="block text-[11px] font-semibold text-slate-600 uppercase tracking-wider mb-1.5">Current Password</label>
              <input
                id="pw-current"
                v-model="pwForm.current"
                type="password"
                autocomplete="current-password"
                class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
              />
            </div>
            <div>
              <label for="pw-next" class="block text-[11px] font-semibold text-slate-600 uppercase tracking-wider mb-1.5">New Password</label>
              <input
                id="pw-next"
                v-model="pwForm.next"
                type="password"
                autocomplete="new-password"
                class="w-full text-sm px-3.5 py-2.5 min-h-[42px] bg-slate-50/80 border border-slate-200 rounded-xl text-slate-800 focus:bg-white focus:outline-none focus:ring-4 focus:ring-[#2563EB]/10 focus:border-[#2563EB] transition-all"
              />
            </div>

            <div
              v-if="pwError"
              role="alert"
              class="p-3 bg-red-50/90 border border-red-200/80 rounded-xl text-xs font-medium text-red-700 flex items-center gap-2"
            >
              <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
              <span class="break-words">{{ pwError }}</span>
            </div>

            <div class="flex flex-col-reverse min-[360px]:flex-row gap-2.5 pt-3 border-t border-slate-100">
              <button
                type="button"
                @click="closePasswordModal"
                class="flex-1 py-2.5 px-4 min-h-[42px] bg-white border border-slate-200 text-slate-700 text-sm font-semibold rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="isChangingPassword"
                class="flex-1 py-2.5 px-4 min-h-[42px] bg-[#2563EB] text-white text-sm font-semibold rounded-xl hover:bg-[#1E40AF] shadow-sm inline-flex items-center justify-center gap-2 disabled:opacity-60 disabled:cursor-not-allowed transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <span v-if="isChangingPassword" class="w-4 h-4 rounded-full border-2 border-white/40 border-t-white animate-spin" aria-hidden="true"></span>
                <span>{{ isChangingPassword ? 'Updating...' : 'Update Password' }}</span>
              </button>
            </div>
          </form>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onBeforeUnmount } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';

// Icons
import {
  User, ShieldCheck, BadgeCheck, Mail, Phone,
  Calendar, Clock, Lock, KeyRound, Bell,
  History, Activity, CheckCircle, AlertTriangle,
  Users, Building2, Pencil, Save, Upload,
  Megaphone, Award, X, Laptop, Smartphone,
  Circle as EmptyDot, ChevronRight, Zap
} from 'lucide-vue-next';

const API_BASE = 'http://127.0.0.1:5000/api/admin';
const router = useRouter();
const authHeaders = () => ({ headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } });

const currentDate = new Date().toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });

const isLoading = ref(true);
const toast = ref(null);
let toastTimer = null;

const showToast = (message, type = 'success') => {
  toast.value = { message, type };
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    toast.value = null;
    toastTimer = null;
  }, 3000);
};

// --- Core state, populated from GET /admin/profile ---
const profile = ref({ name: '', id: '', designation: '', department: '', email: '', phone: '', joinDate: '', avatar: null });
const statsRaw = ref([]);
const personal = ref({});
const permissions = ref([]);
const security = ref({ lastPasswordChange: '—', recoveryEmail: '', activeSessions: 0, trustedDevices: 0 });
const loginHistory = ref([]);
const accountActivities = ref([]);
const notifications = ref([]);
const notificationPrefs = reactive({ email: true, push: true, alerts: true, security: true, dept: false, weekly: true });

const notificationPrefList = [
  { key: 'email',    label: 'Email Notifications' },
  { key: 'push',     label: 'Push Notifications' },
  { key: 'alerts',   label: 'System Alerts' },
  { key: 'security', label: 'Security Alerts' },
  { key: 'dept',     label: 'Department Updates' },
  { key: 'weekly',   label: 'Weekly Reports' },
];

const statIcons = {
  'Years of Service': { icon: Award,     colorClass: 'bg-blue-50 ring-1 ring-inset ring-blue-600/15',       textClass: 'text-[#2563EB]' },
  'Announcements':    { icon: Megaphone, colorClass: 'bg-purple-50 ring-1 ring-inset ring-purple-600/15',   textClass: 'text-purple-600' },
  'Depts Managed':    { icon: Building2, colorClass: 'bg-emerald-50 ring-1 ring-inset ring-emerald-600/15', textClass: 'text-emerald-600' },
  'Officers Managed': { icon: Users,     colorClass: 'bg-orange-50 ring-1 ring-inset ring-orange-600/15',   textClass: 'text-orange-600' },
  'System Actions':   { icon: Activity,  colorClass: 'bg-teal-50 ring-1 ring-inset ring-teal-600/15',       textClass: 'text-teal-600' },
  'Last Login':       { icon: Clock,     colorClass: 'bg-slate-100 ring-1 ring-inset ring-slate-500/15',    textClass: 'text-slate-600' },
};
const DEFAULT_STAT_META = { icon: Activity, colorClass: 'bg-slate-100 ring-1 ring-inset ring-slate-500/15', textClass: 'text-slate-600' };
const decoratedStats = computed(() => statsRaw.value.map(s => ({ ...s, ...(statIcons[s.label] || DEFAULT_STAT_META) })));
const statValue = (label) => statsRaw.value.find(s => s.label === label)?.value ?? '—';

const avatarSrc = computed(() =>
  profile.value.avatar
    ? (profile.value.avatar.startsWith('http') ? profile.value.avatar : `http://127.0.0.1:5000${profile.value.avatar}`)
    : `https://ui-avatars.com/api/?name=${encodeURIComponent(profile.value.name || 'Admin')}&background=2563EB&color=fff`
);

const formattedAddress = computed(() => {
  const p = personal.value;
  const parts = [p.address, p.city, p.state, p.country].filter(Boolean);
  if (!parts.length) return 'Not set';
  return parts.join(', ') + (p.zip ? ` - ${p.zip}` : '');
});

const completionPct = computed(() => {
  const checks = [profile.value.avatar, personal.value.emergency, personal.value.address, personal.value.dob];
  const filled = checks.filter(Boolean).length;
  return Math.round((filled / checks.length) * 100);
});

const quickActions = [
  { name: 'Edit Profile',      icon: Pencil,      handler: () => startEdit() },
  { name: 'Security Settings', icon: ShieldCheck, handler: () => document.getElementById('security-section')?.scrollIntoView({ behavior: 'smooth' }) },
  { name: 'Activity Logs',     icon: History,     handler: () => router.push('/admin/activitylogs') },
  { name: 'Change Password',   icon: KeyRound,    handler: () => { showPasswordModal.value = true; } },
];

// --- Fetch everything ---
const fetchProfile = async () => {
  isLoading.value = true;
  try {
    const { data } = await axios.get(`${API_BASE}/profile`, authHeaders());
    profile.value = data.profile;
    statsRaw.value = data.stats;
    personal.value = data.personal;
    permissions.value = data.permissions;
    security.value = data.security;
    loginHistory.value = data.loginHistory;
    accountActivities.value = data.accountActivities;
    Object.assign(notificationPrefs, data.notificationPrefs);
  } catch (err) {
    showToast('Failed to load profile.', 'error');
    console.error(err);
  } finally {
    isLoading.value = false;
  }
};

const fetchNotifications = async () => {
  try {
    const { data } = await axios.get(`${API_BASE}/notifications`, authHeaders());
    notifications.value = (data.notifications || []).slice(0, 6).map(n => ({
      id: n.id, title: n.title || n.message, time: new Date(n.created_at).toLocaleString(),
    }));
  } catch (err) {
    console.error('Notifications fetch error:', err);
  }
};

// --- Edit personal/profile info ---
const isEditing = ref(false);
const isSaving = ref(false);
const editForm = reactive({});

const startEdit = () => {
  Object.assign(editForm, {
    name: profile.value.name, phone: profile.value.phone, designation: profile.value.designation,
    dob: personal.value.dob_iso || '',
    gender: personal.value.gender || '', nationality: personal.value.nationality || '',
    address: personal.value.address || '', city: personal.value.city || '',
    state: personal.value.state || '', zip: personal.value.zip || '',
    emergency: personal.value.emergency || '', recoveryEmail: security.value.recoveryEmail || '',
  });
  isEditing.value = true;
};
const cancelEdit = () => { isEditing.value = false; };

const saveEdit = async () => {
  isSaving.value = true;
  try {
    await axios.put(`${API_BASE}/profile`, { ...editForm }, authHeaders());
    await fetchProfile();
    isEditing.value = false;
    showToast('Profile updated successfully.');
  } catch (err) {
    showToast(err.response?.data?.message || 'Failed to update profile.', 'error');
  } finally {
    isSaving.value = false;
  }
};

// --- Avatar upload ---
const avatarInput = ref(null);
const isUploadingPhoto = ref(false);
const triggerAvatarPick = () => avatarInput.value?.click();
const onAvatarChosen = async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  isUploadingPhoto.value = true;
  try {
    const formData = new FormData();
    formData.append('photo', file);
    const { data } = await axios.post(`${API_BASE}/profile/photo`, formData, {
      headers: { ...authHeaders().headers, 'Content-Type': 'multipart/form-data' }
    });
    profile.value.avatar = data.profilePhoto;

    const storedUser = JSON.parse(localStorage.getItem('user') || 'null');
    if (storedUser) {
      storedUser.profilePhoto = data.profilePhoto;
      localStorage.setItem('user', JSON.stringify(storedUser));
      window.dispatchEvent(new Event('user-updated'));
    }

    showToast('Photo updated.');
  } catch (err) {
    showToast(err.response?.data?.message || 'Failed to upload photo.', 'error');
  } finally {
    isUploadingPhoto.value = false;
    e.target.value = '';
  }
};

// --- Notification preferences ---
const isSavingPrefs = ref(false);
const savePrefs = async () => {
  isSavingPrefs.value = true;
  try {
    await axios.put(`${API_BASE}/profile/notification-preferences`, { ...notificationPrefs }, authHeaders());
    showToast('Preferences saved.');
  } catch (err) {
    showToast('Failed to save preferences.', 'error');
  } finally {
    isSavingPrefs.value = false;
  }
};

// --- Sessions ---
const showSessions = ref(false);
const isLoadingSessions = ref(false);
const sessions = ref([]);
const toggleSessions = async () => {
  showSessions.value = !showSessions.value;
  if (showSessions.value) {
    isLoadingSessions.value = true;
    try {
      const { data } = await axios.get(`${API_BASE}/profile/sessions`, authHeaders());
      sessions.value = data.sessions;
    } catch (err) {
      showToast('Failed to load sessions.', 'error');
    } finally {
      isLoadingSessions.value = false;
    }
  }
};
const endSession = async (id) => {
  try {
    await axios.delete(`${API_BASE}/profile/sessions/${id}`, authHeaders());
    sessions.value = sessions.value.filter(s => s.id !== id);
    security.value.activeSessions = Math.max(0, security.value.activeSessions - 1);
    showToast('Session ended.');
  } catch (err) {
    showToast(err.response?.data?.message || 'Failed to end session.', 'error');
  }
};

// --- Change password ---
const showPasswordModal = ref(false);
const isChangingPassword = ref(false);
const pwError = ref('');
const pwForm = reactive({ current: '', next: '' });
const closePasswordModal = () => {
  showPasswordModal.value = false;
  pwForm.current = '';
  pwForm.next = '';
  pwError.value = '';
};
const handlePasswordBackdropClose = () => {
  if (!isChangingPassword.value) closePasswordModal();
};
const submitPasswordChange = async () => {
  pwError.value = '';
  if (!pwForm.current || !pwForm.next) { pwError.value = 'Both fields are required.'; return; }
  isChangingPassword.value = true;
  try {
    await axios.post('http://127.0.0.1:5000/api/change-password',
      { currentPassword: pwForm.current, newPassword: pwForm.next }, authHeaders());
    showToast('Password changed successfully.');
    closePasswordModal();
    await fetchProfile();
  } catch (err) {
    pwError.value = err.response?.data?.message || 'Failed to change password.';
  } finally {
    isChangingPassword.value = false;
  }
};

const handleKeydown = (e) => {
  if (e.key === 'Escape' && showPasswordModal.value && !isChangingPassword.value) {
    closePasswordModal();
  }
};

onMounted(() => {
  window.addEventListener('keydown', handleKeydown);
  fetchProfile();
  fetchNotifications();
});

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown);
  if (toastTimer) clearTimeout(toastTimer);
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Subtle Cover Banner Texture */
.banner-pattern {
  background-image: radial-gradient(rgba(255, 255, 255, 0.45) 1px, transparent 1px);
  background-size: 18px 18px;
}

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
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

/* Toast Transition */
.toast-enter-active,
.toast-leave-active { transition: opacity 0.2s ease, transform 0.24s cubic-bezier(0.16, 1, 0.3, 1); }
.toast-enter-from,
.toast-leave-to { opacity: 0; transform: translateY(-10px); }

/* Modal Transition */
.modal-enter-active .modal-backdrop,
.modal-leave-active .modal-backdrop { transition: opacity 0.18s ease; }
.modal-enter-from .modal-backdrop,
.modal-leave-to .modal-backdrop { opacity: 0; }

.modal-enter-active .modal-panel,
.modal-leave-active .modal-panel { transition: opacity 0.2s ease, transform 0.22s cubic-bezier(0.16, 1, 0.3, 1); }
.modal-enter-from .modal-panel,
.modal-leave-to .modal-panel { opacity: 0; transform: scale(0.96) translateY(6px); }
</style>