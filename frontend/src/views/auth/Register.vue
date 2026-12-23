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
    <main class="relative z-10 flex-1 flex flex-col lg:flex-row items-stretch lg:items-center max-w-7xl w-full mx-auto pt-24 sm:pt-28 pb-10 sm:pb-14 px-3.5 sm:px-6 lg:px-8 gap-8 lg:gap-10 xl:gap-14 animate-fade-in">
      <!-- Left Side (Illustration & Branding) -->
      <section class="hidden lg:flex lg:w-[42%] xl:w-5/12 flex-col justify-center py-6 min-w-0">
        <div class="max-w-md w-full">
          <div class="mb-7">
            <h1 class="text-4xl xl:text-[42px] font-extrabold text-slate-900 mb-3 tracking-tight leading-tight">
              CivicDesk
            </h1>
            <h2 class="text-lg xl:text-xl text-[#2563EB] font-semibold mb-3.5 tracking-tight">
              Create Your Account
            </h2>
            <p class="text-slate-600 leading-relaxed text-[15px]">
              Join CivicDesk to report civic issues, monitor complaint progress, receive updates, and help improve your
              community.
            </p>
          </div>

          <!-- Feature Cards -->
          <div class="grid grid-cols-1 gap-2.5 mb-8">
            <div
              v-for="feature in features"
              :key="feature"
              class="flex items-center gap-3.5 p-3 bg-white/85 backdrop-blur-sm border border-slate-200/80 rounded-xl shadow-[0_1px_2px_rgba(15,23,42,0.03)] hover:border-blue-300/80 hover:bg-white transition-all group"
            >
              <div class="w-8 h-8 rounded-lg bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform">
                <Check class="w-4 h-4" aria-hidden="true" />
              </div>
              <span class="font-semibold text-sm text-slate-700 leading-snug">{{ feature }}</span>
            </div>
          </div>

          <!-- Illustration -->
          <div class="relative w-full h-56 xl:h-60 rounded-2xl overflow-hidden shadow-md border border-slate-200/80 ring-1 ring-slate-900/5 bg-slate-100 group">
            <img
              src="../../assets/register.jpg"
              alt="CivicDesk Registration"
              class="w-full h-full object-cover group-hover:scale-[1.03] transition-transform duration-500"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-slate-900/20 via-transparent to-transparent pointer-events-none" aria-hidden="true"></div>
          </div>
        </div>
      </section>

      <!-- Right Side (Registration Form) -->
      <section class="w-full lg:w-[58%] xl:w-7/12 flex items-center justify-center my-auto lg:my-0 min-w-0">
        <div class="w-full max-w-2xl bg-white rounded-2xl shadow-[0_12px_40px_-16px_rgba(15,23,42,0.12),0_2px_6px_rgba(15,23,42,0.04)] border border-slate-200/80 overflow-hidden transition-shadow duration-300 hover:shadow-[0_18px_48px_-16px_rgba(15,23,42,0.16),0_4px_10px_rgba(15,23,42,0.05)]">
          <!-- Top Accent Bar -->
          <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>

          <div class="p-5 sm:p-8 lg:p-9">
            <div class="mb-6 sm:mb-7">
              <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center mb-4">
                <UserPlus class="w-5 h-5" aria-hidden="true" />
              </div>
              <h3 class="text-2xl font-bold text-slate-900 tracking-tight leading-tight mb-1.5">Create Account</h3>
              <p class="text-slate-500 text-sm leading-relaxed">Register to access CivicDesk services.</p>
            </div>

            <!-- Global error banner -->
            <div
              v-if="globalError"
              role="alert"
              class="mb-5 p-3.5 bg-red-50/90 border border-red-200/80 rounded-xl text-red-700 text-sm flex items-start gap-2.5"
            >
              <AlertTriangle class="w-4 h-4 text-red-600 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="font-medium leading-snug break-words">{{ globalError }}</span>
            </div>

            <!-- Global success banner -->
            <div
              v-if="globalSuccess"
              role="status"
              aria-live="polite"
              class="mb-5 p-3.5 bg-emerald-50/90 border border-emerald-200/80 rounded-xl text-emerald-700 text-sm flex items-start gap-2.5"
            >
              <CheckCircle2 class="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" aria-hidden="true" />
              <span class="font-medium leading-snug break-words">{{ globalSuccess }}</span>
            </div>

            <form @submit.prevent="handleRegister" class="grid grid-cols-1 sm:grid-cols-2 gap-x-4 sm:gap-x-5 gap-y-4 sm:gap-y-5" novalidate>
              <!-- Full Name -->
              <div class="sm:col-span-2 min-w-0">
                <label for="fullName" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Full Name
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <User class="w-[18px] h-[18px]" :class="errors.fullName ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="fullName"
                    v-model="form.fullName"
                    type="text"
                    autocomplete="name"
                    :aria-invalid="Boolean(errors.fullName)"
                    :aria-describedby="errors.fullName ? 'fullName-error' : undefined"
                    :class="inputClasses(errors.fullName)"
                    placeholder="John Doe"
                  />
                </div>
                <span
                  v-if="errors.fullName"
                  id="fullName-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.fullName }}</span>
                </span>
              </div>

              <!-- Email Address -->
              <div class="sm:col-span-2 min-w-0">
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
                    :aria-describedby="errors.email ? 'email-error' : undefined"
                    :class="inputClasses(errors.email)"
                    placeholder="john@example.com"
                  />
                </div>
                <span
                  v-if="errors.email"
                  id="email-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.email }}</span>
                </span>
              </div>

              <!-- Mobile Number -->
              <div class="min-w-0">
                <label for="mobile" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Mobile Number
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <Phone class="w-[18px] h-[18px]" :class="errors.mobile ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="mobile"
                    v-model="form.mobile"
                    type="tel"
                    inputmode="numeric"
                    autocomplete="tel"
                    maxlength="10"
                    :aria-invalid="Boolean(errors.mobile)"
                    :aria-describedby="errors.mobile ? 'mobile-error' : undefined"
                    :class="[inputClasses(errors.mobile), 'tabular-nums']"
                    placeholder="9876543210"
                  />
                </div>
                <span
                  v-if="errors.mobile"
                  id="mobile-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.mobile }}</span>
                </span>
              </div>

              <!-- Account Role (Dropdown) -->
              <div class="min-w-0">
                <label for="role" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Account Role
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <Shield class="w-[18px] h-[18px]" :class="errors.role ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <select
                    id="role"
                    v-model="form.role"
                    :aria-invalid="Boolean(errors.role)"
                    :aria-describedby="errors.role ? 'role-error' : undefined"
                    :class="[
                      'w-full pl-11 pr-10 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm appearance-none focus:outline-none focus:ring-4 transition-all cursor-pointer',
                      errors.role
                        ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
                        : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white',
                      !form.role ? 'text-slate-400' : 'text-slate-800 font-medium'
                    ]"
                  >
                    <option value="" disabled>Select your role</option>
                    <option value="Citizen" class="text-slate-800">Citizen</option>
                    <option value="Officer" class="text-slate-800">Civic Officer</option>
                    <option value="Worker" class="text-slate-800">Field Worker</option>
                  </select>
                  <div class="absolute inset-y-0 right-0 pr-3.5 flex items-center pointer-events-none">
                    <ChevronDown class="w-4 h-4 text-slate-400" aria-hidden="true" />
                  </div>
                </div>
                <span
                  v-if="errors.role"
                  id="role-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.role }}</span>
                </span>
              </div>

              <!-- Residential Address -->
              <div class="sm:col-span-2 min-w-0">
                <label for="address" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Residential Address
                </label>
                <div class="relative">
                  <div class="absolute top-3 left-0 pl-3.5 pointer-events-none">
                    <MapPin class="w-[18px] h-[18px]" :class="errors.address ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <textarea
                    id="address"
                    v-model="form.address"
                    rows="2"
                    autocomplete="street-address"
                    :aria-invalid="Boolean(errors.address)"
                    :aria-describedby="errors.address ? 'address-error' : undefined"
                    :class="[inputClasses(errors.address), 'min-h-[80px] leading-relaxed resize-none custom-scrollbar']"
                    placeholder="Flat/House No., Street Name, Area"
                  ></textarea>
                </div>
                <span
                  v-if="errors.address"
                  id="address-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.address }}</span>
                </span>
              </div>

              <!-- City -->
              <div class="min-w-0">
                <label for="city" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  City
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <Building class="w-[18px] h-[18px]" :class="errors.city ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="city"
                    v-model="form.city"
                    type="text"
                    autocomplete="address-level2"
                    :aria-invalid="Boolean(errors.city)"
                    :aria-describedby="errors.city ? 'city-error' : undefined"
                    :class="inputClasses(errors.city)"
                    placeholder="City Name"
                  />
                </div>
                <span
                  v-if="errors.city"
                  id="city-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.city }}</span>
                </span>
              </div>

              <!-- Pincode -->
              <div class="min-w-0">
                <label for="pincode" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Pincode
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <Hash class="w-[18px] h-[18px]" :class="errors.pincode ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="pincode"
                    v-model="form.pincode"
                    type="text"
                    inputmode="numeric"
                    autocomplete="postal-code"
                    maxlength="6"
                    :aria-invalid="Boolean(errors.pincode)"
                    :aria-describedby="errors.pincode ? 'pincode-error' : undefined"
                    :class="[inputClasses(errors.pincode), 'tabular-nums']"
                    placeholder="123456"
                  />
                </div>
                <span
                  v-if="errors.pincode"
                  id="pincode-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.pincode }}</span>
                </span>
              </div>

              <!-- Password -->
              <div class="min-w-0">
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
                    autocomplete="new-password"
                    :aria-invalid="Boolean(errors.password)"
                    :aria-describedby="errors.password ? 'password-error' : undefined"
                    :class="inputClasses(errors.password, 'pr-12')"
                    placeholder="Create a password"
                  />
                  <button
                    type="button"
                    @click="showPassword = !showPassword"
                    :aria-pressed="showPassword"
                    aria-label="Toggle password visibility"
                    class="absolute inset-y-0 right-1 my-auto w-9 h-9 flex items-center justify-center rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-200/50 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    <EyeOff v-if="showPassword" class="w-4 h-4" aria-hidden="true" />
                    <Eye v-else class="w-4 h-4" aria-hidden="true" />
                  </button>
                </div>

                <!-- Password Strength Indicator -->
                <div v-if="form.password" class="mt-2 flex items-center gap-2.5" aria-live="polite">
                  <div class="flex-1 flex gap-1.5 h-1.5">
                    <div
                      class="flex-1 rounded-full transition-colors duration-300"
                      :class="passwordStrengthScore >= 1 ? strengthColors.bg : 'bg-slate-200'"
                    ></div>
                    <div
                      class="flex-1 rounded-full transition-colors duration-300"
                      :class="passwordStrengthScore >= 2 ? strengthColors.bg : 'bg-slate-200'"
                    ></div>
                    <div
                      class="flex-1 rounded-full transition-colors duration-300"
                      :class="passwordStrengthScore >= 3 ? strengthColors.bg : 'bg-slate-200'"
                    ></div>
                  </div>
                  <span
                    v-if="passwordStrengthLabel"
                    class="text-[10px] font-semibold uppercase tracking-wider shrink-0"
                    :class="strengthColors.text"
                  >
                    {{ passwordStrengthLabel }}
                  </span>
                </div>
                <span
                  v-if="errors.password"
                  id="password-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.password }}</span>
                </span>
              </div>

              <!-- Confirm Password -->
              <div class="min-w-0">
                <label for="confirmPassword" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
                  Confirm Password
                </label>
                <div class="relative">
                  <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none">
                    <ShieldCheck class="w-[18px] h-[18px]" :class="errors.confirmPassword ? 'text-red-400' : 'text-slate-400'" aria-hidden="true" />
                  </div>
                  <input
                    id="confirmPassword"
                    v-model="form.confirmPassword"
                    :type="showConfirmPassword ? 'text' : 'password'"
                    autocomplete="new-password"
                    :aria-invalid="Boolean(errors.confirmPassword)"
                    :aria-describedby="errors.confirmPassword ? 'confirmPassword-error' : undefined"
                    :class="inputClasses(errors.confirmPassword, 'pr-12')"
                    placeholder="Confirm password"
                  />
                  <button
                    type="button"
                    @click="showConfirmPassword = !showConfirmPassword"
                    :aria-pressed="showConfirmPassword"
                    aria-label="Toggle confirm password visibility"
                    class="absolute inset-y-0 right-1 my-auto w-9 h-9 flex items-center justify-center rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-200/50 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                  >
                    <EyeOff v-if="showConfirmPassword" class="w-4 h-4" aria-hidden="true" />
                    <Eye v-else class="w-4 h-4" aria-hidden="true" />
                  </button>
                </div>
                <span
                  v-if="errors.confirmPassword"
                  id="confirmPassword-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.confirmPassword }}</span>
                </span>
              </div>

              <!-- Terms & Conditions -->
              <div class="sm:col-span-2 pt-1 min-w-0">
                <label class="flex items-start gap-3 cursor-pointer group select-none">
                  <div class="flex items-center h-5 shrink-0 mt-0.5">
                    <input
                      v-model="form.terms"
                      type="checkbox"
                      :aria-invalid="Boolean(errors.terms)"
                      :aria-describedby="errors.terms ? 'terms-error' : undefined"
                      class="w-4 h-4 rounded border-slate-300 text-[#2563EB] accent-[#2563EB] focus:ring-2 focus:ring-[#2563EB]/30 focus:ring-offset-1 transition-colors cursor-pointer"
                    />
                  </div>
                  <span class="text-sm text-slate-600 group-hover:text-slate-900 leading-relaxed transition-colors">
                    I agree to the
                    <a href="#" class="text-[#2563EB] font-medium hover:text-[#1E40AF] hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-0.5">Terms of Service</a>
                    and
                    <a href="#" class="text-[#2563EB] font-medium hover:text-[#1E40AF] hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-0.5">Privacy Policy</a>.
                  </span>
                </label>
                <span
                  v-if="errors.terms"
                  id="terms-error"
                  role="alert"
                  class="text-red-600 text-xs font-medium mt-1.5 flex items-start gap-1.5"
                >
                  <AlertTriangle class="w-3.5 h-3.5 shrink-0 mt-px" aria-hidden="true" />
                  <span class="break-words">{{ errors.terms }}</span>
                </span>
              </div>

              <!-- Actions -->
              <div class="sm:col-span-2 pt-2 space-y-4">
                <button
                  type="submit"
                  :disabled="isLoading"
                  class="w-full min-h-[44px] bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white text-sm font-semibold py-2.5 px-4 rounded-xl transition-all duration-200 flex items-center justify-center gap-2 disabled:opacity-70 disabled:cursor-not-allowed shadow-sm hover:shadow focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                >
                  <Loader2 v-if="isLoading" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                  <span>{{ isLoading ? 'Creating Account...' : 'Create Account' }}</span>
                </button>

                <div class="text-center pt-1">
                  <router-link
                    to="/login"
                    class="inline-flex flex-wrap items-center justify-center gap-1 text-sm font-medium text-slate-600 hover:text-slate-900 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 rounded px-1 py-0.5"
                  >
                    <span>Already have an account?</span>
                    <span class="text-[#2563EB] font-semibold hover:text-[#1E40AF] hover:underline">Login</span>
                  </router-link>
                </div>
              </div>
            </form>
          </div>
        </div>
      </section>
    </main>

    <!-- Reusable Footer -->
    <Footer />
  </div>
