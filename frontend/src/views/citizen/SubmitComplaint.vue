<template>
  <div class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Page Header -->
    <header class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-5 sm:p-6">
        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight leading-tight">
          Submit Complaint
        </h1>
        <p class="text-sm sm:text-[15px] text-slate-500 max-w-2xl mt-1.5 leading-relaxed">
          Report civic issues in your locality. Provide accurate details so the concerned department can resolve the issue
          quickly.
        </p>
      </div>
    </header>

    <!-- Main Layout Grid -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Form -->
      <div class="xl:col-span-8 min-w-0">
        <form
          @submit.prevent="handleSubmit"
          novalidate
          class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden"
        >

          <!-- Section 1: Complaint Information -->
          <section class="p-5 sm:p-7 border-b border-slate-100">
            <div class="flex items-center gap-3 mb-6">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <ClipboardList class="w-[18px] h-[18px]" aria-hidden="true" />
              </div>
              <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">
                Complaint Information
              </h2>
            </div>

            <div class="space-y-5">
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Complaint Title <span class="text-red-500">*</span>
                </label>
                <input
                  v-model="form.title"
                  type="text"
                  maxlength="100"
                  :class="inputClasses(errors.title)"
                  placeholder="Enter a short title (e.g., Deep pothole on Main Street)"
                />
                <span v-if="errors.title" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.title }}</span>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-2 gap-5 items-start">
                <div class="min-w-0">
                  <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                    Category <span class="text-red-500">*</span>
                  </label>
                  <div class="relative">
                    <select
                      v-model="form.category"
                      :class="[inputClasses(errors.category), 'appearance-none pr-10 cursor-pointer']"
                    >
                      <option value="" disabled>Select a category</option>
                      <option v-for="cat in categories" :key="cat" :value="cat">{{ cat }}</option>
                    </select>
                    <ChevronDown
                      class="w-4 h-4 text-slate-400 absolute right-3.5 top-1/2 -translate-y-1/2 pointer-events-none"
                      aria-hidden="true"
                    />
                  </div>
                  <span v-if="errors.category" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.category }}</span>
                </div>

                <div class="min-w-0">
                  <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">Priority Level</label>
                  <div class="grid grid-cols-2 gap-2">
                    <button
                      v-for="p in priorities"
                      :key="p.value"
                      type="button"
                      :aria-pressed="form.priority === p.value"
                      @click="form.priority = p.value"
                      :class="[
                        'min-h-[42px] py-2 px-3 rounded-xl text-xs sm:text-sm font-semibold transition-all duration-200 border focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-1',
                        form.priority === p.value
                          ? `${p.activeClass} border-transparent shadow-sm`
                          : 'bg-slate-50/70 border-slate-200 text-slate-600 hover:bg-slate-100 hover:border-slate-300 hover:text-slate-900'
                      ]"
                    >
                      {{ p.label }}
                    </button>
                  </div>
                </div>
              </div>

              <div class="min-w-0">
                <label class="flex flex-wrap justify-between items-end gap-2 mb-1.5">
                  <span class="text-xs sm:text-sm font-semibold text-slate-700">
                    Description <span class="text-red-500">*</span>
                  </span>
                  <span
                    :class="[
                      'text-xs font-semibold tabular-nums',
                      descriptionLength < 30 ? 'text-amber-600' : 'text-slate-400'
                    ]"
                  >
                    {{ descriptionLength }}/500
                  </span>
                </label>
                <textarea
                  v-model="form.description"
                  rows="4"
                  maxlength="500"
                  :class="[inputClasses(errors.description), 'resize-none py-3 leading-relaxed']"
                  placeholder="Describe the issue in detail. Minimum 30 characters required."
                ></textarea>
                <span v-if="errors.description" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.description }}</span>
              </div>
            </div>
          </section>

          <!-- Section 2: Location Details -->
          <section class="p-5 sm:p-7 border-b border-slate-100">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3.5 sm:gap-4 mb-6">
              <div class="flex items-center gap-3 min-w-0">
                <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <MapPin class="w-[18px] h-[18px]" aria-hidden="true" />
                </div>
                <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight truncate">
                  Location Details
                </h2>
              </div>
              <button
                type="button"
                @click="useMyLocation"
                :disabled="isLocating"
                class="w-full sm:w-auto min-h-[40px] inline-flex items-center justify-center gap-2 text-sm font-semibold text-[#2563EB] bg-blue-50/90 hover:bg-[#2563EB] hover:text-white ring-1 ring-inset ring-blue-600/20 hover:ring-[#2563EB] px-4 py-2 rounded-xl transition-all duration-200 shrink-0 disabled:opacity-70 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-1"
              >
                <Loader2 v-if="isLocating" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                <Navigation v-else class="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>{{ isLocating ? 'Locating...' : 'Use My Location' }}</span>
              </button>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-5">
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  City <span class="text-red-500">*</span>
                </label>
                <div class="relative">
                  <Building class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                  <input v-model="form.city" type="text" :class="[inputClasses(false), 'pl-10']" />
                </div>
              </div>
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Ward Number <span class="text-red-500">*</span>
                </label>
                <input
                  v-model="form.ward"
                  type="text"
                  :class="inputClasses(errors.ward)"
                  placeholder="e.g., Ward 4"
                />
                <span v-if="errors.ward" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.ward }}</span>
              </div>
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Area / Locality <span class="text-red-500">*</span>
                </label>
                <input
                  v-model="form.area"
                  type="text"
                  :class="inputClasses(errors.area)"
                  placeholder="Locality name"
                />
                <span v-if="errors.area" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.area }}</span>
              </div>
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Street Name <span class="text-red-500">*</span>
                </label>
                <input
                  v-model="form.street"
                  type="text"
                  :class="inputClasses(errors.street)"
                  placeholder="Street or road name"
                />
                <span v-if="errors.street" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.street }}</span>
              </div>
              <div class="sm:col-span-2 min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Nearby Landmark (Optional)
                </label>
                <input
                  v-model="form.landmark"
                  type="text"
                  :class="inputClasses(false)"
                  placeholder="Hospital, school, famous shop, etc."
                />
              </div>
            </div>
          </section>

          <!-- Section 3: Upload Evidence -->
          <section class="p-5 sm:p-7 border-b border-slate-100">
            <div class="flex items-center gap-3 mb-6">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Camera class="w-[18px] h-[18px]" aria-hidden="true" />
              </div>
              <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">
                Upload Evidence
              </h2>
            </div>

            <div
              @dragover.prevent="isDragging = true"
              @dragleave.prevent="isDragging = false"
              @drop.prevent="handleDrop"
              :class="[
                'w-full rounded-2xl transition-all duration-200',
                form.image
                  ? 'border border-slate-200/90 bg-slate-50/50 p-4 sm:p-5'
                  : isDragging
                    ? 'border-2 border-dashed border-[#2563EB] bg-blue-50/70 p-6 sm:p-8 text-center'
                    : 'border-2 border-dashed border-slate-300/90 bg-slate-50/40 hover:bg-blue-50/30 hover:border-[#2563EB]/50 p-6 sm:p-8 text-center group'
              ]"
            >
              <input
                type="file"
                id="fileUpload"
                class="hidden"
                accept="image/png, image/jpeg, image/jpg"
                @change="handleFileSelect"
              />

              <div
                v-if="!form.image"
                role="button"
                tabindex="0"
                @click="triggerFileInput"
                @keydown.enter.prevent="triggerFileInput"
                @keydown.space.prevent="triggerFileInput"
                class="flex flex-col items-center gap-3 cursor-pointer rounded-xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-4"
              >
                <div class="w-12 h-12 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center group-hover:scale-105 transition-transform duration-200">
                  <Upload class="w-5 h-5" aria-hidden="true" />
                </div>
                <div>
                  <p class="text-sm font-semibold text-slate-700">Click to upload or drag and drop</p>
                  <p class="text-xs text-slate-500 mt-1">PNG, JPG or JPEG (Max 5MB)</p>
                </div>
              </div>

              <div v-else class="flex items-center justify-between gap-3 sm:gap-4 min-w-0">
                <div class="flex items-center gap-3 sm:gap-4 text-left min-w-0 flex-1">
                  <div class="w-14 h-14 sm:w-16 sm:h-16 rounded-xl bg-slate-100 overflow-hidden shrink-0 border border-slate-200 flex items-center justify-center">
                    <img v-if="imagePreview" :src="imagePreview" class="w-full h-full object-cover" alt="Preview" />
                    <Image v-else class="w-6 h-6 text-slate-400" aria-hidden="true" />
                  </div>
                  <div class="min-w-0 flex-1">
                    <p class="text-sm font-semibold text-slate-900 truncate">{{ form.image.name }}</p>
                    <p class="text-xs font-medium text-emerald-600 mt-1 inline-flex items-center gap-1">
                      <CheckCircle2 class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                      <span>Ready to upload</span>
                    </p>
                  </div>
                </div>
                <button
                  type="button"
                  aria-label="Remove image"
                  @click.stop="removeImage"
                  class="p-2.5 text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-xl transition-colors shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-400/40"
                >
                  <Trash class="w-5 h-5" aria-hidden="true" />
                </button>
              </div>
            </div>

            <p class="text-xs text-slate-500 mt-3 flex items-start sm:items-center gap-1.5 leading-relaxed">
              <Info class="w-4 h-4 text-slate-400 shrink-0 mt-0.5 sm:mt-0" aria-hidden="true" />
              <span>Uploading clear images helps authorities verify complaints faster.</span>
            </p>
          </section>

          <!-- Section 4: Additional Information -->
          <section class="p-5 sm:p-7 border-b border-slate-100">
            <div class="flex items-center gap-3 mb-6">
              <div class="w-9 h-9 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <Calendar class="w-[18px] h-[18px]" aria-hidden="true" />
              </div>
              <h2 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight">
                Additional Details
              </h2>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-5 mb-6">
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Incident Date (Optional)
                </label>
                <input v-model="form.incidentDate" type="date" :class="[inputClasses(false), 'tabular-nums']" />
              </div>
              <div class="min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Best Time to Visit (Optional)
                </label>
                <div class="relative">
                  <select
                    v-model="form.visitTime"
                    :class="[inputClasses(false), 'appearance-none pr-10 cursor-pointer']"
                  >
                    <option value="">Any time</option>
                    <option value="Morning">Morning (8 AM - 12 PM)</option>
                    <option value="Afternoon">Afternoon (12 PM - 4 PM)</option>
                    <option value="Evening">Evening (4 PM - 8 PM)</option>
                  </select>
                  <ChevronDown
                    class="w-4 h-4 text-slate-400 absolute right-3.5 top-1/2 -translate-y-1/2 pointer-events-none"
                    aria-hidden="true"
                  />
                </div>
              </div>
              <div class="sm:col-span-2 min-w-0">
                <label class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                  Urgency Note (Optional)
                </label>
                <input
                  v-model="form.urgencyNote"
                  type="text"
                  :class="inputClasses(false)"
                  placeholder="Briefly explain if this is an immediate safety hazard."
                />
              </div>
            </div>

            <label class="flex items-start gap-3 cursor-pointer group p-3.5 sm:p-4 rounded-xl border border-slate-200/80 bg-slate-50/50 hover:bg-blue-50/30 hover:border-blue-200/70 transition-colors">
              <div class="flex items-center h-5 shrink-0">
                <input
                  v-model="form.terms"
                  type="checkbox"
                  class="w-4 h-4 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB] transition-colors cursor-pointer"
                />
              </div>
              <div class="min-w-0">
                <span class="text-xs sm:text-sm text-slate-700 group-hover:text-slate-900 transition-colors leading-snug block">
                  I confirm that the information provided is accurate to the best of my knowledge.
                  <span class="text-red-500">*</span>
                </span>
                <span v-if="errors.terms" class="text-red-600 text-xs font-medium mt-1.5 block">{{ errors.terms }}</span>
              </div>
            </label>
          </section>

          <!-- Action Buttons -->
          <div class="p-5 sm:p-7 bg-slate-50/75 space-y-4">
            <div
              v-if="errors.submit"
              role="alert"
              class="flex items-center gap-2.5 px-4 py-3 rounded-xl bg-red-50 border border-red-200/80 text-sm font-medium text-red-700"
            >
              <AlertCircle class="w-4 h-4 text-red-500 shrink-0" aria-hidden="true" />
              <span>{{ errors.submit }}</span>
            </div>

            <div class="flex flex-col-reverse sm:flex-row sm:items-center sm:justify-end gap-2.5 sm:gap-3">
              <button
                type="button"
                @click="clearForm"
                class="w-full sm:w-auto min-h-[44px] px-6 py-2.5 text-sm font-semibold text-slate-700 bg-white border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Clear Form
              </button>
              <button
                type="submit"
                :disabled="isSubmitting"
                class="w-full sm:w-auto min-h-[44px] px-8 py-2.5 text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] rounded-xl transition-all duration-200 shadow-sm hover:shadow inline-flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <Loader2 v-if="isSubmitting" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                <span>{{ isSubmitting ? 'Submitting...' : 'Submit Complaint' }}</span>
              </button>
            </div>
          </div>
        </form>
      </div>

      <!-- Right Column: Sidebar Cards -->
      <aside class="xl:col-span-4 xl:sticky xl:top-24 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-5 sm:gap-6 content-start min-w-0">

        <!-- Quick Tips Card -->
        <section class="bg-gradient-to-br from-blue-50/85 via-blue-50/40 to-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] border border-blue-200/70 p-5 sm:p-6 min-w-0">
          <h3 class="text-sm sm:text-base font-bold text-[#1E40AF] tracking-tight mb-4 flex items-center gap-2.5">
            <span class="w-8 h-8 rounded-lg bg-amber-50 text-amber-500 ring-1 ring-inset ring-amber-500/20 flex items-center justify-center shrink-0">
              <Lightbulb class="w-4 h-4" aria-hidden="true" />
            </span>
            <span>Quick Tips</span>
          </h3>
          <ul class="space-y-3">
            <li v-for="tip in tips" :key="tip" class="flex items-start gap-2.5">
              <CheckCircle2 class="w-4 h-4 text-[#22C55E] shrink-0 mt-0.5" aria-hidden="true" />
              <span class="text-xs sm:text-sm text-[#1E40AF]/85 leading-relaxed">{{ tip }}</span>
            </li>
          </ul>
        </section>

        <!-- Recent Complaints Card -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 min-w-0">
          <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-4 flex items-center gap-2.5">
            <span class="w-8 h-8 rounded-lg bg-slate-100 text-slate-500 ring-1 ring-inset ring-slate-500/15 flex items-center justify-center shrink-0">
              <Clock class="w-4 h-4" aria-hidden="true" />
            </span>
            <span>Recent Complaints</span>
          </h3>
          <div v-if="recentComplaints.length" class="space-y-3">
            <div
              v-for="c in recentComplaints"
              :key="c.id"
              role="button"
              tabindex="0"
              class="group p-3.5 rounded-xl bg-slate-50/70 border border-slate-200/70 flex items-center justify-between gap-3 cursor-pointer hover:bg-blue-50/40 hover:border-blue-200/80 transition-all duration-200 min-w-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
              @click="router.push(`/citizen/complaintdetails/${c.rawId}`)"
              @keydown.enter.prevent="router.push(`/citizen/complaintdetails/${c.rawId}`)"
              @keydown.space.prevent="router.push(`/citizen/complaintdetails/${c.rawId}`)"
            >
              <div class="min-w-0 flex-1">
                <p class="text-sm font-semibold text-slate-900 group-hover:text-[#2563EB] transition-colors truncate">
                  {{ c.title }}
                </p>
                <p class="text-xs text-slate-500 mt-0.5 truncate">{{ c.category }}</p>
              </div>
              <div class="flex items-center gap-1.5 shrink-0">
                <span :class="['px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wide ring-1 ring-inset whitespace-nowrap', recentStatusClass(c.status)]">
                  {{ c.status }}
                </span>
                <ChevronRight class="w-4 h-4 text-slate-300 group-hover:text-[#2563EB] transition-colors hidden sm:block shrink-0" aria-hidden="true" />
              </div>
            </div>
          </div>
          <p v-else class="text-sm text-slate-400">No complaints submitted yet.</p>
        </section>

      </aside>

    </div>
  </div>

  <!-- Success Modal Overlay -->
  <transition name="fade">
    <div
      v-if="showSuccessModal"
      role="dialog"
      aria-modal="true"
      class="fixed inset-0 z-[100] flex items-center justify-center bg-slate-900/60 backdrop-blur-sm p-4 font-sans"
    >
      <div
        class="bg-white rounded-2xl shadow-2xl border border-slate-200/80 max-w-md w-full overflow-hidden text-center transform transition-all"
        @click.stop
      >
        <div class="h-1.5 w-full bg-gradient-to-r from-emerald-400 to-emerald-600" aria-hidden="true"></div>
        <div class="p-6 sm:p-8">
          <div class="w-16 h-16 sm:w-20 sm:h-20 bg-emerald-50 ring-1 ring-inset ring-emerald-600/20 rounded-2xl flex items-center justify-center mx-auto mb-5">
            <CheckCircle2 class="w-8 h-8 sm:w-10 sm:h-10 text-[#22C55E]" aria-hidden="true" />
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight mb-2">
            Complaint Submitted!
          </h2>
          <p class="text-sm text-slate-600 mb-6 leading-relaxed">
            Your complaint has been submitted successfully. The concerned authorities will review it shortly.
          </p>
          <div class="bg-slate-50/90 rounded-xl p-4 mb-6 sm:mb-7 border border-slate-200/80">
            <p class="text-[11px] font-bold text-slate-500 uppercase tracking-wider mb-1">Complaint ID</p>
            <p class="text-lg sm:text-xl font-extrabold text-slate-900 font-mono tracking-tight tabular-nums break-all">
              {{ generatedId }}
            </p>
          </div>
          <div class="flex flex-col gap-2.5">
            <router-link
              to="/citizen/complaints"
              class="w-full min-h-[44px] inline-flex items-center justify-center px-6 py-3 text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] rounded-xl transition-colors shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              View Complaint Status
            </router-link>
            <button
              type="button"
              @click="showSuccessModal = false; clearForm()"
              class="w-full min-h-[44px] inline-flex items-center justify-center px-6 py-3 text-sm font-semibold text-slate-700 bg-white border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
            >
              Submit Another Issue
            </button>
          </div>
        </div>
      </div>
    </div>
  </transition>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import {
  ClipboardList, MapPin, Building, Camera,
  Calendar, Upload, Image, Trash, Navigation,
  CheckCircle2, Loader2, Info, Lightbulb, Clock,
  ChevronDown, AlertCircle, ChevronRight
} from 'lucide-vue-next'

