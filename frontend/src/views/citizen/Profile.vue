<template>
  <div class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Page Header -->
    <header class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-5 sm:p-6">
        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight leading-tight">
          My Profile
        </h1>
        <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed">
          Manage your personal information and account settings.
        </p>
      </div>
    </header>

    <!-- Role-based Complaint Summary -->
    <section
      v-if="userRole === 'Citizen'"
      aria-label="Complaint summary"
      class="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-5"
    >
      <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-blue-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 flex flex-col justify-between gap-2.5 min-w-0 group">
        <div class="flex items-start justify-between gap-2">
          <span class="text-xs sm:text-sm font-medium text-slate-500 leading-snug break-words min-w-0">Total Complaints</span>
          <div class="w-8 h-8 sm:w-10 sm:h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200">
            <ClipboardList class="w-4 h-4 sm:w-5 sm:h-5" aria-hidden="true" />
          </div>
        </div>
        <span class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight leading-none tabular-nums">
          {{ complaintStats.total }}
        </span>
      </div>

      <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-amber-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 flex flex-col justify-between gap-2.5 min-w-0 group">
        <div class="flex items-start justify-between gap-2">
          <span class="text-xs sm:text-sm font-medium text-slate-500 leading-snug break-words min-w-0">Pending</span>
          <div class="w-8 h-8 sm:w-10 sm:h-10 rounded-xl bg-amber-50 text-amber-600 ring-1 ring-inset ring-amber-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200">
            <Clock class="w-4 h-4 sm:w-5 sm:h-5" aria-hidden="true" />
          </div>
        </div>
        <span class="text-2xl sm:text-3xl font-extrabold text-amber-500 tracking-tight leading-none tabular-nums">
          {{ complaintStats.pending }}
        </span>
      </div>

      <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-emerald-300/80 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 flex flex-col justify-between gap-2.5 min-w-0 group">
        <div class="flex items-start justify-between gap-2">
          <span class="text-xs sm:text-sm font-medium text-slate-500 leading-snug break-words min-w-0">Resolved</span>
          <div class="w-8 h-8 sm:w-10 sm:h-10 rounded-xl bg-emerald-50 text-[#22C55E] ring-1 ring-inset ring-emerald-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200">
            <CheckCircle class="w-4 h-4 sm:w-5 sm:h-5" aria-hidden="true" />
          </div>
        </div>
        <span class="text-2xl sm:text-3xl font-extrabold text-[#22C55E] tracking-tight leading-none tabular-nums">
          {{ complaintStats.resolved }}
        </span>
      </div>

      <div class="bg-white p-4 sm:p-5 rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 hover:border-slate-300 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 flex flex-col justify-between gap-2.5 min-w-0 group">
        <div class="flex items-start justify-between gap-2">
          <span class="text-xs sm:text-sm font-medium text-slate-500 leading-snug break-words min-w-0">Closed</span>
          <div class="w-8 h-8 sm:w-10 sm:h-10 rounded-xl bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-500/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform duration-200">
            <Archive class="w-4 h-4 sm:w-5 sm:h-5" aria-hidden="true" />
          </div>
        </div>
        <span class="text-2xl sm:text-3xl font-extrabold text-slate-500 tracking-tight leading-none tabular-nums">
          {{ complaintStats.closed }}
        </span>
      </div>
    </section>

    <!-- Main Layout Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Profile & Account Info -->
      <aside class="lg:col-span-4 lg:sticky lg:top-24 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 gap-5 sm:gap-6 content-start min-w-0">

        <!-- Profile Card -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden min-w-0">
          <!-- Subtle Brand Banner -->
          <div class="h-20 sm:h-24 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] relative" aria-hidden="true">
            <div class="absolute inset-0 avatar-banner-pattern opacity-25"></div>
          </div>

          <div class="px-5 pb-6 sm:px-6 flex flex-col items-center text-center">
            <div class="relative -mt-14 sm:-mt-16 mb-4 group">
              <div class="relative w-28 h-28 sm:w-32 sm:h-32 rounded-full overflow-hidden ring-4 ring-white shadow-lg bg-gradient-to-br from-slate-100 to-slate-200 flex items-center justify-center">
                <img v-if="photoUrl" :src="photoUrl" alt="Profile Picture" class="w-full h-full object-cover" />
                <span v-else class="text-2xl sm:text-3xl font-extrabold text-slate-500 tracking-tight select-none">{{ initials }}</span>
                <div
                  v-if="isUploadingPhoto"
                  class="absolute inset-0 rounded-full bg-white/80 backdrop-blur-[1px] flex items-center justify-center"
                >
                  <span class="w-6 h-6 border-2 border-slate-300 border-t-[#2563EB] rounded-full animate-spin"></span>
                </div>
              </div>
              <input ref="photoInput" type="file" accept=".png,.jpg,.jpeg" class="hidden" @change="onPhotoSelected" />
              <button
                type="button"
                aria-label="Upload profile picture"
                @click="photoInput?.click()"
                :disabled="isUploadingPhoto"
                class="absolute bottom-0.5 right-0.5 w-10 h-10 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-95 text-white rounded-full shadow-md ring-2 ring-white flex items-center justify-center transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 focus-visible:ring-[#2563EB] disabled:opacity-60 disabled:cursor-not-allowed"
              >
                <Camera class="w-4 h-4 sm:w-5 sm:h-5" aria-hidden="true" />
              </button>
            </div>

            <button
              v-if="photoUrl"
              type="button"
              @click="removePhoto"
              :disabled="isUploadingPhoto"
              class="inline-flex items-center gap-1.5 text-xs font-semibold text-slate-500 hover:text-red-600 transition-colors -mt-1.5 mb-3 px-2.5 py-1 rounded-lg hover:bg-red-50 disabled:opacity-60 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/40"
            >
              <Trash2 class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
              <span>Remove photo</span>
            </button>

            <p
              v-if="photoError"
              role="alert"
              class="inline-flex items-center justify-center gap-1.5 text-xs font-medium text-red-600 bg-red-50 border border-red-200/80 rounded-lg px-3 py-1.5 mb-3 max-w-full break-words"
            >
              <AlertCircle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
              <span>{{ photoError }}</span>
            </p>

            <h2 class="text-lg sm:text-xl font-extrabold text-slate-900 tracking-tight break-words max-w-full leading-snug mb-1">
              {{ profileForm.fullName }}
            </h2>
            <p class="text-xs sm:text-sm font-semibold text-[#2563EB] mb-4">{{ userRole }}</p>

            <div class="inline-flex items-center gap-1.5 px-3.5 py-1.5 bg-emerald-50 text-emerald-700 ring-1 ring-inset ring-emerald-600/20 rounded-full text-[11px] font-bold tracking-wider uppercase">
              <Check class="w-3.5 h-3.5 stroke-[2.5] shrink-0" aria-hidden="true" />
              <span>Verified Account</span>
            </div>
          </div>
        </section>

        <!-- Account Information Card -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 min-w-0">
          <div class="flex items-center gap-3 mb-5">
            <div class="w-9 h-9 rounded-xl bg-slate-100 text-slate-600 ring-1 ring-inset ring-slate-500/15 flex items-center justify-center shrink-0">
              <Shield class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">
              Account Information
            </h3>
          </div>

          <div class="divide-y divide-slate-100">
            <div class="flex items-start justify-between gap-3 py-3 first:pt-0">
              <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Account ID</span>
              <span class="text-xs sm:text-sm font-bold font-mono text-slate-900 bg-slate-100 ring-1 ring-inset ring-slate-200/80 px-2 py-0.5 rounded-md text-right break-all tabular-nums">
                {{ profileForm.accountId }}
              </span>
            </div>
            <div class="flex items-center justify-between gap-3 py-3">
              <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Status</span>
              <span class="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-700 bg-emerald-50 ring-1 ring-inset ring-emerald-600/20 px-2.5 py-0.5 rounded-full">
                <span class="w-1.5 h-1.5 rounded-full bg-[#22C55E]" aria-hidden="true"></span>
                Active
              </span>
            </div>
            <div class="flex items-start justify-between gap-3 py-3">
              <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Registered On</span>
              <span class="text-xs sm:text-sm font-semibold text-slate-900 text-right break-words min-w-0 tabular-nums">
                {{ profileForm.memberSince }}
              </span>
            </div>
            <div class="flex items-start justify-between gap-3 py-3 last:pb-0">
              <span class="text-xs sm:text-sm font-medium text-slate-500 shrink-0">Last Login</span>
              <span class="text-xs sm:text-sm font-semibold text-slate-900 text-right break-words min-w-0 tabular-nums">
                {{ profileForm.lastLogin || 'N/A' }}
              </span>
            </div>
          </div>
        </section>

      </aside>

      <!-- Right Column: Forms -->
      <div class="lg:col-span-8 space-y-5 sm:space-y-6 min-w-0">

        <!-- Personal Information Form -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-7 min-w-0">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3.5 sm:gap-4 mb-6 pb-5 border-b border-slate-100">
            <div class="flex items-center gap-3 min-w-0">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <User class="w-[18px] h-[18px]" aria-hidden="true" />
              </div>
              <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight truncate">
                Personal Information
              </h3>
            </div>
            <button
              v-if="!isEditingProfile"
              type="button"
              @click="toggleEdit"
              class="w-full sm:w-auto min-h-[40px] inline-flex items-center justify-center gap-2 text-sm font-semibold text-[#2563EB] bg-blue-50/90 hover:bg-[#2563EB] hover:text-white ring-1 ring-inset ring-blue-600/20 hover:ring-[#2563EB] px-4 py-2 rounded-xl transition-all duration-200 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-1"
            >
              <Pencil class="w-4 h-4 shrink-0" aria-hidden="true" />
              <span>Edit Profile</span>
            </button>
          </div>

          <!-- Profile Success / Submit Error Feedback -->
          <div
            v-if="profileSuccess"
            role="status"
            class="mb-5 flex items-center gap-2.5 px-4 py-3 rounded-xl bg-emerald-50 border border-emerald-200/80 text-sm font-medium text-emerald-800"
          >
            <CheckCircle class="w-4 h-4 text-emerald-600 shrink-0" aria-hidden="true" />
            <span>{{ profileSuccess }}</span>
          </div>
          <div
            v-if="profileErrors.submit"
            role="alert"
            class="mb-5 flex items-center gap-2.5 px-4 py-3 rounded-xl bg-red-50 border border-red-200/80 text-sm font-medium text-red-700"
          >
            <AlertCircle class="w-4 h-4 text-red-500 shrink-0" aria-hidden="true" />
            <span>{{ profileErrors.submit }}</span>
          </div>

          <form @submit.prevent="saveProfile" novalidate class="grid grid-cols-1 sm:grid-cols-2 gap-x-5 gap-y-4 sm:gap-y-5">
            <!-- Full Name -->
            <div class="sm:col-span-2 min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Full Name</label>
              <input
                v-model="profileForm.fullName"
                type="text"
                :disabled="!isEditingProfile"
                :class="inputClasses(profileErrors.fullName, !isEditingProfile)"
              />
              <span v-if="profileErrors.fullName" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.fullName }}</span>
            </div>

            <!-- Email -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Email Address</label>
              <div class="relative">
                <Mail class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  v-model="profileForm.email"
                  type="email"
                  :disabled="!isEditingProfile"
                  :class="[inputClasses(profileErrors.email, !isEditingProfile), 'pl-10']"
                />
              </div>
              <span v-if="profileErrors.email" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.email }}</span>
            </div>

            <!-- Mobile -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Mobile Number</label>
              <div class="relative">
                <Phone class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  v-model="profileForm.mobile"
                  type="text"
                  maxlength="10"
                  :disabled="!isEditingProfile"
                  :class="[inputClasses(profileErrors.mobile, !isEditingProfile), 'pl-10 tabular-nums']"
                />
              </div>
              <span v-if="profileErrors.mobile" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.mobile }}</span>
            </div>

            <!-- Address -->
            <div class="sm:col-span-2 min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Residential Address</label>
              <div class="relative">
                <MapPin class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  v-model="profileForm.address"
                  type="text"
                  :disabled="!isEditingProfile"
                  :class="[inputClasses(profileErrors.address, !isEditingProfile), 'pl-10']"
                />
              </div>
              <span v-if="profileErrors.address" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.address }}</span>
            </div>

            <!-- City -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">City</label>
              <div class="relative">
                <Building class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  v-model="profileForm.city"
                  type="text"
                  :disabled="!isEditingProfile"
                  :class="[inputClasses(profileErrors.city, !isEditingProfile), 'pl-10']"
                />
              </div>
              <span v-if="profileErrors.city" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.city }}</span>
            </div>

            <!-- State -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">State</label>
              <input
                v-model="profileForm.state"
                type="text"
                :disabled="!isEditingProfile"
                :class="inputClasses(profileErrors.state, !isEditingProfile)"
              />
              <span v-if="profileErrors.state" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.state }}</span>
            </div>

            <!-- Pincode -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Pincode</label>
              <input
                v-model="profileForm.pincode"
                type="text"
                maxlength="6"
                :disabled="!isEditingProfile"
                :class="[inputClasses(profileErrors.pincode, !isEditingProfile), 'tabular-nums']"
              />
              <span v-if="profileErrors.pincode" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.pincode }}</span>
            </div>

            <!-- Gender -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Gender</label>
              <div class="relative">
                <select
                  v-model="profileForm.gender"
                  :disabled="!isEditingProfile"
                  :class="[
                    inputClasses(profileErrors.gender, !isEditingProfile),
                    'appearance-none pr-10',
                    isEditingProfile ? 'cursor-pointer' : 'cursor-not-allowed'
                  ]"
                >
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                  <option value="Other">Other</option>
                </select>
                <ChevronDown
                  class="w-4 h-4 text-slate-400 absolute right-3.5 top-1/2 -translate-y-1/2 pointer-events-none"
                  aria-hidden="true"
                />
              </div>
              <span v-if="profileErrors.gender" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.gender }}</span>
            </div>

            <!-- Date of Birth -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                Date of Birth <span class="text-slate-400 font-normal">(Optional)</span>
              </label>
              <input
                v-model="profileForm.dob"
                type="date"
                :disabled="!isEditingProfile"
                :class="[inputClasses(profileErrors.dob, !isEditingProfile), 'tabular-nums']"
              />
              <span v-if="profileErrors.dob" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.dob }}</span>
            </div>

            <!-- Nationality -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                Nationality <span class="text-slate-400 font-normal">(Optional)</span>
              </label>
              <input
                v-model="profileForm.nationality"
                type="text"
                :disabled="!isEditingProfile"
                :class="inputClasses(false, !isEditingProfile)"
                placeholder="e.g., Indian"
              />
            </div>

            <!-- Emergency Contact -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                Emergency Contact <span class="text-slate-400 font-normal">(Optional)</span>
              </label>
              <div class="relative">
                <Phone class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  v-model="profileForm.emergencyContact"
                  type="text"
                  maxlength="10"
                  :disabled="!isEditingProfile"
                  :class="[inputClasses(profileErrors.emergencyContact, !isEditingProfile), 'pl-10 tabular-nums']"
                  placeholder="10-digit contact number"
                />
              </div>
              <span v-if="profileErrors.emergencyContact" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.emergencyContact }}</span>
            </div>

            <!-- Recovery Email -->
            <div class="min-w-0">
              <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                Recovery Email <span class="text-slate-400 font-normal">(Optional)</span>
              </label>
              <div class="relative">
                <Mail class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                <input
                  v-model="profileForm.recoveryEmail"
                  type="email"
                  :disabled="!isEditingProfile"
                  :class="[inputClasses(profileErrors.recoveryEmail, !isEditingProfile), 'pl-10']"
                  placeholder="Alternate email for account recovery"
                />
              </div>
              <span v-if="profileErrors.recoveryEmail" class="text-red-600 text-xs font-medium mt-1.5 block">{{ profileErrors.recoveryEmail }}</span>
            </div>

            <!-- Action Buttons -->
            <div
              v-if="isEditingProfile"
              class="sm:col-span-2 flex flex-col-reverse sm:flex-row sm:items-center sm:justify-end gap-2.5 sm:gap-3 mt-2 pt-5 border-t border-slate-100"
            >
              <button
                type="button"
                @click="cancelEdit"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2.5 text-sm font-semibold text-slate-700 bg-white border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="isSavingProfile"
                class="w-full sm:w-auto min-h-[42px] px-6 py-2.5 text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] rounded-xl transition-all duration-200 shadow-sm hover:shadow inline-flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <span
                  v-if="isSavingProfile"
                  class="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"
                  aria-hidden="true"
                ></span>
                <span>Save Changes</span>
              </button>
            </div>
          </form>
        </section>

        <!-- Change Password Form -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-7 min-w-0">
          <div class="flex items-center gap-3 mb-6 pb-5 border-b border-slate-100">
            <div class="w-9 h-9 rounded-xl bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-500/15 flex items-center justify-center shrink-0">
              <Lock class="w-[18px] h-[18px]" aria-hidden="true" />
            </div>
            <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight">
              Security Settings
            </h3>
          </div>

          <!-- Password Success / Submit Error Feedback -->
          <div
            v-if="passwordSuccess"
            role="status"
            class="mb-5 flex items-center gap-2.5 px-4 py-3 rounded-xl bg-emerald-50 border border-emerald-200/80 text-sm font-medium text-emerald-800"
          >
            <CheckCircle class="w-4 h-4 text-emerald-600 shrink-0" aria-hidden="true" />
            <span>{{ passwordSuccess }}</span>
          </div>
          <div
            v-if="passwordErrors.submit"
            role="alert"
            class="mb-5 flex items-center gap-2.5 px-4 py-3 rounded-xl bg-red-50 border border-red-200/80 text-sm font-medium text-red-700"
          >
            <AlertCircle class="w-4 h-4 text-red-500 shrink-0" aria-hidden="true" />
            <span>{{ passwordErrors.submit }}</span>
          </div>

          <form @submit.prevent="updatePassword" novalidate class="space-y-5">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-5">
              <!-- Current Password -->
              <div class="sm:col-span-2 min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Current Password</label>
                <div class="relative">
                  <input
                    v-model="passwordForm.current"
                    :type="showPasswords.current ? 'text' : 'password'"
                    :class="[inputClasses(passwordErrors.current, false), 'pr-11']"
                    placeholder="Enter current password"
                  />
                  <button
                    type="button"
                    :aria-label="showPasswords.current ? 'Hide current password' : 'Show current password'"
                    @click="showPasswords.current = !showPasswords.current"
                    class="absolute right-2.5 top-1/2 -translate-y-1/2 p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    <EyeOff v-if="showPasswords.current" class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                    <Eye v-else class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                  </button>
                </div>
                <span v-if="passwordErrors.current" class="text-red-600 text-xs font-medium mt-1.5 block">{{ passwordErrors.current }}</span>
              </div>

              <!-- New Password -->
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">New Password</label>
                <div class="relative">
                  <input
                    v-model="passwordForm.new"
                    :type="showPasswords.new ? 'text' : 'password'"
                    :class="[inputClasses(passwordErrors.new, false), 'pr-11']"
                    placeholder="Enter new password"
                  />
                  <button
                    type="button"
                    :aria-label="showPasswords.new ? 'Hide new password' : 'Show new password'"
                    @click="showPasswords.new = !showPasswords.new"
                    class="absolute right-2.5 top-1/2 -translate-y-1/2 p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    <EyeOff v-if="showPasswords.new" class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                    <Eye v-else class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                  </button>
                </div>
                <span v-if="passwordErrors.new" class="text-red-600 text-xs font-medium mt-1.5 block">{{ passwordErrors.new }}</span>
              </div>

              <!-- Confirm Password -->
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Confirm New Password</label>
                <div class="relative">
                  <input
                    v-model="passwordForm.confirm"
                    :type="showPasswords.confirm ? 'text' : 'password'"
                    :class="[inputClasses(passwordErrors.confirm, false), 'pr-11']"
                    placeholder="Confirm new password"
                  />
                  <button
                    type="button"
                    :aria-label="showPasswords.confirm ? 'Hide confirm password' : 'Show confirm password'"
                    @click="showPasswords.confirm = !showPasswords.confirm"
                    class="absolute right-2.5 top-1/2 -translate-y-1/2 p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    <EyeOff v-if="showPasswords.confirm" class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                    <Eye v-else class="w-4 h-4 sm:w-[18px] sm:h-[18px]" aria-hidden="true" />
                  </button>
                </div>
                <span v-if="passwordErrors.confirm" class="text-red-600 text-xs font-medium mt-1.5 block">{{ passwordErrors.confirm }}</span>
              </div>
            </div>

            <div class="flex flex-col sm:flex-row sm:items-center gap-2.5 sm:gap-3 pt-2">
              <button
                type="submit"
                :disabled="isUpdatingPassword"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2.5 text-sm font-semibold text-white bg-slate-800 hover:bg-slate-900 active:scale-[0.99] rounded-xl transition-all duration-200 shadow-sm hover:shadow inline-flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-500/40 focus-visible:ring-offset-1"
              >
                <span
                  v-if="isUpdatingPassword"
                  class="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"
                  aria-hidden="true"
                ></span>
                <span>Update Password</span>
              </button>
              <button
                type="button"
                @click="resetPasswordForm"
                class="w-full sm:w-auto min-h-[42px] px-5 py-2.5 text-sm font-semibold text-slate-600 hover:text-slate-900 hover:bg-slate-100 rounded-xl transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Reset
              </button>
            </div>
          </form>
        </section>

      </div>
    </div>

    <!-- Dashboard Footer -->
    <footer class="max-w-7xl mx-auto mt-8 sm:mt-10 pt-5 pb-2 border-t border-slate-200/80">
      <p class="text-center text-xs sm:text-sm text-slate-500">&copy; 2026 CivicDesk. All rights reserved.</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import {
  User, Mail, Phone, MapPin, Building,
  Lock, Eye, EyeOff, Shield, Check,
  Camera, ClipboardList, Clock, CheckCircle,
  Archive, ChevronDown, Pencil, AlertCircle, Trash2
} from 'lucide-vue-next'

