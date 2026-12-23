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
              Frequently Asked Questions
            </h1>
            <p class="text-base sm:text-lg text-slate-600 mb-7 sm:mb-9 max-w-xl mx-auto lg:mx-0 leading-relaxed">
              Find answers to the most common questions about CivicDesk and how our platform helps resolve civic issues
              in your city.
            </p>
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center lg:justify-start gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto lg:mx-0">
              <router-link
                to="/citizen/submit"
                class="min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold transition-all duration-200 shadow-sm hover:shadow-md hover:shadow-blue-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
              >
                <span>Report Complaint</span>
                <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
              </router-link>
              <button
                type="button"
                class="min-h-[48px] inline-flex items-center justify-center bg-white hover:bg-slate-50 active:scale-[0.99] text-slate-700 hover:text-slate-900 border border-slate-200 hover:border-slate-300 px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40 focus-visible:ring-offset-2"
              >
                Contact Support
              </button>
            </div>
          </div>

          <div class="flex-1 w-full min-w-0">
            <div class="relative rounded-2xl p-2 bg-white border border-slate-200/80 shadow-[0_20px_50px_-20px_rgba(15,23,42,0.18)]">
              <div class="w-full aspect-[16/10] sm:aspect-[16/9] lg:aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img
                  src="../../assets/faqs.jpg"
                  alt="CivicDesk Help Center"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Search Section -->
      <section class="pt-10 sm:pt-14 pb-5 sm:pb-6 px-4 sm:px-6 lg:px-8">
        <div class="max-w-3xl mx-auto">
          <div class="relative group">
            <Search
              class="absolute left-4 sm:left-5 top-1/2 -translate-y-1/2 text-slate-400 group-focus-within:text-[#2563EB] w-5 h-5 pointer-events-none transition-colors"
              aria-hidden="true"
            />
            <input
              v-model="searchQuery"
              type="text"
              aria-label="Search your question"
              placeholder="Search your question..."
              class="w-full min-h-[54px] sm:min-h-[58px] pl-12 sm:pl-14 pr-5 py-3.5 bg-white rounded-2xl border border-slate-200/90 hover:border-slate-300 text-sm sm:text-base text-slate-900 placeholder:text-slate-400 shadow-[0_4px_20px_-8px_rgba(15,23,42,0.1)] focus:outline-none focus:ring-2 focus:ring-[#2563EB]/20 focus:border-[#2563EB] transition-all duration-200"
            />
          </div>
        </div>
      </section>

      <!-- Category Navigation -->
      <section class="px-4 sm:px-6 lg:px-8 pb-10 sm:pb-14">
        <div class="max-w-4xl mx-auto flex flex-wrap gap-2.5 sm:gap-3 justify-center">
          <button
            v-for="cat in categories"
            :key="cat.id"
            type="button"
            @click="scrollToSection(cat.id)"
            class="min-h-[42px] inline-flex items-center gap-2 px-4 sm:px-5 py-2.5 bg-white border border-slate-200/90 rounded-xl text-xs sm:text-sm font-semibold text-slate-700 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-[#2563EB]/50 hover:bg-blue-50/60 hover:text-[#2563EB] hover:-translate-y-0.5 active:translate-y-0 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          >
            <component :is="categoryIcon(cat.id)" class="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>{{ cat.name }}</span>
          </button>
        </div>
      </section>

      <!-- FAQ Content -->
      <section class="pb-16 sm:pb-24 px-4 sm:px-6 lg:px-8">
        <div class="max-w-4xl mx-auto space-y-10 sm:space-y-12">
          <div
            v-for="cat in filteredSections"
            :key="cat.id"
            :id="cat.id"
            class="scroll-mt-24 min-w-0"
          >
            <div class="flex items-center gap-3 mb-5 pb-3 border-b border-slate-200/80">
              <div class="w-10 h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                <component :is="categoryIcon(cat.id)" class="w-5 h-5" aria-hidden="true" />
              </div>
              <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight break-words min-w-0">
                {{ cat.name }}
              </h2>
            </div>

            <div class="space-y-3 sm:space-y-3.5">
              <div
                v-for="(faq, idx) in cat.questions"
                :key="faq.q"
                :class="[
                  'bg-white rounded-2xl border overflow-hidden transition-all duration-200 min-w-0',
                  faq.isOpen
                    ? 'border-blue-200/90 shadow-md shadow-slate-900/5 ring-1 ring-[#2563EB]/10'
                    : 'border-slate-200/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-slate-300 hover:shadow-sm'
                ]"
              >
                <button
                  type="button"
                  @click="toggleFaq(faq)"
                  :aria-expanded="faq.isOpen"
                  :aria-controls="`faq-answer-${cat.id}-${idx}`"
                  class="w-full min-h-[56px] px-5 py-4 sm:px-6 sm:py-5 text-left flex justify-between items-center gap-3 sm:gap-4 hover:bg-slate-50/70 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
                >
                  <span
                    :class="[
                      'text-sm sm:text-base font-bold leading-snug break-words min-w-0 transition-colors',
                      faq.isOpen ? 'text-[#1E40AF]' : 'text-slate-900'
                    ]"
                  >
                    {{ faq.q }}
                  </span>
                  <span
                    :class="[
                      'w-8 h-8 rounded-full flex items-center justify-center shrink-0 transition-all duration-200',
                      faq.isOpen
                        ? 'bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15'
                        : 'bg-slate-100/90 text-slate-500'
                    ]"
                  >
                    <ChevronDown
                      :class="[
                        'w-4 h-4 transition-transform duration-200',
                        faq.isOpen ? 'rotate-180' : ''
                      ]"
                      aria-hidden="true"
                    />
                  </span>
                </button>

                <div
                  :id="`faq-answer-${cat.id}-${idx}`"
                  role="region"
                  :aria-hidden="!faq.isOpen"
                  :class="['accordion-content', { 'is-open': faq.isOpen }]"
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
        </div>
      </section>

      <!-- Statistics -->
      <section class="py-14 sm:py-20 bg-white border-t border-slate-200/75 px-4 sm:px-6 lg:px-8">
        <div class="max-w-7xl mx-auto grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-5 lg:gap-6">
          <div
            v-for="stat in stats"
            :key="stat.label"
            class="group bg-[#F8FAFC] hover:bg-white p-4 sm:p-6 lg:p-7 rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 text-center flex flex-col items-center justify-center min-w-0"
          >
            <div class="w-10 h-10 sm:w-12 sm:h-12 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-3 sm:mb-4 shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
              <component :is="statIcon(stat.label)" class="w-5 h-5 sm:w-6 sm:h-6" aria-hidden="true" />
            </div>
            <p class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-[#2563EB] tracking-tight leading-none tabular-nums mb-1.5 sm:mb-2">
              {{ stat.val }}
            </p>
            <p class="text-xs sm:text-sm text-slate-600 font-semibold leading-snug break-words">
              {{ stat.label }}
            </p>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import {
  Search, ChevronDown, ArrowRight,
  HelpCircle, ClipboardList, Clock,
  Layers, Users, Sparkles
} from 'lucide-vue-next'

const searchQuery = ref('')

const categories = ref([
  {
    id: 'general', name: 'General', questions: [
      { q: 'What is CivicDesk?', a: 'CivicDesk is a digital platform bridging citizens and municipal authorities to resolve civic issues transparently.', isOpen: false },
      { q: 'Is CivicDesk free?', a: 'Yes, CivicDesk is completely free for all citizens to use.', isOpen: false }
    ]
  },
  {
    id: 'submission', name: 'Complaint Submission', questions: [
      { q: 'How do I submit a complaint?', a: 'Navigate to the dashboard and click "Report Complaint". Fill out the form and submit.', isOpen: false },
      { q: 'Can I upload photos?', a: 'Yes, uploading images is highly encouraged to help authorities assess the issue.', isOpen: false }
    ]
  },
  {
    id: 'tracking', name: 'Tracking', questions: [
      { q: 'How do I track my complaint?', a: 'Visit "My Complaints" in your dashboard to see real-time status updates.', isOpen: false }
    ]
  }
])

const stats = [
  { label: 'Total Questions', val: '30+' },
  { label: 'Categories', val: '9' },
  { label: 'User Roles', val: '3' },
  { label: 'Features', val: '9+' }
]

const categoryIcon = (id) => {
  switch (id) {
    case 'general': return HelpCircle
    case 'submission': return ClipboardList
    case 'tracking': return Clock
    default: return HelpCircle
  }
}

const statIcon = (label) => {
  switch (label) {
    case 'Total Questions': return HelpCircle
    case 'Categories': return Layers
    case 'User Roles': return Users
    case 'Features': return Sparkles
    default: return HelpCircle
  }
}

const toggleFaq = (faq) => {
  faq.isOpen = !faq.isOpen
}

const scrollToSection = (id) => {
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' })
}

const filteredSections = computed(() => {
  if (!searchQuery.value) return categories.value
  return categories.value.map(cat => ({
    ...cat,
    questions: cat.questions.filter(q =>
      q.q.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      q.a.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  })).filter(cat => cat.questions.length > 0)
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