// State
const isSubmitting = ref(false)
const isLocating = ref(false)
const isDragging = ref(false)
const showSuccessModal = ref(false)
const imagePreview = ref(null)
const generatedId = ref('')

const categories = [
  'Garbage Collection',
  'Overflowing Dustbin',
  'Potholes',
  'Road Damage',
  'Broken Streetlight',
  'Water Leakage',
  'Blocked Drainage',
  'Illegal Waste Dumping',
  'Public Property Damage',
  'Other'
]

const priorities = [
  { label: 'Low', value: 'Low', activeClass: 'bg-slate-800 text-white' },
  { label: 'Medium', value: 'Medium', activeClass: 'bg-[#2563EB] text-white' },
  { label: 'High', value: 'High', activeClass: 'bg-amber-500 text-white' },
  { label: 'Emergency', value: 'Emergency', activeClass: 'bg-red-500 text-white' }
]

const tips = [
  'Report one issue per complaint.',
  'Upload a clear image if available.',
  'Mention the exact location.',
  'Write a detailed description.',
  'Avoid duplicate complaints.'
]

const router = useRouter()

// Recent Complaints sidebar — real data instead of the old hardcoded sample cards.
const recentComplaints = ref([])
const fetchRecentComplaints = async () => {
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/complaints', {
      headers: { Authorization: `Bearer ${token}` }
    })
    recentComplaints.value = data.complaints.slice(0, 3).map(c => ({
      id: c.id, rawId: c.raw_id, title: c.title, category: c.category, status: c.status,
    }))
  } catch (err) {
    console.error('Recent complaints fetch error:', err)
  }
}
onMounted(fetchRecentComplaints)

