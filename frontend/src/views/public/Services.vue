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
              Our Services
            </h1>
            <p class="text-base sm:text-lg text-slate-600 mb-7 sm:mb-9 max-w-2xl mx-auto lg:mx-0 leading-relaxed">
              CivicDesk provides a complete digital platform for reporting, managing, tracking, and resolving civic
              complaints efficiently.
            </p>
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center lg:justify-start gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto lg:mx-0">
              <router-link
                to="/citizen/submit"
                class="min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold transition-all duration-200 shadow-sm hover:shadow-md hover:shadow-blue-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
              >
                <span>Report Complaint</span>
                <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
              </router-link>
              <router-link
                to="/contact"
                class="min-h-[48px] inline-flex items-center justify-center bg-white hover:bg-slate-50 active:scale-[0.99] text-slate-700 hover:text-slate-900 border border-slate-200 hover:border-slate-300 px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40 focus-visible:ring-offset-2"
              >
                Contact Us
              </router-link>
            </div>
          </div>

          <div class="flex-1 w-full min-w-0">
            <div class="relative rounded-2xl p-2 bg-white border border-slate-200/80 shadow-[0_20px_50px_-20px_rgba(15,23,42,0.18)]">
              <div class="w-full aspect-[16/10] sm:aspect-[16/9] lg:aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img
                  src="../../assets/services.jpg"
                  alt="CivicDesk Services"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Why It Matters -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="text-center mb-8 sm:mb-10">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
            Making Civic Services Easier
          </h2>
          <div
            class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
            aria-hidden="true"
          ></div>
        </div>

        <div class="bg-white rounded-2xl shadow-[0_1px_3px_rgba(15,23,42,0.05),0_12px_32px_-18px_rgba(15,23,42,0.1)] border border-slate-200/80 overflow-hidden max-w-5xl mx-auto">
          <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
          <div class="p-6 sm:p-10 lg:p-12">
            <p class="text-base sm:text-lg text-slate-600 leading-[1.8] text-center max-w-3xl mx-auto break-words">
              Communication between citizens and municipal authorities is often fragmented. CivicDesk removes these
              barriers by digitizing the entire complaint lifecycle.
              We replace confusion with <strong class="font-semibold text-slate-900">transparency</strong>, ensuring every
              report is tracked, assigned, and resolved with <strong class="font-semibold text-slate-900">efficiency</strong>.
              By providing a single source of truth, we foster a culture of accountability and community care.
            </p>
          </div>
        </div>
      </section>

      <!-- Core Services -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 bg-white border-y border-slate-200/75">
        <div class="max-w-7xl mx-auto">
          <div class="text-center mb-10 sm:mb-14">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
              Core Services
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
              aria-hidden="true"
            ></div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5 sm:gap-6 lg:gap-7">
            <article
              v-for="service in coreServices"
              :key="service.title"
              class="group bg-[#F8FAFC] hover:bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 flex flex-col min-w-0"
            >
              <div class="w-12 h-12 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-5 shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
                <component :is="service.icon" class="w-6 h-6" aria-hidden="true" />
              </div>
              <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight mb-2.5 break-words">
                {{ service.title }}
              </h3>
              <p class="text-sm sm:text-[15px] text-slate-600 leading-relaxed mb-6 flex-1 break-words">
                {{ service.desc }}
              </p>
              <div class="mt-auto pt-4 border-t border-slate-200/70">
                <button
                  type="button"
                  class="inline-flex items-center gap-1.5 text-[#2563EB] hover:text-[#1E40AF] font-semibold text-sm transition-colors group-hover:gap-2 rounded-lg focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-2"
                >
                  <span>Learn More →</span>
                </button>
              </div>
            </article>
          </div>
        </div>
      </section>

      <!-- Role-Based Services -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="text-center mb-10 sm:mb-14">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
            Services for Every User
          </h2>
          <div
            class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
            aria-hidden="true"
          ></div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 lg:gap-8">
          <article
            v-for="role in roleServices"
            :key="role.title"
            class="group bg-white rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 overflow-hidden flex flex-col min-w-0"
          >
            <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
            <div class="p-6 lg:p-8 flex-1 flex flex-col min-w-0">
              <div class="flex items-center gap-3.5 mb-6 pb-4 border-b border-slate-100">
                <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
                  <component :is="roleIcon(role.title)" class="w-5 h-5" aria-hidden="true" />
                </div>
                <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight break-words min-w-0">
                  {{ role.title }}
                </h3>
              </div>

              <ul class="space-y-3.5 text-left">
                <li
                  v-for="item in role.items"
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
      </section>

      <!-- Statistics -->
      <section
        ref="statsSection"
        class="relative overflow-hidden py-14 sm:py-20 px-4 sm:px-6 lg:px-8 bg-gradient-to-br from-[#1E40AF] via-[#2563EB] to-[#1D4ED8] text-white"
      >
        <div
          class="absolute inset-0 cta-dot-pattern opacity-20 pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute -top-24 -left-24 w-72 h-72 rounded-full bg-blue-300/20 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>
        <div
          class="absolute -bottom-24 -right-24 w-72 h-72 rounded-full bg-indigo-900/30 blur-3xl pointer-events-none"
          aria-hidden="true"
        ></div>

        <div class="relative z-10 max-w-7xl mx-auto grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-5 lg:gap-6 text-center">
          <div
            v-for="(stat, index) in stats"
            :key="stat.title"
            class="bg-white/10 backdrop-blur-sm border border-white/15 rounded-2xl p-4 sm:p-6 lg:p-7 flex flex-col items-center justify-center min-w-0 hover:bg-white/[0.14] transition-colors duration-200"
          >
            <div class="w-10 h-10 sm:w-12 sm:h-12 rounded-xl bg-white/15 ring-1 ring-inset ring-white/20 flex items-center justify-center mb-3 sm:mb-4 shrink-0">
              <component :is="statIcon(stat.title)" class="w-5 h-5 sm:w-6 sm:h-6 text-white" aria-hidden="true" />
            </div>
            <p class="text-2xl sm:text-4xl lg:text-5xl font-extrabold tracking-tight leading-none tabular-nums mb-1.5 sm:mb-2">
              {{ animatedStats[index] }}+
            </p>
            <p class="text-xs sm:text-sm text-blue-100 font-semibold leading-snug break-words">
              {{ stat.title }}
            </p>
          </div>
        </div>
      </section>

      <!-- FAQ -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 bg-white border-b border-slate-200/75">
        <div class="max-w-3xl mx-auto">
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
                'rounded-2xl border overflow-hidden transition-all duration-200 min-w-0',
                activeFaq === index
                  ? 'bg-white border-blue-200/90 shadow-md shadow-slate-900/5 ring-1 ring-[#2563EB]/10'
                  : 'bg-[#F8FAFC]/70 hover:bg-white border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-slate-300'
              ]"
            >
              <button
                type="button"
                @click="toggleFaq(index)"
                :aria-expanded="activeFaq === index"
                :aria-controls="`services-faq-answer-${index}`"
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
                :id="`services-faq-answer-${index}`"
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
            Start Reporting Civic Issues Today
          </h2>
          <p class="text-sm sm:text-base lg:text-lg text-slate-300 mb-8 sm:mb-10 max-w-lg mx-auto leading-relaxed">
            Join CivicDesk and help create cleaner, safer, and smarter communities.
          </p>
          <div class="flex justify-center">
            <router-link
              to="/register"
              class="w-full sm:w-auto max-w-xs sm:max-w-none min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1D4ED8] active:scale-[0.99] text-white px-10 py-3.5 rounded-xl text-sm sm:text-base font-semibold shadow-lg shadow-blue-950/40 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-400 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              <span>Register Now</span>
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
import { ref, onMounted, onBeforeUnmount } from 'vue'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import {
  ClipboardList, Search, Bell, Shield, Users,
  MapPin, CheckCircle, ChevronDown, Clock, Layers,
  ArrowRight, User, ShieldCheck, Wrench
} from 'lucide-vue-next'