</template>

<script setup>
import { ref, reactive, computed, onBeforeUnmount } from 'vue'
import { useRouter } from 'vue-router'
import Navbar from '../../components/Navbar.vue' // Adjust path based on your folder structure
import Footer from '../../components/Footer.vue' // Adjust path based on your folder structure
import {
  User, Mail, Phone, MapPin, Building, Hash, Lock, ShieldCheck,
  Eye, EyeOff, Shield, Check, Loader2, ChevronDown,
  UserPlus, AlertTriangle, CheckCircle2
} from 'lucide-vue-next'
import axios from 'axios'

// --- State ---
const features = [
  'Report Civic Complaints',
  'Track Complaint Progress',
  'Receive Status Notifications',
  'Faster Communication with Authorities'
]

const form = reactive({
  fullName: '',
  email: '',
  mobile: '',
  address: '',
  city: '',
  pincode: '',
  password: '',
  confirmPassword: '',
  role: '', // Set empty to force selection
  terms: false
})

const errors = reactive({})
const showPassword = ref(false)
const showConfirmPassword = ref(false)
const isLoading = ref(false)
const globalError = ref('')
const globalSuccess = ref('')
const router = useRouter()
let redirectTimer = null

// --- Computed & Helpers ---

// Dynamic classes for inputs to handle error state styling
const inputClasses = (hasError, extraPadding = 'pr-4') => [
  'w-full pl-11 py-2.5 min-h-[44px] bg-slate-50/80 border rounded-xl text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none focus:ring-4 transition-all',
  extraPadding,
  hasError
    ? 'border-red-400 focus:border-red-500 focus:ring-red-500/10 bg-red-50/50'
    : 'border-slate-200 hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/10 focus:bg-white'
]