const recentStatusClass = (status) => {
  switch (status) {
    case 'Resolved': return 'bg-emerald-50 text-emerald-700 ring-emerald-600/20'
    case 'Closed': return 'bg-slate-100 text-slate-600 ring-slate-500/20'
    case 'In Progress': return 'bg-blue-50 text-[#2563EB] ring-blue-600/20'
    case 'Assigned': return 'bg-indigo-50 text-indigo-700 ring-indigo-600/20'
    case 'Under Review': return 'bg-amber-50 text-amber-700 ring-amber-600/20'
    default: return 'bg-amber-50 text-amber-700 ring-amber-600/20'
  }
}

const form = reactive({
  title: '',
  category: '',
  priority: 'Medium',
  description: '',
  city: 'Bhiwandi',
  ward: '',
  area: '',
  street: '',
  landmark: '',
  incidentDate: '',
  visitTime: '',
  urgencyNote: '',
  terms: false,
  image: null
})

const errors = reactive({})

// Computed
const descriptionLength = computed(() => form.description.length)

// Helpers
const inputClasses = (hasError) => {
  return [
    'w-full min-h-[42px] px-4 py-2.5 border rounded-xl text-sm transition-all duration-200 placeholder:text-slate-400 focus:outline-none focus:ring-2 shadow-[0_1px_2px_rgba(15,23,42,0.03)]',
    hasError
      ? 'bg-red-50/40 border-red-400 focus:border-red-500 focus:ring-red-200 text-slate-900'
      : 'bg-white border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/20 text-slate-900'
  ]
}