const activeFaq = ref(0)
const statsSection = ref(null)
const statsAnimated = ref(false)
const animatedStats = ref([0, 0, 0, 0])
let statsObserver = null
const activeTimers = []

const coreServices = [
  { title: 'Complaint Submission', desc: 'Report issues in seconds with intuitive forms.', icon: ClipboardList },
  { title: 'Complaint Tracking', desc: 'Real-time updates from submission to resolution.', icon: Search },
  { title: 'Image Evidence', desc: 'Upload high-quality images to verify issues.', icon: Layers },
  { title: 'Real-time Notifications', desc: 'SMS and email updates on status changes.', icon: Bell },
  { title: 'Automated Assignment', desc: 'Smart routing to correct departments.', icon: Shield },
  { title: 'Analytics Dashboard', desc: 'Monitor municipal performance trends.', icon: MapPin }
]

const roleServices = [
  { title: 'Citizen', items: ['Report complaints', 'Track progress', 'View history', 'Give feedback'] },
  { title: 'Civic Officer', items: ['Review complaints', 'Assign tasks', 'View analytics', 'Verify work'] },
  { title: 'Field Worker', items: ['Receive work orders', 'Update status', 'View location', 'Mark resolved'] }
]

const roleIcon = (title) => {
  switch (title) {
    case 'Citizen': return User
    case 'Civic Officer': return ShieldCheck
    case 'Field Worker': return Wrench
    default: return Users
  }
}

const stats = [
  { title: 'User Interviews', target: 5 },
  { title: 'Categories', target: 9 },
  { title: 'Core Services', target: 9 },
  { title: 'Workflow Stages', target: 6 }
]

const statIcon = (title) => {
  switch (title) {
    case 'User Interviews': return Users
    case 'Categories': return Layers
    case 'Core Services': return ClipboardList
    case 'Workflow Stages': return Clock
    default: return ClipboardList
  }
}

const faqs = [
  { q: 'How do I report a complaint?', a: 'Log in, click "Submit Complaint," choose a category, and describe the issue.' },
  { q: 'Can I track my status?', a: 'Yes, your dashboard provides live tracking for all your active reports.' }
]

const toggleFaq = (i) => {
  activeFaq.value = activeFaq.value === i ? -1 : i
}

const animateStats = () => {
  if (statsAnimated.value) return
  statsAnimated.value = true

  stats.forEach((stat, i) => {
    let current = 0
    const step = Math.max(1, Math.floor(stat.target / 20))
    const interval = setInterval(() => {
      current += step
      if (current >= stat.target) {
        animatedStats.value[i] = stat.target
        clearInterval(interval)
      } else {
        animatedStats.value[i] = current
      }
    }, 50)
    activeTimers.push(interval)
  })
}

onMounted(() => {
  statsObserver = new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting) {
      animateStats()
      statsObserver.disconnect()
    }
  }, { threshold: 0.5 })
  if (statsSection.value) statsObserver.observe(statsSection.value)
})

onBeforeUnmount(() => {
  if (statsObserver) statsObserver.disconnect()
  activeTimers.forEach(timer => clearInterval(timer))
})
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