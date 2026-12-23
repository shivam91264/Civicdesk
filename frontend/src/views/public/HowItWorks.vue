<template>
  <div class="min-h-screen bg-[#F8FAFC] font-sans text-slate-800 overflow-x-hidden">
    <Navbar />

    <main class="pt-16 sm:pt-20 animate-fade-in">
      <!-- Hero Section -->
      <section class="relative overflow-hidden bg-white border-b border-slate-200/75 py-12 sm:py-16 lg:py-24 px-4 sm:px-6 lg:px-8">
        <!-- Subtle Background Accent -->
        <div
          class="absolute inset-0 hero-dot-pattern opacity-45 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute -top-24 -right-24 w-72 h-72 sm:w-96 sm:h-96 rounded-full bg-blue-100/50 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="relative z-10 max-w-7xl mx-auto flex flex-col lg:flex-row items-center gap-10 lg:gap-14">
          <div class="flex-1 w-full min-w-0 text-center lg:text-left">
            <h1 class="text-3xl sm:text-4xl lg:text-[52px] font-extrabold text-slate-900 tracking-[-0.025em] leading-[1.12] mb-5 sm:mb-6 break-words">
              How CivicDesk Works
            </h1>
            <p class="text-base sm:text-lg text-slate-600 mb-7 sm:mb-9 max-w-xl mx-auto lg:mx-0 leading-relaxed">
              From reporting a civic issue to its successful resolution, CivicDesk keeps every step simple, transparent,
              and easy to track.
            </p>
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center lg:justify-start gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto lg:mx-0">
              <router-link
                to="/citizen/submit"
                class="min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold transition-all duration-200 shadow-sm hover:shadow-md hover:shadow-blue-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
              >
                <span>Report a Complaint</span>
                <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
              </router-link>
              <button
                type="button"
                class="min-h-[48px] inline-flex items-center justify-center bg-white hover:bg-slate-50 active:scale-[0.99] text-slate-700 hover:text-slate-900 border border-slate-200 hover:border-slate-300 px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40 focus-visible:ring-offset-2"
              >
                Learn More
              </button>
            </div>
          </div>

          <div class="flex-1 w-full min-w-0">
            <div class="relative rounded-2xl p-2 bg-white border border-slate-200/80 shadow-[0_20px_50px_-20px_rgba(15,23,42,0.18)]">
              <div class="w-full aspect-[16/10] sm:aspect-[16/9] lg:aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img
                  src="../../assets/howitworks.jpg"
                  alt="How CivicDesk Works Workflow"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Workflow Timeline Section -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="text-center mb-10 sm:mb-14 lg:mb-16">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
            Complete Complaint Workflow
          </h2>
          <div
            class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
            aria-hidden="true"
          ></div>
        </div>

        <!-- Desktop Horizontal Workflow (2 clean rows of 4 steps) -->
        <div class="hidden lg:grid grid-cols-4 gap-x-6 xl:gap-x-8 gap-y-8 xl:gap-y-10">
          <div
            v-for="(step, index) in workflowSteps"
            :key="step.title"
            class="relative flex flex-col min-w-0"
          >
            <article class="group flex-1 bg-white rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 pt-6 pb-6 px-5 xl:px-6 flex flex-col items-center text-center min-w-0">
              <div class="relative mb-5">
                <div class="w-14 h-14 rounded-2xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] group-hover:scale-105 transition-all duration-200">
                  <component :is="step.icon" class="w-6 h-6" aria-hidden="true" />
                </div>
                <span
                  class="absolute -top-2 -right-2 w-6 h-6 rounded-full bg-white text-[#1E40AF] text-[11px] font-extrabold ring-2 ring-blue-100 shadow-sm flex items-center justify-center tabular-nums"
                  aria-hidden="true"
                >
                  {{ index + 1 }}
                </span>
              </div>
              <h3 class="text-base font-bold text-slate-900 tracking-tight mb-2 break-words">
                {{ step.title }}
              </h3>
              <p class="text-sm text-slate-600 leading-relaxed break-words">
                {{ step.desc }}
              </p>
            </article>

            <!-- Row-Aware Connector (only between columns 1-2, 2-3, 3-4) -->
            <div
              v-if="(index + 1) % 4 !== 0 && index < workflowSteps.length - 1"
              class="absolute top-[52px] -translate-y-1/2 -right-6 xl:-right-8 w-6 xl:w-8 flex items-center justify-center pointer-events-none z-10"
              aria-hidden="true"
            >
              <span class="w-6 h-6 rounded-full bg-[#F8FAFC] border border-slate-200 text-slate-400 flex items-center justify-center shadow-[0_1px_2px_rgba(15,23,42,0.04)]">
                <ChevronRight class="w-3.5 h-3.5" />
              </span>
            </div>
          </div>
        </div>

        <!-- Mobile/Tablet Vertical Workflow -->
        <div class="lg:hidden max-w-2xl mx-auto">
          <div
            v-for="(step, index) in workflowSteps"
            :key="step.title"
            class="flex items-stretch gap-3.5 sm:gap-5"
          >
            <div class="flex flex-col items-center shrink-0">
              <div class="relative pt-1">
                <div class="w-10 h-10 sm:w-12 sm:h-12 bg-white text-[#2563EB] ring-1 ring-inset ring-blue-600/20 rounded-xl shadow-sm flex items-center justify-center shrink-0">
                  <component :is="step.icon" class="w-5 h-5" aria-hidden="true" />
                </div>
                <span
                  class="absolute -top-0.5 -right-1.5 w-5 h-5 rounded-full bg-[#2563EB] text-white text-[10px] font-bold ring-2 ring-[#F8FAFC] flex items-center justify-center tabular-nums"
                  aria-hidden="true"
                >
                  {{ index + 1 }}
                </span>
              </div>
              <div
                v-if="index < workflowSteps.length - 1"
                class="w-0.5 flex-1 bg-gradient-to-b from-blue-300/80 to-slate-200 my-1.5 rounded-full"
                aria-hidden="true"
              ></div>
            </div>

            <div
              :class="[
                'flex-1 min-w-0',
                index < workflowSteps.length - 1 ? 'pb-4 sm:pb-5' : ''
              ]"
            >
              <article class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] p-4 sm:p-5 min-w-0">
                <h3 class="text-sm sm:text-base font-bold text-slate-900 tracking-tight mb-1 break-words">
                  {{ step.title }}
                </h3>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed break-words">
                  {{ step.desc }}
                </p>
              </article>
            </div>
          </div>
        </div>
      </section>

      <!-- Role-Based Workflow -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 bg-white border-y border-slate-200/75">
        <div class="max-w-7xl mx-auto">
          <div class="text-center mb-10 sm:mb-14">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
              Who Does What?
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
              aria-hidden="true"
            ></div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-5 sm:gap-6 lg:gap-8">
            <article
              v-for="role in roles"
              :key="role.title"
              class="group bg-[#F8FAFC] hover:bg-white rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 overflow-hidden flex flex-col min-w-0"
            >
              <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
              <div class="p-6 sm:p-8 flex-1 flex flex-col min-w-0">
                <div class="flex items-center gap-3.5 mb-6 pb-4 border-b border-slate-200/75">
                  <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
                    <component :is="roleIcon(role.title)" class="w-5 h-5" aria-hidden="true" />
                  </div>
                  <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight break-words min-w-0">
                    {{ role.title }}
                  </h3>
                </div>

                <ul class="space-y-3.5 text-left">
                  <li
                    v-for="item in role.tasks"
                    :key="item"
                    class="flex items-start gap-3 text-sm sm:text-[15px] text-slate-600 leading-snug"
                  >
                    <CheckCircle class="w-[18px] h-[18px] text-[#22C55E] shrink-0 mt-0.5" aria-hidden="true" />
                    <span class="break-words min-w-0">{{ item }}</span>
                  </li>
                </ul>
              </div>
            </article>
          </div>
        </div>
      </section>

      <!-- FAQ Section -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 max-w-3xl mx-auto">
        <div class="text-center mb-10 sm:mb-12">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
            Frequently Asked Questions
          </h2>
          <div
            class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
            aria-hidden="true"
          ></div>
        </div>

        <div class="space-y-3 sm:space-y-3.5">
          <div
            v-for="(faq, index) in faqs"
            :key="faq.q"
            :class="[
              'bg-white rounded-2xl border overflow-hidden transition-all duration-200 min-w-0',
              activeFaq === index
                ? 'border-blue-200/90 shadow-md shadow-slate-900/5 ring-1 ring-[#2563EB]/10'
                : 'border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-slate-300 hover:shadow-sm'
            ]"
          >
            <button
              type="button"
              @click="toggleFaq(index)"
              :aria-expanded="activeFaq === index"
              :aria-controls="`how-faq-answer-${index}`"
              class="w-full min-h-[56px] px-5 py-4 sm:px-6 sm:py-5 text-left flex justify-between items-center gap-3 sm:gap-4 hover:bg-slate-50/70 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
            >
              <span
                :class="[
                  'text-sm sm:text-base font-bold leading-snug break-words min-w-0 transition-colors',
                  activeFaq === index ? 'text-[#1E40AF]' : 'text-slate-900'
                ]"
              >
                {{ faq.q }}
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
              :id="`how-faq-answer-${index}`"
              role="region"
              :aria-hidden="activeFaq !== index"
              :class="['accordion-content', { 'is-open': activeFaq === index }]"
            >
              <div class="accordion-inner">
                <div class="px-5 sm:px-6 pb-5 pt-4 text-sm sm:text-[15px] text-slate-600 leading-relaxed border-t border-slate-100 break-words">
                  {{ faq.a }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- CTA -->
      <section class="relative overflow-hidden py-16 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 bg-[#0F172A] text-white text-center">
        <div
          class="absolute inset-0 cta-dot-pattern opacity-20 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 sm:w-[34rem] sm:h-[22rem] rounded-full bg-[#2563EB]/20 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="relative z-10 max-w-3xl mx-auto">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold tracking-tight leading-tight mb-4 sm:mb-5 break-words">
            Ready to Improve Your Community?
          </h2>
          <p class="text-sm sm:text-base lg:text-lg text-slate-300 mb-8 sm:mb-10 max-w-lg mx-auto leading-relaxed">
            Join CivicDesk today and help make your city cleaner, safer, and more transparent.
          </p>
          <div class="flex justify-center">
            <router-link
              to="/register"
              class="w-full sm:w-auto max-w-xs sm:max-w-none min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1D4ED8] active:scale-[0.99] text-white px-10 py-3.5 rounded-xl text-sm sm:text-base font-semibold shadow-lg shadow-blue-950/40 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-400 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              <span>Register</span>
              <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
            </router-link>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import {
  User, Clipboard, ShieldCheck, Users, Wrench,
  Bell, CheckCircle, Star, ChevronDown,
  ChevronRight, ArrowRight
} from 'lucide-vue-next'

const activeFaq = ref(0)

const workflowSteps = [
  { title: 'Registration', desc: 'Create your secure account.', icon: User },
  { title: 'Submit Complaint', desc: 'Fill in details and location.', icon: Clipboard },
  { title: 'Verification', desc: 'Officer reviews complaint validity.', icon: ShieldCheck },
  { title: 'Assignment', desc: 'Task assigned to field worker.', icon: Users },
  { title: 'Work Started', desc: 'Action taken on-site.', icon: Wrench },
  { title: 'Notifications', desc: 'Citizen receives status update.', icon: Bell },
  { title: 'Resolution', desc: 'Issue fixed and verified.', icon: CheckCircle },
  { title: 'Feedback', desc: 'Citizen rates the service.', icon: Star }
]

const roles = [
  { title: 'Citizen', tasks: ['Register', 'Submit Complaint', 'Track Progress', 'Receive Notifications', 'Provide Feedback'] },
  { title: 'Civic Officer', tasks: ['Verify Complaint', 'Assign Task', 'Monitor Performance', 'View Analytics', 'Supervise Work'] },
  { title: 'Field Worker', tasks: ['Receive Job', 'Navigate to site', 'Update Status', 'Upload Evidence', 'Finish Task'] }
]

const roleIcon = (title) => {
  switch (title) {
    case 'Citizen': return User
    case 'Civic Officer': return ShieldCheck
    case 'Field Worker': return Wrench
    default: return Users
  }
}

const faqs = [
  { q: 'How do I report a complaint?', a: 'Sign up, click "Report a Complaint," select your category, and describe the issue.' },
  { q: 'How do I track my complaint?', a: 'Check the "My Complaints" section of your dashboard for live updates.' }
]

const toggleFaq = (i) => {
  activeFaq.value = activeFaq.value === i ? -1 : i
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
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

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>