// --- State ---
const userRole = ref('Citizen') // Options: 'Citizen', 'Civic Officer', 'Field Worker'
const router = useRouter()
const isEditingProfile = ref(false)
const isSavingProfile = ref(false)
const isUpdatingPassword = ref(false)
const profileSuccess = ref('')
const passwordSuccess = ref('')

const currentUser = ref(JSON.parse(localStorage.getItem('user') || 'null'))

const complaintStats = reactive({ total: 0, pending: 0, resolved: 0, closed: 0 })

const fetchComplaintStats = async () => {
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/complaints/summary', {
      headers: { Authorization: `Bearer ${token}` }
    })
    Object.assign(complaintStats, {
      total: data.summary.total,
      pending: data.summary.pending,
      resolved: data.summary.resolved,
      closed: data.summary.closed,
    })
  } catch (err) {
    console.error('Complaint stats fetch error:', err)
  }
}

// Original data to revert changes on cancel
let originalProfileData = {}

const profileForm = reactive({
  fullName: '', email: '', mobile: '',
  address: '', city: '', state: '', pincode: '', gender: '',
  dob: '', nationality: '', emergencyContact: '', recoveryEmail: '',
  accountId: '', memberSince: '', lastLogin: ''
})

const fetchProfile = async () => {
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/profile', {
      headers: { Authorization: `Bearer ${token}` }
    })
    const u = data.profile
    Object.assign(profileForm, {
      fullName: u.fullName || '',
      email: u.email || '',
      mobile: u.mobile || '',
      address: u.address || '',
      city: u.city || '',
      state: u.state || '',
      pincode: u.pincode || '',
      gender: u.gender || '',
      dob: u.dob || '',
      nationality: u.nationality || '',
      emergencyContact: u.emergencyContact || '',
      recoveryEmail: u.recoveryEmail || '',
      accountId: u.accountId || '',
      memberSince: u.memberSince || '',
      lastLogin: u.lastLogin || ''
    })
    // Keep the header avatar (which reads from localStorage) in sync too.
    currentUser.value = { ...currentUser.value, profilePhoto: u.profilePhoto || null }
    localStorage.setItem('user', JSON.stringify(currentUser.value))
    window.dispatchEvent(new Event('user-updated')) // live-refresh navbar avatar/name in DashboardLayout
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
  }
}
onMounted(() => {
  fetchProfile()
  if (userRole.value === 'Citizen') fetchComplaintStats()
})

