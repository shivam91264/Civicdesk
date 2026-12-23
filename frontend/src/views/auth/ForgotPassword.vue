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

    <!-- Main Content (Added pt-24 to prevent overlap with the fixed Navbar) -->
    <main class="relative z-10 flex-1 flex flex-col lg:flex-row items-stretch lg:items-center max-w-7xl w-full mx-auto pt-24 sm:pt-28 pb-10 sm:pb-14 px-3.5 sm:px-6 lg:px-8 gap-8 lg:gap-10 xl:gap-16 animate-fade-in">
      <!-- Left Side (Illustration & Branding) -->
      <section class="hidden lg:flex lg:w-[46%] xl:w-5/12 flex-col justify-center py-6 min-w-0">
        <div class="max-w-md w-full">
          <div class="mb-7">
            <h1 class="text-4xl xl:text-[42px] font-extrabold text-slate-900 mb-3 tracking-tight leading-tight">
              CivicDesk
            </h1>
            <h2 class="text-lg xl:text-xl text-[#2563EB] font-semibold mb-3.5 tracking-tight">
              Recover Your Account
            </h2>
            <p class="text-slate-600 leading-relaxed text-[15px]">
              If you've forgotten your password, don't worry. Enter your registered email address and we'll help you
              reset your password securely.
            </p>
          </div>

          <!-- Feature Cards -->
          <div class="grid grid-cols-1 gap-2.5 mb-8">
            <div class="flex items-center gap-3.5 p-3 bg-white/85 backdrop-blur-sm border border-slate-200/80 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-blue-300/80 hover:bg-white transition-all group">
              <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform">
                <Check class="w-4 h-4" aria-hidden="true" />
              </div>
              <span class="font-semibold text-sm text-slate-700 leading-snug">Secure Password Recovery</span>
            </div>
            <div class="flex items-center gap-3.5 p-3 bg-white/85 backdrop-blur-sm border border-slate-200/80 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-blue-300/80 hover:bg-white transition-all group">
              <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform">
                <Check class="w-4 h-4" aria-hidden="true" />
              </div>
              <span class="font-semibold text-sm text-slate-700 leading-snug">Protected User Accounts</span>
            </div>
            <div class="flex items-center gap-3.5 p-3 bg-white/85 backdrop-blur-sm border border-slate-200/80 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-blue-300/80 hover:bg-white transition-all group">
              <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform">
                <Check class="w-4 h-4" aria-hidden="true" />
              </div>
              <span class="font-semibold text-sm text-slate-700 leading-snug">Fast Recovery Process</span>
            </div>
            <div class="flex items-center gap-3.5 p-3 bg-white/85 backdrop-blur-sm border border-slate-200/80 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-blue-300/80 hover:bg-white transition-all group">
              <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform">
                <Check class="w-4 h-4" aria-hidden="true" />
              </div>
              <span class="font-semibold text-sm text-slate-700 leading-snug">Trusted Public Service Platform</span>
            </div>
          </div>

          <!-- Illustration Placeholder -->
          <div class="relative w-full h-56 bg-gradient-to-br from-slate-100 via-blue-50/40 to-slate-100 rounded-2xl border-2 border-dashed border-slate-300/90 flex flex-col items-center justify-center text-slate-500 gap-3.5 overflow-hidden px-6 text-center">
            <div class="absolute inset-0 illustration-pattern opacity-45 pointer-events-none" aria-hidden="true"></div>
            <div class="relative z-10 w-14 h-14 rounded-2xl bg-white shadow-sm ring-1 ring-inset ring-slate-200/90 flex items-center justify-center text-[#2563EB]">
              <LockKeyhole class="w-7 h-7" aria-hidden="true" />
            </div>
            <span class="relative z-10 text-sm font-medium text-slate-500">[ Secure Account Recovery Illustration ]</span>
          </div>
        </div>
      </section>

      <!-- Right Side (Recovery Form / Success State) -->
      <section class="w-full lg:w-[54%] xl:w-7/12 flex items-center justify-center my-auto lg:my-0 min-w-0">
        <div class="w-full max-w-[460px] bg-white rounded-2xl shadow-[0_12px_40px_-16px_rgba(15,23,42,0.12),0_2px_6px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden transition-shadow duration-300 hover:shadow-[0_18px_48px_-16px_rgba(15,23,42,0.16),0_4px_10px_rgba(15,23,42,0.05)]">
          <!-- Top Accent Bar -->
          <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>

          <div class="p-5 sm:p-8 lg:p-9">
            <Transition name="step" mode="out-in">
              <!-- Recovery Form (Step 1) -->
              <div v-if="!isSuccess" key="step-email">
                <div class="mb-6 sm:mb-7">
                  <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-4">
                    <Mail class="w-5 h-5" aria-hidden="true" />
                  </div>
                  <h3 class="text-2xl font-bold text-slate-900 tracking-tight leading-tight mb-2">
                    Forgot Password
                  </h3>
                  <p class="text-slate-500 text-sm leading-relaxed">
                    Enter your registered email address to receive a one-time password (OTP).
                  </p>
                </div>

                <!-- Global error -->
                <div
                  v-if="globalError"
                  role="alert"
                  class="mb-5 p-3.5 bg-red-50/90 border border-red-200/80 rounded-xl text-red-700 text-sm flex items-start gap-2.5"
                >
                  <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
                  <span class="font-medium leading-snug break-words">{{ globalError }}</span>
                </div>

                <form @submit.prevent="handleSubmit" novalidate class="space-y-5">
                  <div>
                    <label for="email" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                      Registered Email Address
                    </label>
                    <div class="relative">
                      <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                        <Mail class="w-[18px] h-[18px]" :class="emailError ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                      </div>
                      <input
                        id="email"
                        v-model="email"
                        type="email"
                        autocomplete="email"
                        :disabled="isLoading"
                        :aria-invalid="Boolean(emailError)"
                        :aria-describedby="emailError ? 'email-error' : undefined"
                        :class="[
                          'w-full pl-11 pr-4 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
                          emailError
                            ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                            : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white',
                          isLoading ? 'opacity-70 cursor-not-allowed' : ''
                        ]"
                        placeholder="name@example.com"
                      />
                    </div>
                    <span
                      v-if="emailError"
                      id="email-error"
                      role="alert"
                      class="text-red-600 text-xs font-medium mt-1.5 flex items-center gap-1.5"
                    >
                      <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                      <span>{{ emailError }}</span>
                    </span>
                  </div>

                  <div class="space-y-3 pt-2">
                    <button
                      type="submit"
                      :disabled="isLoading"
                      class="w-full min-h-[44px] bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed shadow-sm hover:shadow focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                    >
                      <Loader2 v-if="isLoading" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                      <span>{{ isLoading ? 'Sending...' : 'Send OTP' }}</span>
                    </button>

                    <a
                      href="/login"
                      class="w-full min-h-[44px] flex items-center justify-center gap-2 bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                    >
                      <ArrowLeft class="w-4 h-4 shrink-0 text-slate-500" aria-hidden="true" />
                      <span>Back to Login</span>
                    </a>
                  </div>
                </form>
              </div>

              <!-- Final Success State -->
              <div v-else-if="resetSuccess" key="step-success" class="text-center py-6 sm:py-8 flex flex-col items-center">
                <div class="w-16 h-16 bg-emerald-50 ring-1 ring-inset ring-emerald-600/20 rounded-2xl flex items-center justify-center mb-5 shadow-sm">
                  <CheckCircle2 class="w-8 h-8 text-[#22C55E]" aria-hidden="true" />
                </div>
                <h3 class="text-2xl font-bold text-slate-900 tracking-tight mb-2.5">Password Reset!</h3>
                <p class="text-slate-600 text-sm leading-relaxed max-w-xs">
                  Your password has been updated. Redirecting to login...
                </p>
              </div>

              <!-- Step 2: OTP + New Password -->
              <div v-else key="step-otp">
                <div class="mb-6">
                  <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-4">
                    <KeyRound class="w-5 h-5" aria-hidden="true" />
                  </div>
                  <h3 class="text-2xl font-bold text-slate-900 tracking-tight leading-tight mb-2">
                    Enter OTP
                  </h3>
                  <p class="text-slate-500 text-sm leading-relaxed break-words">
                    An OTP was sent to <strong class="font-semibold text-slate-800 break-all">{{ email }}</strong>. Enter it below along with your new password.
                  </p>
                </div>

                <form @submit.prevent="handleReset" class="space-y-4" novalidate>
                  <!-- OTP field -->
                  <div>
                    <label for="otp" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                      OTP
                    </label>
                    <div class="relative">
                      <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                        <KeyRound class="w-[18px] h-[18px]" :class="otpError ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                      </div>
                      <input
                        id="otp"
                        v-model="otp"
                        type="text"
                        inputmode="numeric"
                        autocomplete="one-time-code"
                        maxlength="6"
                        placeholder="6-digit OTP"
                        :aria-invalid="Boolean(otpError)"
                        :aria-describedby="otpError ? 'otp-error' : undefined"
                        :class="[
                          'w-full pl-11 pr-11 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-900 font-semibold font-mono tracking-[0.25em] sm:tracking-[0.35em] text-center placeholder:font-sans placeholder:font-normal placeholder:tracking-normal placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
                          otpError
                            ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                            : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white'
                        ]"
                      />
                    </div>
                    <span
                      v-if="otpError"
                      id="otp-error"
                      role="alert"
                      class="text-red-600 text-xs font-medium mt-1.5 flex items-center gap-1.5"
                    >
                      <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                      <span class="break-words">{{ otpError }}</span>
                    </span>
                  </div>

                  <!-- New password -->
                  <div>
                    <label for="new-password" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                      New Password
                    </label>
                    <div class="relative">
                      <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                        <Lock class="w-[18px] h-[18px]" :class="passwordError ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                      </div>
                      <input
                        id="new-password"
                        v-model="newPassword"
                        type="password"
                        autocomplete="new-password"
                        placeholder="Min. 8 characters"
                        :aria-invalid="Boolean(passwordError)"
                        :aria-describedby="passwordError ? 'password-error' : undefined"
                        :class="[
                          'w-full pl-11 pr-4 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
                          passwordError
                            ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                            : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white'
                        ]"
                      />
                    </div>
                  </div>

                  <!-- Confirm password -->
                  <div>
                    <label for="confirm-password" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                      Confirm New Password
                    </label>
                    <div class="relative">
                      <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                        <ShieldCheck class="w-[18px] h-[18px]" :class="passwordError ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                      </div>
                      <input
                        id="confirm-password"
                        v-model="confirmPassword"
                        type="password"
                        autocomplete="new-password"
                        placeholder="Repeat new password"
                        :aria-invalid="Boolean(passwordError)"
                        :aria-describedby="passwordError ? 'password-error' : undefined"
                        :class="[
                          'w-full pl-11 pr-4 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
                          passwordError
                            ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                            : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white'
                        ]"
                      />
                    </div>
                    <span
                      v-if="passwordError"
                      id="password-error"
                      role="alert"
                      class="text-red-600 text-xs font-medium mt-1.5 flex items-center gap-1.5"
                    >
                      <AlertTriangle class="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                      <span class="break-words">{{ passwordError }}</span>
                    </span>
                  </div>

                  <div class="space-y-3 pt-2">
                    <button
                      type="submit"
                      :disabled="isResetting"
                      class="w-full min-h-[44px] bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed shadow-sm hover:shadow focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                    >
                      <Loader2 v-if="isResetting" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                      <span>{{ isResetting ? 'Resetting...' : 'Reset Password' }}</span>
                    </button>

                    <button
                      type="button"
                      @click="isSuccess = false; globalError = ''"
                      class="w-full min-h-[44px] flex items-center justify-center gap-2 bg-white border border-slate-200 text-slate-700 hover:bg-slate-50 hover:border-slate-300 hover:text-slate-900 text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40"
                    >
                      <ArrowLeft class="w-4 h-4 shrink-0 text-slate-500" aria-hidden="true" />
                      <span>Use different email</span>
                    </button>
                  </div>
                </form>
              </div>
            </Transition>
          </div>
        </div>
      </section>
    </main>

    <!-- Reusable Footer -->
    <Footer />
  </div>
