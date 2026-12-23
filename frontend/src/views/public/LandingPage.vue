<template>
  <div class="min-h-screen bg-[#F8FAFC] font-sans font-inter text-slate-800 overflow-x-hidden">

    <!-- Reusable Navbar -->
    <Navbar />

    <main class="animate-fade-in">
      <!-- Hero Section -->
      <section
        id="home"
        class="scroll-mt-20 relative overflow-hidden bg-white border-b border-slate-200/75 pt-24 pb-14 sm:pt-28 sm:pb-20 lg:pt-36 lg:pb-24 px-4 sm:px-6 lg:px-8"
      >
        <!-- Subtle Background Accent -->
        <div
          class="absolute inset-0 hero-dot-pattern opacity-45 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute -top-28 -right-28 w-72 h-72 sm:w-[28rem] sm:h-[28rem] rounded-full bg-blue-100/60 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute -bottom-24 -left-24 w-64 h-64 sm:w-80 sm:h-80 rounded-full bg-indigo-50/70 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="relative z-10 max-w-7xl mx-auto flex flex-col lg:flex-row items-center gap-10 lg:gap-14 xl:gap-16">
          <div class="flex-1 w-full min-w-0 text-center lg:text-left">
            <h1 class="text-[28px] sm:text-4xl md:text-5xl lg:text-[52px] xl:text-[58px] font-extrabold text-slate-900 tracking-[-0.025em] leading-[1.12] mb-5 sm:mb-6 animate-slide-up break-words">
              Report Civic Issues.<br />
              <span class="bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] bg-clip-text text-transparent">
                Track Every Complaint.
              </span><br />
              Build Better Communities.
            </h1>

            <p class="text-base sm:text-lg xl:text-xl text-slate-600 mb-8 sm:mb-10 max-w-2xl mx-auto lg:mx-0 leading-relaxed">
              CivicDesk makes it easy for citizens to report civic issues, monitor complaint progress, and stay
              connected with local authorities through one secure and transparent platform.
            </p>

            <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center lg:justify-start gap-3 sm:gap-4 mb-9 sm:mb-11 max-w-sm sm:max-w-none mx-auto lg:mx-0">
              <router-link
                to="/register"
                class="min-h-[50px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white font-semibold px-7 sm:px-8 py-3.5 rounded-xl shadow-sm hover:shadow-lg hover:shadow-blue-600/20 transition-all duration-200 text-sm sm:text-base focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
              >
                <span>Report a Complaint</span>
                <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
              </router-link>
              <a
                href="#how-it-works"
                class="min-h-[50px] inline-flex items-center justify-center bg-white hover:bg-slate-50 active:scale-[0.99] text-slate-700 hover:text-slate-900 border border-slate-200 hover:border-slate-300 font-semibold px-7 sm:px-8 py-3.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-all duration-200 text-sm sm:text-base focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40 focus-visible:ring-offset-2"
              >
                Learn More
              </a>
            </div>

            <div class="flex flex-wrap items-center justify-center lg:justify-start gap-x-5 gap-y-2.5 sm:gap-x-6 sm:gap-y-3 text-xs sm:text-sm font-semibold text-slate-600">
              <div
                v-for="badge in trustBadges"
                :key="badge"
                class="inline-flex items-center gap-2"
              >
                <span class="w-5 h-5 rounded-full bg-emerald-50 ring-1 ring-inset ring-emerald-500/20 flex items-center justify-center shrink-0">
                  <CheckCircle2 class="w-3.5 h-3.5 text-[#22C55E]" aria-hidden="true" />
                </span>
                <span>{{ badge }}</span>
              </div>
            </div>
          </div>

          <div class="flex-1 w-full max-w-xl lg:max-w-none relative min-w-0">
            <div
              class="absolute -inset-4 bg-blue-100/50 rounded-full blur-3xl pointer-events-none"
              aria-hidden="true"
            ></div>
            <!-- Hero Image -->
            <div class="relative rounded-2xl sm:rounded-3xl p-2 sm:p-2.5 bg-white border border-slate-200/80 shadow-[0_24px_60px_-20px_rgba(15,23,42,0.2)]">
              <div class="w-full aspect-[4/3] sm:aspect-[16/11] lg:aspect-[5/4] xl:aspect-square max-h-[520px] bg-slate-100 rounded-xl sm:rounded-2xl overflow-hidden">
                <img
                  src="../../assets/home.jpg"
                  alt="CivicDesk Illustration"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Why CivicDesk Section -->
      <section id="about" class="scroll-mt-20 py-14 sm:py-20 lg:py-24 bg-[#F8FAFC]">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="text-center mb-10 sm:mb-14 lg:mb-16">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight mb-3">
              Why CivicDesk?
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mb-4"
              aria-hidden="true"
            ></div>
            <p class="text-sm sm:text-base lg:text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
              A modern approach to solving community problems effectively and transparently.
            </p>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 sm:gap-6 lg:gap-7">
            <article
              v-for="feature in features"
              :key="feature.title"
              class="group bg-white p-6 sm:p-7 rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 flex flex-col min-w-0"
            >
              <div class="w-12 h-12 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 rounded-xl flex items-center justify-center mb-5 shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
                <component :is="feature.icon" class="w-6 h-6" aria-hidden="true" />
              </div>
              <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight mb-2.5 break-words">
                {{ feature.title }}
              </h3>
              <p class="text-sm sm:text-[15px] text-slate-600 leading-relaxed break-words">
                {{ feature.description }}
              </p>
            </article>
          </div>
        </div>
      </section>

      <!-- Civic Problems We Solve -->
      <section id="services" class="scroll-mt-20 py-14 sm:py-20 lg:py-24 bg-white border-y border-slate-200/75">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="text-center mb-10 sm:mb-14 lg:mb-16">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight mb-3">
              Common Civic Problems
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mb-4"
              aria-hidden="true"
            ></div>
            <p class="text-sm sm:text-base lg:text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
              Report exactly what needs fixing. We route it to the right department.
            </p>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5 lg:gap-6">
            <article
              v-for="problem in problems"
              :key="problem.title"
              class="group bg-[#F8FAFC] hover:bg-white p-5 sm:p-6 rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:shadow-md hover:shadow-slate-900/5 hover:-translate-y-0.5 transition-all duration-200 flex flex-col min-w-0"
            >
              <div class="w-11 h-11 rounded-xl bg-white text-slate-600 ring-1 ring-inset ring-slate-200/90 group-hover:bg-blue-50 group-hover:text-[#2563EB] group-hover:ring-blue-600/20 flex items-center justify-center mb-4 shrink-0 transition-colors duration-200">
                <component :is="problem.icon" class="w-5 h-5" aria-hidden="true" />
              </div>
              <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-1.5 break-words">
                {{ problem.title }}
              </h3>
              <p class="text-xs sm:text-sm text-slate-600 leading-relaxed break-words">
                {{ problem.desc }}
              </p>
            </article>
          </div>
        </div>
      </section>

      <!-- How It Works Section -->
      <section id="how-it-works" class="scroll-mt-20 py-14 sm:py-20 lg:py-24 bg-[#F8FAFC]">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="text-center mb-10 sm:mb-14 lg:mb-16">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight mb-3">
              How CivicDesk Works
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mb-4"
              aria-hidden="true"
            ></div>
            <p class="text-sm sm:text-base lg:text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
              A seamless process from reporting an issue to its final resolution.
            </p>
          </div>

          <div class="grid grid-cols-2 md:grid-cols-3 xl:grid-cols-6 gap-3 sm:gap-5 xl:gap-4">
            <div
              v-for="(step, index) in steps"
              :key="step.title"
              class="relative flex flex-col min-w-0"
            >
              <article class="group flex-1 bg-white rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 p-4 sm:p-6 xl:px-4 xl:py-6 flex flex-col items-center text-center min-w-0">
                <div class="relative mb-4 sm:mb-5">
                  <div class="w-12 h-12 sm:w-14 sm:h-14 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] group-hover:scale-105 rounded-2xl flex items-center justify-center transition-all duration-200 shrink-0">
                    <component :is="step.icon" class="w-5 h-5 sm:w-6 sm:h-6" aria-hidden="true" />
                  </div>
                  <span
                    class="absolute -top-2 -right-2 w-6 h-6 rounded-full bg-white text-[#1E40AF] text-[11px] font-extrabold ring-2 ring-blue-100 shadow-sm flex items-center justify-center tabular-nums"
                    aria-hidden="true"
                  >
                    {{ index + 1 }}
                  </span>
                </div>
                <h3 class="text-[13px] sm:text-sm font-bold text-slate-900 tracking-tight leading-snug break-words">
                  {{ step.title }}
                </h3>
              </article>

              <!-- Connector Arrow between adjacent steps on xl desktop -->
              <div
                v-if="index < steps.length - 1"
                class="hidden xl:flex absolute top-[52px] -translate-y-1/2 -right-4 w-4 items-center justify-center pointer-events-none z-10"
                aria-hidden="true"
              >
                <span class="w-6 h-6 rounded-full bg-[#F8FAFC] border border-slate-200 text-slate-400 flex items-center justify-center shadow-[0_1px_2px_rgba(15,23,42,0.04)] shrink-0">
                  <ChevronRight class="w-3.5 h-3.5" />
                </span>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Benefits Section -->
      <section class="py-14 sm:py-20 lg:py-24 bg-white border-y border-slate-200/75">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col lg:flex-row items-center gap-10 lg:gap-14 xl:gap-16">
          <div class="flex-1 w-full min-w-0">
            <div class="relative rounded-2xl sm:rounded-3xl p-2 sm:p-2.5 bg-white border border-slate-200/80 shadow-[0_20px_50px_-20px_rgba(15,23,42,0.18)]">
              <div class="w-full aspect-[4/3] bg-slate-100 rounded-xl sm:rounded-2xl overflow-hidden">
                <img
                  src="../../assets/home1.jpg"
                  alt="CivicDesk Benefits"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>

          <div class="flex-1 w-full min-w-0">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight leading-tight mb-4 break-words">
              Empowering Citizens. Enabling Authorities.
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mb-5"
              aria-hidden="true"
            ></div>
            <p class="text-sm sm:text-base lg:text-lg text-slate-600 mb-7 sm:mb-8 leading-relaxed">
              CivicDesk bridges the gap between the public and the government, creating a collaborative environment for
              urban maintenance.
            </p>
            <ul class="space-y-3 sm:space-y-3.5">
              <li
                v-for="benefit in benefits"
                :key="benefit"
                class="flex items-start gap-3 p-3 sm:p-3.5 rounded-xl bg-[#F8FAFC] border border-slate-200/75 shadow-[0_1px_2px_rgba(15,23,42,0.03)]"
              >
                <span class="w-6 h-6 sm:w-7 sm:h-7 rounded-lg bg-emerald-50 ring-1 ring-inset ring-emerald-500/20 flex items-center justify-center shrink-0 mt-0.5">
                  <Check class="w-3.5 h-3.5 sm:w-4 sm:h-4 text-[#22C55E]" aria-hidden="true" />
                </span>
                <span class="text-sm sm:text-base text-slate-700 font-medium leading-snug break-words min-w-0">
                  {{ benefit }}
                </span>
              </li>
            </ul>
          </div>
        </div>
      </section>

      <!-- Testimonials -->
      <section class="py-14 sm:py-20 lg:py-24 bg-[#F8FAFC]">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="text-center mb-10 sm:mb-14 lg:mb-16">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight mb-3">
              Trusted by the Community
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mb-4"
              aria-hidden="true"
            ></div>
            <p class="text-sm sm:text-base lg:text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed">
              Hear what citizens are saying about their experience with CivicDesk.
            </p>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-5 sm:gap-6 lg:gap-8">
            <article
              v-for="review in testimonials"
              :key="review.name"
              class="relative bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 hover:border-blue-200/90 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-0.5 transition-all duration-200 flex flex-col min-w-0"
            >
              <Quote
                class="w-8 h-8 text-blue-100 absolute top-5 right-5 pointer-events-none"
                aria-hidden="true"
              />
              <div class="flex gap-1 text-amber-400 mb-4 relative z-10" aria-label="5 out of 5 stars">
                <Star v-for="i in 5" :key="i" class="w-4 h-4 sm:w-[18px] sm:h-[18px] fill-current" aria-hidden="true" />
              </div>
              <p class="text-sm sm:text-[15px] text-slate-700 mb-7 leading-relaxed flex-1 relative z-10 break-words">
                "{{ review.text }}"
              </p>
              <div class="flex items-center gap-3.5 pt-5 border-t border-slate-200/75 min-w-0">
                <div class="w-11 h-11 bg-gradient-to-br from-[#1E40AF] to-[#3B82F6] text-white rounded-full ring-2 ring-blue-100 flex items-center justify-center font-bold text-base shrink-0 shadow-sm">
                  {{ review.name.charAt(0) }}
                </div>
                <div class="min-w-0">
                  <h4 class="text-sm sm:text-base font-bold text-slate-900 leading-tight truncate">
                    {{ review.name }}
                  </h4>
                  <p class="text-xs sm:text-sm text-slate-500 font-medium mt-0.5 truncate">
                    {{ review.role }}
                  </p>
                </div>
              </div>
            </article>
          </div>
        </div>
      </section>

      <!-- FAQ Section -->
      <section id="faqs" class="scroll-mt-20 py-14 sm:py-20 lg:py-24 bg-white border-t border-slate-200/75">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="text-center mb-10 sm:mb-12 lg:mb-14">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight mb-3">
              Frequently Asked Questions
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mb-4"
              aria-hidden="true"
            ></div>
            <p class="text-sm sm:text-base lg:text-lg text-slate-600 leading-relaxed">
              Everything you need to know about using the platform.
            </p>
          </div>

          <div class="space-y-3 sm:space-y-3.5">
            <div
              v-for="(faq, index) in faqs"
              :key="faq.question"
              :class="[
                'rounded-2xl border overflow-hidden transition-all duration-200 min-w-0',
                activeFaq === index
                  ? 'bg-white border-blue-200/90 shadow-md shadow-slate-900/5 ring-1 ring-[#2563EB]/10'
                  : 'bg-[#F8FAFC]/70 hover:bg-white border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-slate-300 hover:shadow-sm'
              ]"
            >
              <button
                type="button"
                @click="toggleFaq(index)"
                :aria-expanded="activeFaq === index"
                :aria-controls="`home-faq-answer-${index}`"
                class="w-full min-h-[56px] flex items-center justify-between gap-3 sm:gap-4 px-5 py-4 sm:px-6 sm:py-5 text-left hover:bg-slate-50/70 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
              >
                <span
                  :class="[
                    'text-sm sm:text-base font-bold leading-snug break-words min-w-0 transition-colors',
                    activeFaq === index ? 'text-[#1E40AF]' : 'text-slate-900'
                  ]"
                >
                  {{ faq.question }}
                </span>
                <span
                  :class="[
                    'w-8 h-8 rounded-full flex items-center justify-center shrink-0 transition-all duration-200',
                    activeFaq === index
                      ? 'bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15'
                      : 'bg-slate-100/90 text-slate-500'
                  ]"
                >
                  <ChevronDown
                    :class="[
                      'w-4 h-4 transition-transform duration-200',
                      activeFaq === index ? 'rotate-180' : ''
                    ]"
                    aria-hidden="true"
                  />
                </span>
              </button>

              <div
                :id="`home-faq-answer-${index}`"
                role="region"
                :aria-hidden="activeFaq !== index"
                :class="['accordion-content', { 'is-open': activeFaq === index }]"
              >
                <div class="accordion-inner">
                  <div class="px-5 sm:px-6 pb-5 pt-4 text-sm sm:text-[15px] text-slate-600 leading-relaxed border-t border-slate-100 break-words">
                    {{ faq.answer }}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- CTA Banner -->
      <section class="relative overflow-hidden py-16 sm:py-20 lg:py-24 bg-[#0F172A] text-center px-4 sm:px-6 lg:px-8">
        <div
          class="absolute inset-0 cta-dot-pattern opacity-20 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 sm:w-[34rem] sm:h-[22rem] rounded-full bg-[#2563EB]/20 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="relative z-10 max-w-3xl mx-auto">
          <h2 class="text-2xl sm:text-4xl lg:text-5xl font-extrabold text-white tracking-tight leading-tight mb-5 break-words">
            Help Make Your City Better.
          </h2>
          <p class="text-sm sm:text-lg lg:text-xl text-slate-300 mb-8 sm:mb-10 max-w-2xl mx-auto leading-relaxed">
            Join CivicDesk today and report civic issues with confidence. Together, we can build a stronger community.
          </p>
          <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto">
            <router-link
              to="/register"
              class="min-h-[50px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1D4ED8] active:scale-[0.99] text-white font-semibold px-8 py-3.5 rounded-xl shadow-lg shadow-blue-950/40 transition-all duration-200 text-sm sm:text-base focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-400 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              <span>Register Now</span>
              <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
            </router-link>
            <router-link
              to="/login"
              class="min-h-[50px] inline-flex items-center justify-center bg-white/5 hover:bg-white/10 active:scale-[0.99] border border-slate-600/90 hover:border-slate-400 text-white font-semibold px-8 py-3.5 rounded-xl backdrop-blur-sm transition-all duration-200 text-sm sm:text-base focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              Login to Account
            </router-link>
          </div>
        </div>
      </section>
    </main>

    <!-- Reusable Footer -->
    <Footer />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import {
  CheckCircle2, FileText, Crosshair,
  Bell, Zap, Trash2, Map, LightbulbOff, Droplet,
  Waves, AlertTriangle, Building2, UserPlus, FileEdit,
  UserCheck, HardHat, CheckSquare, MessageSquare,
  Check, Star, ChevronDown, ChevronRight,
  ArrowRight, Quote
} from 'lucide-vue-next'