const photoInput = ref(null)
const isUploadingPhoto = ref(false)
const photoError = ref('')
const photoUrl = computed(() => currentUser.value?.profilePhoto ? `http://127.0.0.1:5000${currentUser.value.profilePhoto}` : '')
const initials = computed(() => {
  const name = profileForm.fullName
  if (!name) return '?'
  return name.trim().split(/\s+/).slice(0, 2).map(n => n[0]?.toUpperCase()).join('')
})

const ALLOWED_PHOTO_TYPES = ['image/png', 'image/jpeg']
const MAX_PHOTO_BYTES = 5 * 1024 * 1024

const onPhotoSelected = async (e) => {
  const file = e.target.files[0]
  e.target.value = '' // allow re-selecting the same file later
  if (!file) return

  photoError.value = ''
  if (!ALLOWED_PHOTO_TYPES.includes(file.type)) {
    photoError.value = 'Only PNG and JPEG images are allowed.'
    return
  }
  if (file.size > MAX_PHOTO_BYTES) {
    photoError.value = 'Image exceeds the 5MB size limit.'
    return
  }

  isUploadingPhoto.value = true
  try {
    const token = localStorage.getItem('token')
    const formData = new FormData()
    formData.append('photo', file)
    const { data } = await axios.post('http://127.0.0.1:5000/api/citizen/profile/photo', formData, {
      headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'multipart/form-data' }
    })
    currentUser.value = { ...currentUser.value, profilePhoto: data.profilePhoto }
    localStorage.setItem('user', JSON.stringify(currentUser.value))
    window.dispatchEvent(new Event('user-updated')) // live-refresh navbar avatar/name in DashboardLayout
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    photoError.value = err.response?.data?.message || 'Upload failed. Please try again.'
  } finally {
    isUploadingPhoto.value = false
  }
}