</template>

<script setup>
import { ref, onBeforeUnmount } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import Navbar from '../../components/Navbar.vue' // Adjust path based on your folder structure
import Footer from '../../components/Footer.vue' // Adjust path based on your folder structure
import {
  Check, LockKeyhole, Mail, KeyRound, Lock, ShieldCheck,
  ArrowLeft, Loader2, CheckCircle2, AlertTriangle
} from 'lucide-vue-next'

// State
const router = useRouter()
let redirectTimer = null

// ── Step 1: Email ─────────────────────────────────────────────────────────
const email = ref('')
const emailError = ref('')
const isLoading = ref(false)
const isSuccess = ref(false)   // controls step 1 → step 2 transition
const globalError = ref('')

// ── Step 2: OTP + new password ────────────────────────────────────────────
const otp = ref('')
const newPassword = ref('')
const confirmPassword = ref('')
const otpError = ref('')
const passwordError = ref('')
const isResetting = ref(false)
const resetSuccess = ref(false)

// ── Validation helpers ────────────────────────────────────────────────────
const validateEmail = () => {
  emailError.value = ''
  if (!email.value.trim()) {
    emailError.value = 'Email address is required'
    return false
  }
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(email.value)) {
    emailError.value = 'Please enter a valid email address'
    return false
  }
  return true
}