// --- State ---
const activeFaq = ref(0)

// --- Data ---
const trustBadges = [
  'Easy Complaint Reporting',
  'Transparent Tracking',
  'Faster Resolution',
  'Secure Platform'
]

const features = [
  { title: 'Complaint Submission', description: 'Report civic issues in just a few simple steps with photo evidence.', icon: FileText },
  { title: 'Complaint Tracking', description: 'Track every complaint from initial submission to final completion.', icon: Crosshair },
  { title: 'Real-time Notifications', description: 'Receive updates via SMS/Email whenever your complaint status changes.', icon: Bell },
  { title: 'Faster Resolution', description: 'Improve direct communication between citizens and civic authorities.', icon: Zap },
]

const problems = [
  { title: 'Garbage Collection', desc: 'Missed collections or dumps.', icon: Trash2 },
  { title: 'Road Potholes', desc: 'Damaged or dangerous roads.', icon: Map },
  { title: 'Streetlight Failure', desc: 'Broken or non-functioning lights.', icon: LightbulbOff },
  { title: 'Water Leakage', desc: 'Burst pipes and public leaks.', icon: Droplet },
  { title: 'Blocked Drainage', desc: 'Clogged drains and flooding.', icon: Waves },
  { title: 'Illegal Dumping', desc: 'Unauthorized waste disposal.', icon: AlertTriangle },
  { title: 'Property Damage', desc: 'Vandalism to public assets.', icon: Building2 },
  { title: 'Overflowing Dustbins', desc: 'Public bins requiring clearance.', icon: Trash2 },
]