const removePhoto = async () => {
  isUploadingPhoto.value = true
  photoError.value = ''
  try {
    const token = localStorage.getItem('token')
    await axios.delete('http://127.0.0.1:5000/api/citizen/profile/photo', {
      headers: { Authorization: `Bearer ${token}` }
    })
    currentUser.value = { ...currentUser.value, profilePhoto: null }
    localStorage.setItem('user', JSON.stringify(currentUser.value))
    window.dispatchEvent(new Event('user-updated')) // live-refresh navbar avatar/name in DashboardLayout
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    photoError.value = 'Could not remove photo. Please try again.'
  } finally {
    isUploadingPhoto.value = false
  }
}

const passwordForm = reactive({
  current: '',
  new: '',
  confirm: ''
})

const showPasswords = reactive({
  current: false,
  new: false,
  confirm: false
})

const profileErrors = reactive({})
const passwordErrors = reactive({})

// --- Helpers ---
const inputClasses = (hasError, isDisabled) => {
  return [
    'w-full min-h-[42px] px-4 py-2.5 border rounded-xl text-sm transition-all duration-200 placeholder:text-slate-400 focus:outline-none focus:ring-2',
    isDisabled
      ? 'bg-slate-50/85 border-slate-200/80 text-slate-600 cursor-not-allowed'
      : hasError
        ? 'bg-red-50/40 border-red-400 focus:border-red-500 focus:ring-red-200 text-slate-900'
        : 'bg-white border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/20 text-slate-900 shadow-[0_1px_2px_rgba(15,23,42,0.03)]'
  ]
}