// Password Strength Logic
const passwordStrengthScore = computed(() => {
  const p = form.password
  if (!p) return 0
  let score = 0
  if (p.length >= 8) score += 1
  if (/(?=.*[a-z])(?=.*[A-Z])/.test(p)) score += 1
  if (/(?=.*\d)/.test(p)) score += 1
  return score
})

const passwordStrengthLabel = computed(() => {
  switch (passwordStrengthScore.value) {
    case 1: return 'Weak'
    case 2: return 'Medium'
    case 3: return 'Strong'
    default: return ''
  }
})

const strengthColors = computed(() => {
  switch (passwordStrengthScore.value) {
    case 1: return { bg: 'bg-red-500', text: 'text-red-600' }
    case 2: return { bg: 'bg-amber-500', text: 'text-amber-600' }
    case 3: return { bg: 'bg-[#22C55E]', text: 'text-emerald-600' } // Green
    default: return { bg: 'bg-slate-200', text: 'text-slate-400' }
  }
})

// --- Validation Logic ---
const validateForm = () => {
  // Clear previous errors
  Object.keys(errors).forEach(key => delete errors[key])
  let isValid = true

  // Name validation (Min 3 chars, alphabets & spaces)
  if (!form.fullName.trim()) {
    errors.fullName = 'Full Name is required'
    isValid = false
  } else if (!/^[A-Za-z\s]{3,}$/.test(form.fullName)) {
    errors.fullName = 'Name must be at least 3 characters and contain only letters'
    isValid = false
  }

  // Email validation
  if (!form.email) {
    errors.email = 'Email address is required'
    isValid = false
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
    errors.email = 'Please enter a valid email address'
    isValid = false
  }

  // Mobile validation (10 digits)
  if (!form.mobile) {
    errors.mobile = 'Mobile number is required'
    isValid = false
  } else if (!/^\d{10}$/.test(form.mobile)) {
    errors.mobile = 'Mobile number must be exactly 10 digits'
    isValid = false
  }

  // Role validation
  if (!form.role) {
    errors.role = 'Please select an account role'
    isValid = false
  }

  // Address & City
  if (!form.address.trim()) {
    errors.address = 'Residential address is required'
    isValid = false
  }
  if (!form.city.trim()) {
    errors.city = 'City is required'
    isValid = false
  }

  // Pincode (6 digits)
  if (!form.pincode) {
    errors.pincode = 'Pincode is required'
    isValid = false
  } else if (!/^\d{6}$/.test(form.pincode)) {
    errors.pincode = 'Pincode must be exactly 6 digits'
    isValid = false
  }

  // Password validation (Min 8, 1 uppercase, 1 lowercase, 1 number)
  if (!form.password) {
    errors.password = 'Password is required'
    isValid = false
  } else if (!/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d\W]{8,}$/.test(form.password)) {
    errors.password = 'Must be at least 8 chars with uppercase, lowercase, and number'
    isValid = false
  }

  // Confirm Password
  if (form.password !== form.confirmPassword) {
    errors.confirmPassword = 'Passwords do not match'
    isValid = false
  }

  // Terms
  if (!form.terms) {
    errors.terms = 'You must agree to the Terms of Service'
    isValid = false
  }

  return isValid
}

// --- Submit Handler ---
const handleRegister = async () => {
  if (!validateForm()) return

  isLoading.value = true
  globalError.value = ''
  globalSuccess.value = ''

  try {
    const response = await axios.post(
      'http://127.0.0.1:5000/api/register',
      {
        fullName: form.fullName,
        email: form.email,
        mobile: form.mobile,
        address: form.address,
        city: form.city,
        pincode: form.pincode,
        password: form.password,
        role: form.role,
      }
    )

    if (response.data.success) {
      globalSuccess.value = 'Registration successful! Redirecting to login...'
      redirectTimer = setTimeout(() => router.push('/login'), 1500)
    }
  } catch (err) {
    if (err.response && err.response.data && err.response.data.message) {
      globalError.value = err.response.data.message
    } else {
      globalError.value = 'An unexpected error occurred. Please try again.'
    }
  } finally {
    isLoading.value = false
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

/* Custom Scrollbar for Address Textarea */
.custom-scrollbar::-webkit-scrollbar { width: 6px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background-color: #CBD5E1; border-radius: 999px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background-color: #94A3B8; }
</style>