const steps = [
  { title: 'Register', icon: UserPlus },
  { title: 'Submit Complaint', icon: FileEdit },
  { title: 'Officer Reviews', icon: UserCheck },
  { title: 'Worker Assigned', icon: HardHat },
  { title: 'Issue Resolved', icon: CheckSquare },
  { title: 'Citizen Updates', icon: MessageSquare },
]

const benefits = [
  'Faster Complaint Reporting directly from your phone',
  'Transparent Complaint Tracking with audit trails',
  'Improved Communication with municipal workers',
  'Better Accountability for government departments',
  'Safer Communities through rapid hazard fixes',
  'Cleaner Environment via proper waste management reporting'
]

const testimonials = [
  { name: 'Sarah Jenkins', role: 'Citizen', text: 'I reported a severe pothole in my neighborhood, and it was filled within 48 hours. The status tracking kept me informed the whole time.' },
  { name: 'Michael Chen', role: 'Working Professional', text: 'CivicDesk is exactly what our city needed. No more calling government offices and waiting on hold. The UI is incredibly intuitive.' },
  { name: 'Priya Sharma', role: 'Shop Owner', text: 'The overflowing dustbins near my shop were affecting business. After using CivicDesk, the waste management team responds consistently.' },
]

const faqs = [
  { question: 'How do I report a complaint?', answer: 'Simply create an account, log in, and click the "Report Issue" button. Fill out the form with the category, location, and a description of the problem.' },
  { question: 'How can I track my complaint?', answer: 'Your dashboard contains a "My Complaints" section where you can see the real-time status (Pending, Assigned, In Progress, Resolved) of every issue you submit.' },
  { question: 'How long does resolution take?', answer: 'Resolution times vary by the severity and type of complaint. Minor issues like garbage collection often resolve in 24-48 hours, while infrastructural repairs may take longer.' },
  { question: 'Who handles my complaint?', answer: 'Your complaint is automatically routed to the relevant Civic Officer for your zone, who then assigns it to a specialized Field Worker for action.' },
  { question: 'Can I upload images?', answer: 'Yes! We strongly encourage uploading images when submitting a complaint, as visual evidence helps authorities assess and resolve the issue faster.' },
]

// --- Logic ---
const toggleFaq = (index) => {
  activeFaq.value = activeFaq.value === index ? -1 : index
}
</script>

<style>
html {
  scroll-behavior: smooth;
}
</style>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans,
.font-inter {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.hero-dot-pattern {
  background-image: radial-gradient(#cbd5e1 1px, transparent 1px);
  background-size: 24px 24px;
}

.cta-dot-pattern {
  background-image: radial-gradient(rgba(148, 163, 184, 0.5) 1px, transparent 1px);
  background-size: 22px 22px;
}

.accordion-content {
  display: grid;
  grid-template-rows: 0fr;
  opacity: 0;
  transition: grid-template-rows 0.25s ease, opacity 0.2s ease;
}

.accordion-content.is-open {
  grid-template-rows: 1fr;
  opacity: 1;
}

.accordion-inner {
  overflow: hidden;
}

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

.animate-slide-up {
  animation: slideUp 0.55s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideUp {
  from { opacity: 0; transform: translateY(16px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>