// --- Methods ---
const toggleEdit = () => {
  originalProfileData = { ...profileForm }
  isEditingProfile.value = true
  Object.keys(profileErrors).forEach(key => delete profileErrors[key])
}

const cancelEdit = () => {
  Object.assign(profileForm, originalProfileData)
  isEditingProfile.value = false
  Object.keys(profileErrors).forEach(key => delete profileErrors[key])
}

const validateProfile = () => {
  let isValid = true
  Object.keys(profileErrors).forEach(key => delete profileErrors[key])

  if (!profileForm.fullName.trim()) {
    profileErrors.fullName = 'Full Name is required'
    isValid = false
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(profileForm.email)) {
    profileErrors.email = 'Valid email is required'
    isValid = false
  }

  if (!/^\d{10}$/.test(profileForm.mobile)) {
    profileErrors.mobile = 'Enter a valid 10-digit mobile number'
    isValid = false
  }

  if (!profileForm.address.trim()) profileErrors.address = 'Address is required', isValid = false
  if (!profileForm.city.trim()) profileErrors.city = 'City is required', isValid = false
  if (!profileForm.state.trim()) profileErrors.state = 'State is required', isValid = false
  if (!profileForm.gender.trim()) profileErrors.gender = 'Gender is required', isValid = false

  if (!/^\d{6}$/.test(profileForm.pincode)) {
    profileErrors.pincode = 'Enter a valid 6-digit pincode'
    isValid = false
  }

  if (profileForm.dob) {
    const dobDate = new Date(profileForm.dob)
    const ageYears = (Date.now() - dobDate.getTime()) / (1000 * 60 * 60 * 24 * 365.25)
    if (dobDate >= new Date()) {
      profileErrors.dob = 'Date of birth must be in the past'
      isValid = false
    } else if (ageYears < 13) {
      profileErrors.dob = 'You must be at least 13 years old'
      isValid = false
    }
  }

  if (profileForm.emergencyContact && !/^\d{10}$/.test(profileForm.emergencyContact)) {
    profileErrors.emergencyContact = 'Enter a valid 10-digit contact number'
    isValid = false
  }

  if (profileForm.recoveryEmail) {
    if (!emailRegex.test(profileForm.recoveryEmail)) {
      profileErrors.recoveryEmail = 'Enter a valid email address'
      isValid = false
    } else if (profileForm.recoveryEmail.toLowerCase() === profileForm.email.toLowerCase()) {
      profileErrors.recoveryEmail = 'Must be different from your primary email'
      isValid = false
    }
  }

  return isValid
}

