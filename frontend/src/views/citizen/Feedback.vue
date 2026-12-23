<template>
  <div class="max-w-7xl mx-auto w-full min-w-0 space-y-5 sm:space-y-6 font-sans animate-fade-in">

    <!-- Breadcrumb & Header -->
    <header class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
      <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
      <div class="p-5 sm:p-6">
        <nav aria-label="Breadcrumb" class="flex flex-wrap items-center gap-y-1 text-xs sm:text-sm text-slate-500 mb-3 font-medium">
          <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Dashboard</span>
          <span class="mx-2 text-slate-300" aria-hidden="true">›</span>
          <span class="hover:text-[#2563EB] cursor-pointer transition-colors">My Complaints</span>
          <span class="mx-2 text-slate-300" aria-hidden="true">›</span>
          <span class="hover:text-[#2563EB] cursor-pointer transition-colors">Complaint Details</span>
          <span class="mx-2 text-slate-300" aria-hidden="true">›</span>
          <span class="text-slate-900 font-semibold">Feedback</span>
        </nav>
        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight leading-tight">
          Complaint Feedback
        </h1>
        <p class="text-sm sm:text-[15px] text-slate-500 mt-1 leading-relaxed">
          Share your experience to help us improve civic services.
        </p>
      </div>
    </header>

    <!-- Loading State -->
    <div
      v-if="isLoadingComplaint"
      role="status"
      aria-busy="true"
      class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-8 sm:p-16 text-center space-y-4"
    >
      <div class="inline-flex items-center gap-2 text-xs font-semibold text-slate-500">
        <Loader2 class="w-4 h-4 animate-spin text-[#2563EB]" aria-hidden="true" />
        <span>Loading complaint...</span>
      </div>
      <div class="max-w-md mx-auto space-y-3 animate-pulse pt-2">
        <div class="h-5 w-2/3 mx-auto rounded-lg bg-slate-200/80"></div>
        <div class="h-4 w-full rounded bg-slate-100"></div>
        <div class="h-4 w-5/6 mx-auto rounded bg-slate-100"></div>
      </div>
    </div>

    <!-- No complaint selected: let the user pick a resolved complaint to review -->
    <div v-else-if="!route.params.id">
      <ComplaintPicker
        title="Select a Complaint to Review"
        subtitle="Choose a resolved complaint to share feedback on."
        action-label="Give Feedback"
        viewed-label="View Feedback"
        empty-message="No complaints available for feedback."
        status-filter="Resolved"
        @select="(id) => router.push(`/citizen/feedback/${id}`)"
      />
    </div>

    <!-- Not eligible for feedback (couldn't load, or not resolved yet) -->
    <div
      v-else-if="!complaint || complaint.status !== 'Resolved'"
      class="max-w-2xl mx-auto w-full bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-8 sm:p-12 text-center"
    >
      <div class="w-16 h-16 bg-slate-50 ring-1 ring-inset ring-slate-200/90 rounded-2xl flex items-center justify-center mx-auto mb-4">
        <AlertTriangle class="w-7 h-7 text-slate-400" aria-hidden="true" />
      </div>
      <p class="text-slate-900 font-bold text-lg sm:text-xl tracking-tight mb-2">
        {{ !complaint ? "We couldn't load this complaint." : "Feedback isn't available yet." }}
      </p>
      <p class="text-slate-500 text-sm sm:text-[15px] leading-relaxed max-w-md mx-auto mb-6">
        {{ !complaint ? 'It may not exist, or you may not have access to it.' : 'Feedback can only be submitted once a complaint is marked Resolved.' }}
      </p>
      <button
        type="button"
        @click="router.push('/citizen/complaints')"
        class="inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white rounded-xl text-sm font-semibold shadow-sm hover:shadow transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
      >
        <ArrowLeft class="w-4 h-4 shrink-0" aria-hidden="true" />
        <span>Back to My Complaints</span>
      </button>
    </div>

    <!-- Already submitted: show what the citizen wrote instead of just blocking them -->
    <div v-else-if="complaint.has_feedback" class="max-w-3xl space-y-5 sm:space-y-6">
      <div class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden">
        <div class="h-1.5 w-full bg-gradient-to-r from-emerald-400 to-emerald-600" aria-hidden="true"></div>
        <div class="p-5 sm:p-8">
          <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-4 mb-6 pb-5 border-b border-slate-100">
            <div class="min-w-0">
              <span class="inline-flex items-center gap-1.5 text-[11px] font-bold text-emerald-700 bg-emerald-50 ring-1 ring-inset ring-emerald-600/20 px-2.5 py-1 rounded-full uppercase tracking-wide">
                <CheckCircle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                Feedback Submitted
              </span>
              <h2 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight mt-3 break-words">{{ complaint.title }}</h2>
              <p class="text-xs sm:text-sm text-slate-500 mt-1 tabular-nums break-words">
                {{ complaint.id }} · Submitted {{ submittedFeedback ? new Date(submittedFeedback.submitted_at).toLocaleDateString('en-US', {
                  month: 'short', day: '2-digit', year: 'numeric'
                }) : '' }}
              </p>
            </div>
            <button
              type="button"
              @click="router.push(`/citizen/complaintdetails/${complaint.raw_id}`)"
              class="self-start text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
            >
              View Details
            </button>
          </div>

          <div v-if="isLoadingFeedback" class="py-10 text-center text-sm text-slate-400 inline-flex items-center justify-center gap-2 w-full">
            <Loader2 class="w-4 h-4 animate-spin text-[#2563EB]" aria-hidden="true" />
            <span>Loading your feedback...</span>
          </div>

          <div v-else-if="!submittedFeedback" class="py-10 text-center text-sm text-slate-400">
            Couldn't load your submitted feedback right now.
          </div>

          <div v-else class="space-y-6 sm:space-y-7">
            <!-- Overall Rating -->
            <div>
              <p class="text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2.5">Overall Rating</p>
              <div class="flex flex-wrap items-center gap-3">
                <div class="flex gap-1">
                  <Star
                    v-for="i in 5"
                    :key="i"
                    :class="['w-6 h-6', i <= submittedFeedback.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-200']"
                  />
                </div>
                <span class="text-sm font-bold text-slate-700 bg-amber-50 ring-1 ring-inset ring-amber-600/20 px-2.5 py-0.5 rounded-full tabular-nums">
                  {{ submittedFeedback.rating }}/5
                </span>
              </div>
            </div>

            <!-- Detailed Service Ratings -->
            <div
              v-if="submittedFeedback.service_ratings?.length"
              class="bg-slate-50/75 p-4 sm:p-5 rounded-xl border border-slate-200/70 space-y-3"
            >
              <div
                v-for="sr in submittedFeedback.service_ratings"
                :key="sr.id"
                class="flex flex-col sm:flex-row sm:items-center justify-between gap-1.5 sm:gap-2 pb-2.5 last:pb-0 border-b border-slate-200/60 last:border-b-0"
              >
                <span class="text-sm font-medium text-slate-700">{{ serviceRatingLabel(sr.id) }}</span>
                <div class="flex gap-1 shrink-0">
                  <Star
                    v-for="i in 5"
                    :key="i"
                    :class="['w-4 h-4', i <= sr.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-300']"
                  />
                </div>
              </div>
            </div>

            <!-- What went well -->
            <div v-if="submittedFeedback.categories?.length">
              <p class="text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2.5">What went well</p>
              <div class="flex flex-wrap gap-2">
                <span
                  v-for="cat in submittedFeedback.categories"
                  :key="cat"
                  class="text-xs font-semibold text-[#2563EB] bg-blue-50 ring-1 ring-inset ring-blue-600/20 px-3 py-1.5 rounded-full"
                >
                  {{ cat }}
                </span>
              </div>
            </div>

            <!-- Comment -->
            <div>
              <p class="text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2">Your comment</p>
              <p class="text-sm text-slate-700 bg-slate-50/75 rounded-xl p-4 border border-slate-200/70 leading-relaxed whitespace-pre-line break-words">
                {{ submittedFeedback.comment }}
              </p>
            </div>

            <!-- Improvement -->
            <div v-if="submittedFeedback.improvement">
              <p class="text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2">Suggested improvement</p>
              <p class="text-sm text-slate-700 bg-slate-50/75 rounded-xl p-4 border border-slate-200/70 leading-relaxed whitespace-pre-line break-words">
                {{ submittedFeedback.improvement }}
              </p>
            </div>

            <!-- Recommend -->
            <div v-if="submittedFeedback.would_recommend" class="flex flex-wrap items-center gap-2 pt-1">
              <span class="text-sm font-medium text-slate-600">Would recommend CivicDesk:</span>
              <span class="text-sm font-bold text-slate-900 bg-slate-100 ring-1 ring-inset ring-slate-200/80 px-2.5 py-0.5 rounded-full">
                {{ submittedFeedback.would_recommend }}
              </span>
            </div>

            <p v-if="submittedFeedback.is_anonymous" class="text-xs text-slate-400 italic">Submitted anonymously.</p>
          </div>
        </div>
      </div>

      <button
        type="button"
        @click="router.push('/citizen/complaints')"
        class="inline-flex items-center justify-center gap-2 min-h-[42px] px-5 py-2.5 bg-white border border-slate-200 text-slate-700 rounded-xl text-sm font-semibold hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
      >
        <ArrowLeft class="w-4 h-4 shrink-0" aria-hidden="true" />
        <span>Back to My Complaints</span>
      </button>
    </div>

    <!-- Main Layout Grid -->
    <div v-else class="grid grid-cols-1 lg:grid-cols-12 gap-5 sm:gap-6 items-start">

      <!-- Left Column: Form Area -->
      <div class="lg:col-span-8 space-y-5 sm:space-y-6 min-w-0">

        <!-- Complaint Summary Card -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6 flex flex-col sm:flex-row gap-4 sm:gap-6 items-start min-w-0">
          <div
            v-if="complaint.images?.length"
            class="w-full sm:w-36 h-36 sm:h-28 rounded-xl overflow-hidden shrink-0 border border-slate-200/80 bg-slate-100"
          >
            <img
              :src="`http://127.0.0.1:5000${complaint.images[0]}`"
              alt="Complaint Thumbnail"
              class="w-full h-full object-cover"
            />
          </div>
          <div class="flex-1 min-w-0 w-full">
            <div class="flex flex-wrap items-start justify-between gap-2.5 sm:gap-3 mb-2">
              <div class="min-w-0">
                <div class="flex flex-wrap items-center gap-2 mb-1.5">
                  <span class="text-[11px] font-bold text-slate-600 bg-slate-100 ring-1 ring-inset ring-slate-200/90 px-2 py-0.5 rounded-md tracking-wide uppercase font-mono tabular-nums">
                    {{ complaint.id }}
                  </span>
                  <span class="text-[11px] font-bold text-emerald-700 bg-emerald-50 ring-1 ring-inset ring-emerald-600/20 px-2.5 py-0.5 rounded-full inline-flex items-center gap-1">
                    <CheckCircle class="w-3 h-3 shrink-0" aria-hidden="true" />
                    Resolved
                  </span>
                </div>
                <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight leading-snug break-words">
                  {{ complaint.title }}
                </h3>
              </div>
              <button
                type="button"
                @click="router.push(`/citizen/complaintdetails/${complaint.raw_id}`)"
                class="text-xs sm:text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
              >
                View Details
              </button>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-y-2 gap-x-6 text-xs sm:text-sm mt-3.5 pt-3.5 border-t border-slate-100">
              <div class="flex items-center gap-2 text-slate-600 min-w-0">
                <MapPin class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ complaint.location }}</span>
              </div>
              <div class="flex items-center gap-2 text-slate-600 tabular-nums min-w-0">
                <Clock class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">
                  Resolved: {{ complaint.updated_at ? new Date(complaint.updated_at).toLocaleDateString('en-US', {
                    month: 'short', day: '2-digit', year: 'numeric'
                  }) : '—' }}
                </span>
              </div>
              <div class="flex items-center gap-2 text-slate-600 min-w-0">
                <Building class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">{{ complaint.department }}</span>
              </div>
              <div class="flex items-center gap-2 text-slate-600 min-w-0">
                <User class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                <span class="truncate">Worker: {{ complaint.worker?.name || 'Not yet assigned' }}</span>
              </div>
            </div>
          </div>
        </section>

        <!-- Feedback Form -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-8 min-w-0">
          <div class="mb-6 sm:mb-8 pb-5 border-b border-slate-100">
            <h2 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight">Rate Your Experience</h2>
            <p class="text-slate-500 mt-1 text-xs sm:text-sm leading-relaxed">
              Your feedback helps us improve the quality of civic services.
            </p>
          </div>

          <form @submit.prevent="submitFeedback" class="space-y-7 sm:space-y-8">

            <!-- Overall Rating -->
            <div>
              <label class="block text-sm font-semibold text-slate-800 mb-3">
                Overall Rating <span class="text-red-500">*</span>
              </label>
              <div class="flex flex-wrap items-center gap-3 sm:gap-4">
                <div class="flex gap-1 sm:gap-1.5">
                  <button
                    v-for="i in 5"
                    :key="i"
                    type="button"
                    :aria-label="`Rate ${i} out of 5`"
                    @mouseover="hoverOverall = i"
                    @mouseleave="hoverOverall = 0"
                    @click="form.overallRating = i"
                    class="rounded-lg p-0.5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400 transition-transform hover:scale-110 active:scale-95"
                  >
                    <Star
                      :class="[
                        'w-9 h-9 sm:w-10 sm:h-10 transition-colors duration-200',
                        i <= (hoverOverall || form.overallRating) ? 'text-amber-400 fill-amber-400' : 'text-slate-200'
                      ]"
                    />
                  </button>
                </div>
                <span class="text-xs sm:text-sm font-bold text-slate-700 bg-slate-100 ring-1 ring-inset ring-slate-200/80 px-3 py-1 rounded-full min-w-[100px] text-center">
                  {{ ratingText }}
                </span>
              </div>
              <p v-if="errors.overallRating" class="text-red-600 text-xs font-medium mt-2">{{ errors.overallRating }}</p>
            </div>

            <!-- Detailed Service Ratings -->
            <div class="bg-slate-50/75 p-4 sm:p-6 rounded-xl border border-slate-200/70 space-y-3.5 sm:space-y-4">
              <div
                v-for="(metric, index) in serviceRatings"
                :key="metric.id"
                class="flex flex-col sm:flex-row sm:items-center justify-between gap-1.5 sm:gap-3 pb-3 last:pb-0 border-b border-slate-200/60 last:border-b-0"
              >
                <span class="text-sm font-medium text-slate-700">{{ metric.label }}</span>
                <div class="flex gap-1 shrink-0">
                  <button
                    v-for="i in 5"
                    :key="`sr-${index}-${i}`"
                    type="button"
                    :aria-label="`${metric.label}: ${i} out of 5`"
                    @mouseover="metric.hover = i"
                    @mouseleave="metric.hover = 0"
                    @click="metric.rating = i"
                    class="rounded p-0.5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400 transition-transform hover:scale-110 active:scale-95"
                  >
                    <Star
                      :class="[
                        'w-6 h-6 transition-colors',
                        i <= (metric.hover || metric.rating) ? 'text-amber-400 fill-amber-400' : 'text-slate-300'
                      ]"
                    />
                  </button>
                </div>
              </div>
            </div>

            <!-- Categories Checkboxes -->
            <div>
              <label class="block text-sm font-semibold text-slate-800 mb-3">
                What went well? (Select all that apply)
              </label>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 sm:gap-3">
                <label
                  v-for="cat in feedbackCategories"
                  :key="cat"
                  class="flex items-center gap-3 p-3 rounded-xl border border-slate-200/80 bg-slate-50/40 hover:bg-blue-50/40 hover:border-blue-200/80 cursor-pointer group transition-colors"
                >
                  <div class="relative flex items-center justify-center shrink-0">
                    <input type="checkbox" :value="cat" v-model="form.categories" class="peer sr-only" />
                    <div class="w-5 h-5 border-2 border-slate-300 rounded-md bg-white peer-checked:bg-[#2563EB] peer-checked:border-[#2563EB] peer-focus-visible:ring-2 peer-focus-visible:ring-[#2563EB]/40 transition-colors"></div>
                    <Check class="w-3.5 h-3.5 text-white stroke-[2.5] absolute opacity-0 peer-checked:opacity-100 transition-opacity pointer-events-none" aria-hidden="true" />
                  </div>
                  <span class="text-sm text-slate-700 group-hover:text-slate-900 transition-colors leading-snug">{{ cat }}</span>
                </label>
              </div>
            </div>

            <!-- Comment Textarea -->
            <div>
              <div class="flex flex-wrap items-center justify-between gap-2 mb-1.5">
                <label class="block text-sm font-semibold text-slate-800">
                  Tell us about your experience <span class="text-red-500">*</span>
                </label>
                <span :class="['text-xs font-medium tabular-nums', form.comment.length > 1000 ? 'text-red-600' : 'text-slate-400']">
                  {{ form.comment.length }}/1000
                </span>
              </div>
              <textarea
                v-model="form.comment"
                rows="4"
                placeholder="Describe how the issue was resolved..."
                :class="[
                  'w-full px-4 py-3 rounded-xl border text-sm text-slate-900 placeholder:text-slate-400 transition-all focus:outline-none focus:ring-2',
                  errors.comment
                    ? 'border-red-400 bg-red-50/40 focus:border-red-500 focus:ring-red-200'
                    : 'border-slate-200 bg-white focus:border-[#2563EB] focus:ring-[#2563EB]/20 hover:border-slate-300'
                ]"
              ></textarea>
              <p v-if="errors.comment" class="text-red-600 text-xs font-medium mt-1.5">{{ errors.comment }}</p>
            </div>

            <!-- Improvement Textarea -->
            <div>
              <label class="block text-sm font-semibold text-slate-800 mb-1.5">
                What could be improved? <span class="text-slate-400 font-normal">(Optional)</span>
              </label>
              <textarea
                v-model="form.improvement"
                rows="2"
                placeholder="Any suggestions for our team?"
                class="w-full px-4 py-3 rounded-xl border border-slate-200 bg-white text-sm text-slate-900 placeholder:text-slate-400 transition-all hover:border-slate-300 focus:outline-none focus:ring-2 focus:border-[#2563EB] focus:ring-[#2563EB]/20"
              ></textarea>
            </div>

            <!-- Recommendation Radio -->
            <div>
              <label class="block text-sm font-semibold text-slate-800 mb-3">
                Would you recommend CivicDesk to others?
              </label>
              <div class="flex flex-wrap gap-3">
                <label
                  v-for="opt in ['Yes', 'No', 'Maybe']"
                  :key="opt"
                  :class="[
                    'inline-flex items-center gap-2.5 px-4 py-2.5 rounded-xl border text-sm font-medium cursor-pointer transition-all min-h-[42px]',
                    form.recommend === opt
                      ? 'border-[#2563EB] bg-blue-50/70 text-[#1E40AF] ring-1 ring-inset ring-blue-600/20'
                      : 'border-slate-200 bg-white text-slate-700 hover:bg-slate-50 hover:border-slate-300'
                  ]"
                >
                  <input
                    type="radio"
                    :value="opt"
                    v-model="form.recommend"
                    class="w-4 h-4 text-[#2563EB] border-slate-300 focus:ring-[#2563EB]"
                  />
                  <span>{{ opt }}</span>
                </label>
              </div>
            </div>

            <!-- Optional Photo Upload -->
            <div>
              <label class="block text-sm font-semibold text-slate-800 mb-2">
                Upload Photo of Completed Work <span class="text-slate-400 font-normal">(Optional)</span>
              </label>

              <div
                v-if="!form.photoPreview"
                class="border-2 border-dashed border-slate-300/90 rounded-2xl p-6 sm:p-8 text-center bg-slate-50/40 hover:bg-blue-50/30 hover:border-[#2563EB]/50 transition-all relative cursor-pointer group"
              >
                <input
                  type="file"
                  accept=".jpg, .jpeg, .png"
                  class="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
                  @change="handleFileUpload"
                />
                <div class="w-12 h-12 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 rounded-xl flex items-center justify-center mx-auto mb-3 group-hover:scale-105 transition-transform">
                  <Camera class="w-6 h-6" aria-hidden="true" />
                </div>
                <p class="text-sm font-semibold text-slate-700">Click to upload or drag and drop</p>
                <p class="text-xs text-slate-500 mt-1">SVG, PNG, JPG or GIF (MAX. 5MB)</p>
              </div>

              <div v-else class="relative w-40 h-40 rounded-2xl border border-slate-200 overflow-hidden group shadow-sm">
                <img :src="form.photoPreview" alt="Preview" class="w-full h-full object-cover" />
                <div class="absolute inset-0 bg-slate-900/50 backdrop-blur-[1px] opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                  <button
                    type="button"
                    aria-label="Remove uploaded photo"
                    @click="form.photoPreview = null"
                    class="bg-red-500 text-white p-2.5 rounded-xl hover:bg-red-600 transition-colors shadow-sm"
                  >
                    <Trash2 class="w-5 h-5" aria-hidden="true" />
                  </button>
                </div>
              </div>
            </div>

            <!-- Footer Checks -->
            <div class="space-y-3.5 pt-6 border-t border-slate-100">
              <label class="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  v-model="form.anonymous"
                  class="w-4 h-4 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB]"
                />
                <span class="text-sm text-slate-700">Submit feedback anonymously</span>
              </label>
              <label class="flex items-start gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  v-model="form.agreed"
                  class="w-4 h-4 mt-0.5 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB] shrink-0"
                />
                <div class="flex flex-col min-w-0">
                  <span class="text-sm text-slate-700 leading-snug">
                    I confirm that this feedback is based on my actual experience.
                    <span class="text-red-500">*</span>
                  </span>
                  <span v-if="errors.agreed" class="text-red-600 text-xs font-medium mt-1">{{ errors.agreed }}</span>
                </div>
              </label>
            </div>

            <!-- Submit Error -->
            <p v-if="errors.submit" role="alert" class="text-sm font-medium text-red-700 bg-red-50 border border-red-200 rounded-xl px-4 py-3">
              {{ errors.submit }}
            </p>

            <!-- Actions -->
            <div class="flex flex-col-reverse sm:flex-row sm:items-center sm:justify-end gap-3 pt-2">
              <button
                type="button"
                @click="router.push(`/citizen/complaintdetails/${complaint.raw_id}`)"
                class="w-full sm:w-auto min-h-[44px] px-6 py-2.5 text-sm font-semibold text-slate-700 bg-white border border-slate-200 rounded-xl hover:bg-slate-50 hover:border-slate-300 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="isSubmitting"
                class="w-full sm:w-auto min-h-[44px] px-8 py-2.5 text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] rounded-xl transition-all duration-200 shadow-sm hover:shadow inline-flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
              >
                <span
                  v-if="isSubmitting"
                  class="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"
                  aria-hidden="true"
                ></span>
                <span>Submit Feedback</span>
              </button>
            </div>

          </form>
        </section>
      </div>

      <!-- Right Column: Context & History -->
      <aside class="lg:col-span-4 lg:sticky lg:top-24 space-y-5 sm:space-y-6 min-w-0">

        <!-- Quick Tips -->
        <section class="bg-gradient-to-br from-blue-50/90 via-blue-50/50 to-white rounded-2xl p-5 sm:p-6 border border-blue-200/70 shadow-[0_1px_2px_rgba(15,23,42,0.03)]">
          <h3 class="text-sm sm:text-base font-bold text-[#1E40AF] tracking-tight flex items-center gap-2.5 mb-4">
            <span class="w-8 h-8 rounded-lg bg-blue-100/90 text-[#2563EB] ring-1 ring-inset ring-blue-600/20 flex items-center justify-center shrink-0">
              <Lightbulb class="w-4 h-4" aria-hidden="true" />
            </span>
            <span>Quick Tips</span>
          </h3>
          <ul class="space-y-3">
            <li class="flex items-start gap-2.5 text-xs sm:text-sm text-[#1E40AF]/85 leading-relaxed">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-[#2563EB]" aria-hidden="true" />
              <span>Be honest and specific about your experience.</span>
            </li>
            <li class="flex items-start gap-2.5 text-xs sm:text-sm text-[#1E40AF]/85 leading-relaxed">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-[#2563EB]" aria-hidden="true" />
              <span>Mention what went well to encourage workers.</span>
            </li>
            <li class="flex items-start gap-2.5 text-xs sm:text-sm text-[#1E40AF]/85 leading-relaxed">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-[#2563EB]" aria-hidden="true" />
              <span>Suggest clear improvements if needed.</span>
            </li>
            <li class="flex items-start gap-2.5 text-xs sm:text-sm text-[#1E40AF]/85 leading-relaxed">
              <CheckCircle class="w-4 h-4 mt-0.5 shrink-0 text-[#2563EB]" aria-hidden="true" />
              <span>Your feedback directly helps improve public services.</span>
            </li>
          </ul>
        </section>

        <!-- Previous Feedback -->
        <section class="bg-white rounded-2xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] border border-slate-200/80 p-5 sm:p-6">
          <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-4">Your Past Feedback</h3>
          <div class="space-y-3.5">
            <div
              v-for="fb in pastFeedback"
              :key="fb.id"
              class="p-4 border border-slate-200/70 rounded-xl bg-slate-50/60 hover:bg-slate-50 hover:border-slate-300/80 transition-colors"
            >
              <div class="flex justify-between items-center gap-2 mb-2">
                <div class="flex gap-0.5 shrink-0">
                  <Star
                    v-for="s in 5"
                    :key="s"
                    :class="['w-3.5 h-3.5', s <= fb.rating ? 'text-amber-400 fill-amber-400' : 'text-slate-300']"
                  />
                </div>
                <span class="text-[11px] text-slate-400 font-medium tabular-nums">{{ fb.date }}</span>
              </div>
              <p class="text-xs sm:text-sm text-slate-600 mb-2 line-clamp-2 leading-relaxed break-words">"{{ fb.comment }}"</p>
              <p class="text-[10px] font-bold text-slate-400 uppercase tracking-wider font-mono tabular-nums">{{ fb.id }}</p>
            </div>
          </div>
        </section>

      </aside>
    </div>
  </div>

  <!-- Success Modal -->
  <div
    v-if="showSuccess"
    role="dialog"
    aria-modal="true"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm animate-fade-in"
  >
    <div class="bg-white p-6 sm:p-8 rounded-2xl max-w-sm w-full text-center shadow-2xl border border-slate-200/80">
      <div class="w-16 h-16 sm:w-20 sm:h-20 bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/20 rounded-2xl flex items-center justify-center mx-auto mb-5">
        <ThumbsUp class="w-8 h-8 sm:w-10 sm:h-10" aria-hidden="true" />
      </div>
      <h3 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight mb-2">Thank You!</h3>
      <p class="text-slate-600 mb-4 text-sm leading-relaxed">
        Your feedback has been submitted successfully and will help us improve CivicDesk.
      </p>
      <div class="flex justify-center gap-1 mb-6 sm:mb-8">
        <Star v-for="i in form.overallRating" :key="i" class="w-6 h-6 text-amber-400 fill-amber-400" />
      </div>
      <div class="space-y-2.5">
        <button
          type="button"
          @click="router.push('/citizen/dashboard')"
          class="w-full min-h-[44px] bg-[#2563EB] hover:bg-[#1E40AF] text-white py-3 rounded-xl text-sm font-semibold shadow-sm transition-colors"
        >
          Return to Dashboard
        </button>
        <button
          type="button"
          @click="router.push('/citizen/complaints')"
          class="w-full min-h-[44px] bg-slate-100 hover:bg-slate-200 text-slate-700 py-3 rounded-xl text-sm font-semibold transition-colors"
        >
          View My Complaints
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import ComplaintPicker from '@/components/dashboard/ComplaintPicker.vue'
import {
  Star, CheckCircle, MapPin, Clock, Building, User,
  Check, Camera, Trash2, Lightbulb, ThumbsUp,
  Loader2, ArrowLeft, AlertTriangle
} from 'lucide-vue-next'

const userRole = ref('Citizen')

defineProps({ id: { type: String, default: null } })

const route = useRoute()
const router = useRouter()
const isSubmitting = ref(false)
const showSuccess = ref(false)
const isLoadingComplaint = ref(true)
const complaint = ref(null)

// State
const hoverOverall = ref(0)
const form = reactive({
  overallRating: 0,
  categories: [],
  comment: '',
  improvement: '',
  recommend: 'Yes',
  photoPreview: null,
  anonymous: false,
  agreed: false
})
const errors = reactive({})

const serviceRatings = reactive([
  { id: 'quality', label: 'Quality of Work', rating: 0, hover: 0 },
  { id: 'response', label: 'Response Time', rating: 0, hover: 0 },
  { id: 'communication', label: 'Communication', rating: 0, hover: 0 },
  { id: 'resolution', label: 'Complaint Resolution', rating: 0, hover: 0 },
  { id: 'professionalism', label: 'Professional Behaviour', rating: 0, hover: 0 },
])

const feedbackCategories = [
  'Work completed properly', 'Issue resolved permanently',
  'Good communication', 'Quick response',
  'Satisfied with service', 'Clean work', 'Workers were professional'
]

const pastFeedback = ref([])

const fetchPastFeedback = async () => {
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get('http://127.0.0.1:5000/api/citizen/feedback', {
      headers: { Authorization: `Bearer ${token}` }
    })
    pastFeedback.value = data.feedback.map(fb => ({
      id: fb.complaint_id.replace('CMP-', ''),
      rating: fb.rating,
      date: fb.submitted_at ? new Date(fb.submitted_at).toLocaleDateString('en-US', { month: 'short', day: '2-digit', year: 'numeric' }) : '',
      comment: fb.comment,
    }))
  } catch (err) {
    console.error('Past feedback fetch error:', err)
  }
}
const submittedFeedback = ref(null)
const isLoadingFeedback = ref(false)

const fetchSubmittedFeedback = async (id) => {
  isLoadingFeedback.value = true
  submittedFeedback.value = null
  try {
    const token = localStorage.getItem('token')
    const { data } = await axios.get(`http://127.0.0.1:5000/api/citizen/complaints/${id}/feedback`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    submittedFeedback.value = data.feedback
  } catch (err) {
    console.error('Submitted feedback fetch error:', err)
  } finally {
    isLoadingFeedback.value = false
  }
}

const serviceRatingLabel = (id) => serviceRatings.find(r => r.id === id)?.label || id

const fetchComplaint = async () => {
  if (!route.params.id) {
    complaint.value = null
    isLoadingComplaint.value = false
    return
  }
  isLoadingComplaint.value = true
  try {
    const token = localStorage.getItem('token')
    const id = route.params.id
    const { data } = await axios.get(`http://127.0.0.1:5000/api/citizen/complaints/${id}`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    complaint.value = data.complaint
    if (complaint.value.has_feedback) {
      fetchSubmittedFeedback(id)
    }
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    complaint.value = null
    console.error('Complaint fetch error:', err)
  } finally {
    isLoadingComplaint.value = false
  }
}

onMounted(() => {
  fetchComplaint()
  fetchPastFeedback()
})
watch(() => route.params.id, fetchComplaint)

const ratingText = computed(() => {
  const val = hoverOverall.value || form.overallRating
  const texts = ['Select Rating', 'Very Poor', 'Poor', 'Average', 'Good', 'Excellent']
  return texts[val]
})

// Methods
const handleFileUpload = (e) => {
  const file = e.target.files[0]
  if (file) {
    form.photoPreview = URL.createObjectURL(file)
  }
}

const validate = () => {
  Object.keys(errors).forEach(k => delete errors[k])
  let isValid = true

  if (form.overallRating === 0) {
    errors.overallRating = 'Please provide an overall rating.'
    isValid = false
  }
  if (form.comment.length < 20) {
    errors.comment = 'Please write at least 20 characters.'
    isValid = false
  }
  if (form.comment.length > 1000) {
    errors.comment = 'Comment cannot exceed 1000 characters.'
    isValid = false
  }
  if (!form.agreed) {
    errors.agreed = 'You must confirm your feedback is genuine.'
    isValid = false
  }

  return isValid
}

const submitFeedback = async () => {
  if (!validate()) return
  isSubmitting.value = true
  try {
    const token = localStorage.getItem('token')
    const id = route.params.id
    const { data } = await axios.post(
      `http://127.0.0.1:5000/api/citizen/complaints/${id}/feedback`,
      {
        overallRating: form.overallRating,
        serviceRatings: serviceRatings.map(r => ({ id: r.id, rating: r.rating })),
        categories: form.categories,
        comment: form.comment,
        improvement: form.improvement,
        recommend: form.recommend,
        anonymous: form.anonymous,
      },
      { headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' } }
    )
    if (data.success) showSuccess.value = true
  } catch (err) {
    if (err.response?.status === 401) router.push('/login')
    const msg = err.response?.data?.message || 'Submission failed. Please try again.'
    errors.submit = msg
  } finally {
    isSubmitting.value = false
  }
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
</style>