// ── Step 1: Request OTP ───────────────────────────────────────────────────
const handleSubmit = async () => {
  if (!validateEmail()) return

  isLoading.value = true
  globalError.value = ''

  try {
    const response = await axios.post('http://127.0.0.1:5000/api/forgot-password', {
      email: email.value.trim().toLowerCase()
    })

    if (response.data.success) {
      isSuccess.value = true   // move to step 2

      // Dev only: auto-fill OTP from response so testers don't need email
      if (response.data.dev_otp) {
        otp.value = response.data.dev_otp
      }
    }
  } catch (err) {
    if (err.response && err.response.data && err.response.data.message) {
      globalError.value = err.response.data.message
    } else {
      globalError.value = 'Something went wrong. Please try again.'
    }
  } finally {
    isLoading.value = false
  }
}

// ── Step 2: Verify OTP and reset password ────────────────────────────────
const handleReset = async () => {
  otpError.value = ''
  passwordError.value = ''

  if (!otp.value.trim()) {
    otpError.value = 'OTP is required'
    return
  }
  if (newPassword.value.length < 8) {
    passwordError.value = 'Password must be at least 8 characters'
    return
  }
  if (newPassword.value !== confirmPassword.value) {
    passwordError.value = 'Passwords do not match'
    return
  }

  isResetting.value = true

  try {
    const response = await axios.post('http://127.0.0.1:5000/api/reset-password', {
      email: email.value.trim().toLowerCase(),
      otp: otp.value.trim(),
      newPassword: newPassword.value
    })

    if (response.data.success) {
      resetSuccess.value = true
      redirectTimer = setTimeout(() => router.push('/login'), 2000)
    }
  } catch (err) {
    if (err.response && err.response.data && err.response.data.message) {
      otpError.value = err.response.data.message
    } else {
      otpError.value = 'Something went wrong. Please try again.'
    }
  } finally {
    isResetting.value = false
  }
}

onBeforeUnmount(() => {
  if (redirectTimer) clearTimeout(redirectTimer)
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Subtle Ambient Grid Patterns */
.auth-bg-pattern {
  background-image: radial-gradient(rgba(148, 163, 184, 0.28) 1px, transparent 1px);
  background-size: 24px 24px;
}

.illustration-pattern {
  background-image: radial-gradient(rgba(37, 99, 235, 0.22) 1px, transparent 1px);
  background-size: 16px 16px;
}

/* Entry Animation */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
}

/* Step Transition */
.step-enter-active,
.step-leave-active {
  transition: opacity 0.18s ease, transform 0.2s cubic-bezier(0.16, 1, 0.3, 1);
}
.step-enter-from {
  opacity: 0;
  transform: translateY(6px);
}
.step-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}
</style>