// File Upload Logic
const triggerFileInput = () => {
  document.getElementById('fileUpload').click()
}

const processFile = (file) => {
  if (!file) return
  const validTypes = ['image/jpeg', 'image/jpg', 'image/png']
  if (!validTypes.includes(file.type)) {
    alert('Please upload a valid image file (PNG, JPG, JPEG).')
    return
  }
  if (file.size > 5 * 1024 * 1024) {
    alert('File size exceeds 5MB limit.')
    return
  }
  form.image = file
  const reader = new FileReader()
  reader.onload = (e) => {
    imagePreview.value = e.target.result
  }
  reader.readAsDataURL(file)
}

const handleFileSelect = (e) => {
  processFile(e.target.files[0])
}

const handleDrop = (e) => {
  isDragging.value = false
  processFile(e.dataTransfer.files[0])
}

const removeImage = () => {
  form.image = null
  imagePreview.value = null
  document.getElementById('fileUpload').value = ''
}

// Location Logic
const useMyLocation = async () => {
  isLocating.value = true
  await new Promise(resolve => setTimeout(resolve, 800)) // Simulate GPS delay
  form.ward = 'Ward 12'
  form.area = 'Kalyan Naka'
  form.street = 'Agra Road'
  isLocating.value = false
}

// Form Submission
const validateForm = () => {
  Object.keys(errors).forEach(key => delete errors[key])
  let isValid = true

  if (!form.title.trim()) { errors.title = 'Title is required'; isValid = false }
  if (!form.category) { errors.category = 'Category is required'; isValid = false }
  if (descriptionLength.value < 30) { errors.description = 'Please provide at least 30 characters'; isValid = false }
  if (!form.ward.trim()) { errors.ward = 'Ward number is required'; isValid = false }
  if (!form.area.trim()) { errors.area = 'Area/Locality is required'; isValid = false }
  if (!form.street.trim()) { errors.street = 'Street name is required'; isValid = false }
  if (!form.terms) { errors.terms = 'You must confirm the information is accurate'; isValid = false }

  if (!isValid) window.scrollTo({ top: 0, behavior: 'smooth' })

  return isValid
}