const saveProfile = async () => {
  if (!validateProfile()) return
  isSavingProfile.value = true
  profileSuccess.value = ''
  try {
    const token = localStorage.getItem('token')
    await axios.put('http://127.0.0.1:5000/api/citizen/profile', {
      fullName: profileForm.fullName,
      email: profileForm.email,
      mobile: profileForm.mobile,
      address: profileForm.address,
      city: profileForm.city,
      state: profileForm.state,
      pincode: profileForm.pincode,
      gender: profileForm.gender,
      dob: profileForm.dob,
      nationality: profileForm.nationality,
      emergencyContact: profileForm.emergencyContact,
      recoveryEmail: profileForm.recoveryEmail,
    }, { headers: { Authorization: `Bearer ${token}` } })
    isEditingProfile.value = false
    profileSuccess.value = 'Profile updated successfully.'

    currentUser.value = {
      ...currentUser.value,
      name: profileForm.fullName,
      email: profileForm.email,
    }
    localStorage.setItem('user', JSON.stringify(currentUser.value))
    window.dispatchEvent(new Event('user-updated')) // live-refresh navbar avatar/name in DashboardLayout
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    profileErrors.submit = err.response?.data?.message || 'Update failed.'
  } finally {
    isSavingProfile.value = false
  }
}

