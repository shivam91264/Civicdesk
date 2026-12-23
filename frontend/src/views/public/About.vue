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
            <h1 class="text-3xl sm:text-4xl lg:text-[50px] font-extrabold text-slate-900 tracking-[-0.025em] leading-[1.12] mb-5 sm:mb-6 break-words">
              Building Better Communities Through Smart Civic Services
            </h1>
            <p class="text-base sm:text-lg text-slate-600 mb-7 sm:mb-9 leading-relaxed max-w-2xl mx-auto lg:mx-0">
              CivicDesk is a centralized platform that simplifies civic complaint reporting, improves transparency, and
              helps local authorities resolve public issues more efficiently.
            </p>
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center lg:justify-start gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto lg:mx-0">
              <button
                type="button"
                class="min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold transition-all duration-200 shadow-sm hover:shadow-md hover:shadow-blue-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
              >
                <span>Learn More</span>
                <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
              </button>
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
                  src="../../assets/about.jpg"
                  alt="About CivicDesk"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Section 1: About -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="text-center mb-8 sm:mb-10">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
            About CivicDesk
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
              CivicDesk is a Software Engineering group project designed to bridge the gap between citizens and municipal
              authorities.
              Inspired by real-world interviews with local residents, we identified a critical disconnect in how public
              infrastructure
              complaints were handled. Our platform provides a single source of truth—a centralized dashboard where
              citizens can submit
              issues, track their progress in real-time, and ensure accountability through a transparent, documented
              resolution process.
            </p>
          </div>
        </div>
      </section>

      <!-- Section 2: Problems -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 bg-white border-y border-slate-200/75">
        <div class="max-w-7xl mx-auto">
          <div class="text-center mb-10 sm:mb-12">
            <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
              The Problem
            </h2>
            <div
              class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
              aria-hidden="true"
            ></div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 sm:gap-6">
            <article
              v-for="prob in problems"
              :key="prob.title"
              class="group p-6 bg-[#F8FAFC] hover:bg-white rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 flex flex-col min-w-0"
            >
              <div class="w-12 h-12 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-5 shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
                <component :is="prob.icon" class="w-6 h-6" aria-hidden="true" />
              </div>
              <h3 class="text-base sm:text-lg font-bold text-slate-900 tracking-tight mb-2 break-words">
                {{ prob.title }}
              </h3>
              <p class="text-sm text-slate-600 leading-relaxed break-words">
                {{ prob.desc }}
              </p>
            </article>
          </div>
        </div>
      </section>

      <!-- Section 3: Our Users -->
      <section class="py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="text-center mb-10 sm:mb-12">
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-slate-900 tracking-tight">
            Who Uses CivicDesk?
          </h2>
          <div
            class="w-14 h-1 rounded-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] mx-auto mt-3.5"
            aria-hidden="true"
          ></div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 sm:gap-6 lg:gap-8">
          <article
            v-for="user in users"
            :key="user.role"
            class="group bg-white p-7 sm:p-8 rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 text-center flex flex-col items-center min-w-0"
          >
            <div class="w-16 h-16 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 rounded-2xl flex items-center justify-center mb-6 shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] group-hover:scale-105 transition-all duration-200">
              <component :is="user.icon" class="w-8 h-8" aria-hidden="true" />
            </div>
            <h3 class="text-lg sm:text-xl font-bold text-slate-900 tracking-tight mb-2.5 break-words">
              {{ user.role }}
            </h3>
            <p class="text-sm sm:text-[15px] text-slate-600 leading-relaxed max-w-xs break-words">
              {{ user.desc }}
            </p>
          </article>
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
          <h2 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold tracking-tight leading-tight mb-4 break-words">
            Together We Can Build Better Cities.
          </h2>
          <p class="text-sm sm:text-base lg:text-lg text-slate-300 mb-8 sm:mb-9 max-w-xl mx-auto leading-relaxed">
            CivicDesk empowers citizens and authorities to work together for cleaner, safer, and smarter communities.
          </p>
          <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto">
            <router-link
              to="/register"
              class="min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1D4ED8] active:scale-[0.99] text-white px-8 py-3 rounded-xl text-sm sm:text-base font-semibold shadow-lg shadow-blue-950/40 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-400 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              <span>Register</span>
              <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
            </router-link>
            <router-link
              to="/contact"
              class="min-h-[48px] inline-flex items-center justify-center bg-white/5 hover:bg-white/10 active:scale-[0.99] border border-slate-600/90 hover:border-slate-400 text-white px-8 py-3 rounded-xl text-sm sm:text-base font-semibold backdrop-blur-sm transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              Contact Us
            </router-link>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script setup>
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import {
  Building, Shield, Users, Clock,
  AlertTriangle, User, ArrowRight
} from 'lucide-vue-next'

const problems = [
  { title: 'No Reporting Process', desc: 'Citizens are confused about where to file complaints.', icon: Building },
  { title: 'No Transparency', desc: 'Lack of updates leads to mistrust in the system.', icon: Shield },
  { title: 'Delayed Resolution', desc: 'Issues remain unresolved for weeks.', icon: Clock },
  { title: 'Information Gap', desc: 'Departments are siloed, leading to miscommunication.', icon: AlertTriangle }
]

const users = [
  { role: 'Citizen', desc: 'Reports civic issues and tracks complaint status in real-time.', icon: User },
  { role: 'Civic Officer', desc: 'Reviews incoming complaints, verifies issues, and assigns tasks.', icon: Shield },
  { role: 'Field Worker', desc: 'Receives work orders, performs repairs, and marks tasks as complete.', icon: Users }
]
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

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>