const handleSubmit = async () => {
  if (!validateForm()) return
  isSubmitting.value = true
  try {
    const token = localStorage.getItem('token')

    // Use FormData to support image upload
    const payload = new FormData()
    payload.append('title', form.title)
    payload.append('category', form.category)
    payload.append('priority', form.priority)
    payload.append('description', form.description)
    payload.append('city', form.city)
    payload.append('ward', form.ward)
    payload.append('area', form.area)
    payload.append('street', form.street)
    payload.append('landmark', form.landmark || '')
    payload.append('incidentDate', form.incidentDate || '')
    payload.append('visitTime', form.visitTime || '')
    payload.append('urgencyNote', form.urgencyNote || '')
    if (form.image) payload.append('image', form.image)

    const { data } = await axios.post(
      'http://127.0.0.1:5000/api/citizen/complaints',
      payload,
      { headers: { Authorization: `Bearer ${token}` } }
    )

    generatedId.value = data.complaint.id
    showSuccessModal.value = true

  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    const msg = err.response?.data?.message || 'Submission failed. Please try again.'
    errors.submit = msg
  } finally {
    isSubmitting.value = false
  }
}

const clearForm = () => {
  Object.assign(form, {
    title: '', category: '', priority: 'Medium', description: '',
    city: 'Bhiwandi', ward: '', area: '', street: '', landmark: '',
    incidentDate: '', visitTime: '', urgencyNote: '', terms: false
  })
  removeImage()
  Object.keys(errors).forEach(key => delete errors[key])
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.animate-fade-in {
  animation: fadeIn 0.3s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.25s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.fade-enter-active .transform {
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.fade-leave-active .transform {
  transition: all 0.2s ease-in;
}

.fade-enter-from .transform {
  opacity: 0;
  transform: scale(0.95) translateY(10px);
}

.fade-leave-to .transform {
  opacity: 0;
  transform: scale(0.95) translateY(-10px);
}

main::-webkit-scrollbar { width: 6px; }
main::-webkit-scrollbar-track { background: transparent; }
main::-webkit-scrollbar-thumb { background-color: #cbd5e1; border-radius: 20px; }
</style>