const validatePassword = () => {
  let isValid = true
  Object.keys(passwordErrors).forEach(key => delete passwordErrors[key])

  if (!passwordForm.current) {
    passwordErrors.current = 'Current password is required'
    isValid = false
  }

  const strongPasswordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d\W]{8,}$/
  if (!strongPasswordRegex.test(passwordForm.new)) {
    passwordErrors.new = 'Must be at least 8 chars with uppercase, lowercase, and number'
    isValid = false
  }

  if (passwordForm.new !== passwordForm.confirm) {
    passwordErrors.confirm = 'Passwords do not match'
    isValid = false
  }

  return isValid
}

const updatePassword = async () => {
  if (!validatePassword()) return
  isUpdatingPassword.value = true
  passwordSuccess.value = ''
  try {
    const token = localStorage.getItem('token')
    await axios.post('http://127.0.0.1:5000/api/change-password', {
      currentPassword: passwordForm.current,
      newPassword: passwordForm.new,
    }, { headers: { Authorization: `Bearer ${token}` } })
    passwordSuccess.value = 'Password updated successfully.'
    resetPasswordForm()
  } catch (err) {
    if (err.response?.status === 400 && err.response?.data?.message?.includes('incorrect')) {
      passwordErrors.current = 'Current password is incorrect.'
    } else {
      passwordErrors.submit = err.response?.data?.message || 'Password update failed.'
    }
  } finally {
    isUpdatingPassword.value = false
  }
}

const resetPasswordForm = () => {
  passwordForm.current = ''
  passwordForm.new = ''
  passwordForm.confirm = ''
  Object.keys(passwordErrors).forEach(key => delete passwordErrors[key])
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.avatar-banner-pattern {
  background-image: radial-gradient(rgba(255, 255, 255, 0.55) 1px, transparent 1px);
  background-size: 16px 16px;
}

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

main::-webkit-scrollbar { width: 6px; }
main::-webkit-scrollbar-track { background: transparent; }
main::-webkit-scrollbar-thumb { background-color: #cbd5e1; border-radius: 20px; }
</style>