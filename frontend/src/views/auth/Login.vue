<template>
  <div class="min-h-screen flex flex-col bg-[#F8FAFC] font-sans text-slate-800 relative overflow-x-clip">
    <!-- Ambient Background Accents -->
    <div class="pointer-events-none fixed inset-0 overflow-hidden z-0" aria-hidden="true">
      <div class="absolute inset-0 auth-bg-pattern opacity-60"></div>
      <div class="absolute -top-24 -left-24 w-96 h-96 rounded-full bg-blue-400/10 blur-3xl"></div>
      <div class="absolute bottom-0 right-0 w-[28rem] h-[28rem] rounded-full bg-indigo-400/10 blur-3xl"></div>
    </div>

    <!-- Reusable Navbar -->
    <Navbar />

    <!-- Main Content -->
    <main class="relative z-10 flex-1 flex flex-col lg:flex-row items-stretch lg:items-center max-w-7xl w-full mx-auto pt-24 sm:pt-28 pb-10 sm:pb-14 px-3.5 sm:px-6 lg:px-8 gap-8 lg:gap-10 xl:gap-16 animate-fade-in">
      <!-- Left Side (Branding & Features) -->
      <section class="hidden lg:flex lg:w-[46%] xl:w-5/12 flex-col justify-center py-6 min-w-0">
        <div class="max-w-lg w-full">
          <div class="mb-8">
            <h1 class="text-4xl xl:text-[42px] font-extrabold text-slate-900 mb-3 tracking-tight leading-tight">
              CivicDesk
            </h1>
            <h2 class="text-lg xl:text-xl text-[#2563EB] font-semibold mb-3.5 tracking-tight">
              A Civic Complaint Management Platform
            </h2>
            <p class="text-slate-600 leading-relaxed text-[15px] xl:text-base">
              Report civic issues, track complaint progress, and stay connected with your local authorities through one
              secure platform.
            </p>
          </div>

          <!-- Feature Cards -->
          <div class="grid grid-cols-1 gap-3">
            <div
              v-for="feature in features"
              :key="feature"
              class="flex items-center gap-3.5 text-slate-700 bg-white/85 backdrop-blur-sm px-4 py-3.5 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] border border-slate-200/80 hover:border-emerald-300/80 hover:bg-white hover:shadow-sm transition-all group"
            >
              <div class="w-8 h-8 rounded-lg bg-emerald-50 text-[#22C55E] ring-1 ring-inset ring-emerald-600/20 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform">
                <Check class="w-4 h-4" aria-hidden="true" />
              </div>
              <span class="font-semibold text-sm text-slate-700 leading-snug">{{ feature }}</span>
            </div>
          </div>
        </div>
      </section>

      <!-- Right Side (Login Form) -->
      <section class="w-full lg:w-[54%] xl:w-7/12 flex items-center justify-center my-auto lg:my-0 min-w-0">
        <div class="w-full max-w-[460px] bg-white rounded-2xl shadow-[0_12px_40px_-16px_rgba(15,23,42,0.12),0_2px_6px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden transition-shadow duration-300 hover:shadow-[0_18px_48px_-16px_rgba(15,23,42,0.16),0_4px_10px_rgba(15,23,42,0.05)]">
          <!-- Top Accent Bar -->
          <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>

          <div class="p-5 sm:p-8 lg:p-9">
            <div class="mb-6 sm:mb-7 text-center lg:text-left">
              <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-4 mx-auto lg:mx-0">
                <LogIn class="w-5 h-5" aria-hidden="true" />
              </div>
              <h3 class="text-2xl font-bold text-slate-900 tracking-tight leading-tight mb-2">Welcome Back</h3>
              <p class="text-slate-500 text-sm leading-relaxed">Login to continue using CivicDesk.</p>
            </div>

            <!-- Global Error Alert from API -->
            <div
              v-if="globalError"
              role="alert"
              class="mb-5 p-3.5 bg-red-50/90 border border-red-200/80 rounded-xl text-red-700 text-sm flex items-start gap-2.5"
            >
              <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
              <p class="font-medium leading-snug break-words">{{ globalError }}</p>
            </div>

            <form @submit.prevent="handleLogin" class="space-y-4 sm:space-y-5" novalidate>
              <!-- Email Field -->
              <div>
                <label for="email" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Email Address
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <Mail class="w-[18px] h-[18px]" :class="errors.email ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="email"
                    v-model="form.email"
                    type="email"
                    autocomplete="email"
                    :aria-invalid="Boolean(errors.email)"
                    :aria-describedby="errors.email ? 'login-email-error' : undefined"
                    :class="[
                      'w-full pl-11 pr-4 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
                      errors.email
                        ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                        : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white'
                    ]"
                    placeholder="Enter your email"
                    aria-label="Email Address"
                  />
                </div>
                <span
                  v-if="errors.email"
                  id="login-email-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-center gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                  <span class="break-words">{{ errors.email }}</span>
                </span>
              </div>

              <!-- Password Field -->
              <div>
                <label for="password" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Password
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <Lock class="w-[18px] h-[18px]" :class="errors.password ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="password"
                    v-model="form.password"
                    :type="showPassword ? 'text' : 'password'"
                    autocomplete="current-password"
                    :aria-invalid="Boolean(errors.password)"
                    :aria-describedby="errors.password ? 'login-password-error' : undefined"
                    :class="[
                      'w-full pl-11 pr-12 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
                      errors.password
                        ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                        : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white'
                    ]"
                    placeholder="Enter your password"
                    aria-label="Password"
                  />
                  <button
                    type="button"
                    @click="showPassword = !showPassword"
                    :aria-pressed="showPassword"
                    class="absolute inset-y-0 right-1 my-auto w-10 h-10 flex items-center justify-center rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-200/50 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                    aria-label="Toggle password visibility"
                  >
                    <EyeOff v-if="showPassword" class="w-[18px] h-[18px]" aria-hidden="true" />
                    <Eye v-else class="w-[18px] h-[18px]" aria-hidden="true" />
                  </button>
                </div>
                <span
                  v-if="errors.password"
                  id="login-password-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-center gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                  <span class="break-words">{{ errors.password }}</span>
                </span>
              </div>

              <!-- Options Row -->
              <div class="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 pt-0.5">
                <label class="flex items-center gap-2 cursor-pointer group select-none min-h-[32px]">
                  <input
                    v-model="form.rememberMe"
                    type="checkbox"
                    class="w-4 h-4 rounded border-slate-300 text-[#2563EB] accent-[#2563EB] focus:ring-2 focus:ring-[#2563EB]/30 focus:ring-offset-1 transition-colors cursor-pointer"
                  />
                  <span class="text-sm font-medium text-slate-600 group-hover:text-slate-900 transition-colors">Remember me</span>
                </label>
                <router-link
                  to="/forgot-password"
                  class="text-sm font-semibold text-[#2563EB] hover:text-[#1E40AF] hover:underline whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-0.5 py-0.5"
                >
                  Forgot Password?
                </router-link>
              </div>

              <!-- Submit Button -->
              <div class="pt-1">
                <button
                  type="submit"
                  :disabled="isLoading"
                  class="w-full min-h-[44px] bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed shadow-sm hover:shadow focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                >
                  <Loader2 v-if="isLoading" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                  <span>{{ isLoading ? 'Signing in...' : 'Login' }}</span>
                </button>
              </div>
            </form>

            <!-- Divider -->
            <div class="my-6 flex items-center" role="separator" aria-hidden="true">
              <div class="flex-1 border-t border-slate-200/90"></div>
              <span class="px-3.5 text-[11px] font-semibold text-slate-400 uppercase tracking-widest">OR</span>
              <div class="flex-1 border-t border-slate-200/90"></div>
            </div>

            <!-- Register Link -->
            <div class="text-center">
              <p class="text-sm text-slate-600 mb-3.5">Don't have an account?</p>
              <router-link
                to="/register"
                class="w-full min-h-[44px] flex items-center justify-center gap-2 bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
              >
                <UserPlus class="w-4 h-4 text-slate-500 shrink-0" aria-hidden="true" />
                <span>Register</span>
              </router-link>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- Reusable Footer -->
    <Footer />
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import Navbar from '../../components/Navbar.vue' // Adjust path based on your folder structure
import Footer from '../../components/Footer.vue' // Adjust path based on your folder structure
import {
  Mail, Lock, Eye, EyeOff, Loader2, Check,
  LogIn, UserPlus, AlertTriangle
} from 'lucide-vue-next'

const router = useRouter()

const features = [
  'Report Complaints',
  'Track Complaint Status',
  'Real-time Updates',
  'Faster Resolution'
]

const form = reactive({
  email: '',
  password: '',
  rememberMe: false
})

const errors = reactive({
  email: '',
  password: ''
})

const showPassword = ref(false)
const isLoading = ref(false)
const globalError = ref('')

const validateForm = () => {
  let isValid = true

  errors.email = ''
  errors.password = ''
  globalError.value = ''

  if (!form.email) {
    errors.email = 'Email address is required'
    isValid = false
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
    errors.email = 'Please enter a valid email address'
    isValid = false
  }

  if (!form.password) {
    errors.password = 'Password is required'
    isValid = false
  }

  return isValid
}

const handleLogin = async () => {
  if (!validateForm()) return

  isLoading.value = true
  globalError.value = ''

  try {
    // Replace the URL with your Flask API's local development URL
    const response = await axios.post('http://127.0.0.1:5000/api/login', {
      email: form.email,
      password: form.password
    })

    if (response.data.success) {
      const { access_token, refresh_token, user } = response.data

      localStorage.setItem('token', access_token)
      localStorage.setItem('refresh_token', refresh_token)
      localStorage.setItem('user', JSON.stringify(user))

      // Direct users to their specific dashboard based on their role
      switch (user.role.toLowerCase()) {
        case 'administrator':
        case 'admin':
          router.push('/admin/dashboard')
          break
        case 'officer':
          router.push('/officer/dashboard')
          break
        case 'worker':
          router.push('/worker/dashboard')
          break
        case 'citizen':
        default:
          router.push('/citizen/dashboard')
          break
      }
    }
  } catch (error) {
    // Catch API errors (400, 401, 403) and display the backend message
    if (error.response && error.response.data && error.response.data.message) {
      globalError.value = error.response.data.message
    } else {
      globalError.value = 'An unexpected error occurred. Please try again later.'
    }
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Subtle Ambient Grid Pattern */
.auth-bg-pattern {
  background-image: radial-gradient(rgba(148, 163, 184, 0.28) 1px, transparent 1px);
  background-size: 24px 24px;
}

/* Entry Animation */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}
</style>