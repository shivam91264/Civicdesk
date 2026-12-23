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
              Contact CivicDesk
            </h1>
            <p class="text-base sm:text-lg text-slate-600 mb-7 sm:mb-9 max-w-xl mx-auto lg:mx-0 leading-relaxed">
              We're here to help. Whether you have a question, feedback, or need technical assistance, feel free to
              reach out to us.
            </p>
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center justify-center lg:justify-start gap-3 sm:gap-4 max-w-sm sm:max-w-none mx-auto lg:mx-0">
              <a
                href="#contact-form"
                class="min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold transition-all duration-200 shadow-sm hover:shadow-md hover:shadow-blue-600/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
              >
                <span>Send Message</span>
                <ArrowRight class="w-4 h-4 shrink-0" aria-hidden="true" />
              </a>
              <router-link
                to="/faq"
                class="min-h-[48px] inline-flex items-center justify-center bg-white hover:bg-slate-50 active:scale-[0.99] text-slate-700 hover:text-slate-900 border border-slate-200 hover:border-slate-300 px-7 sm:px-8 py-3 rounded-xl text-sm sm:text-base font-semibold shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400/40 focus-visible:ring-offset-2"
              >
                View FAQs
              </router-link>
            </div>
          </div>

          <div class="flex-1 w-full min-w-0">
            <div class="relative rounded-2xl p-2 bg-white border border-slate-200/80 shadow-[0_20px_50px_-20px_rgba(15,23,42,0.18)]">
              <div class="w-full aspect-[16/10] sm:aspect-[16/9] lg:aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img
                  src="../../assets/contact.jpg"
                  alt="Contact CivicDesk Support"
                  class="w-full h-full object-cover transition-transform duration-500 hover:scale-[1.03]"
                />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Contact Info Cards -->
      <section class="py-14 sm:py-20 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 sm:gap-6">
          <article
            v-for="info in contactInfo"
            :key="info.title"
            class="group bg-white p-6 rounded-2xl border border-slate-200/80 hover:border-blue-300/80 shadow-[0_1px_2px_rgba(15,23,42,0.04)] hover:shadow-lg hover:shadow-slate-900/5 hover:-translate-y-1 transition-all duration-200 flex flex-col min-w-0"
          >
            <div class="w-12 h-12 bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 rounded-xl flex items-center justify-center mb-5 shrink-0 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] transition-colors duration-200">
              <component :is="info.icon" class="w-6 h-6" aria-hidden="true" />
            </div>
            <h3 class="text-base font-bold text-slate-900 tracking-tight mb-1 break-words">
              {{ info.title }}
            </h3>
            <p class="text-sm font-semibold text-[#2563EB] mb-2 tabular-nums break-words">
              {{ info.value }}
            </p>
            <p class="text-xs sm:text-[13px] text-slate-500 leading-relaxed tabular-nums break-words">
              {{ info.desc }}
            </p>
          </article>
        </div>
      </section>

      <!-- Form Section -->
      <section id="contact-form" class="scroll-mt-20 py-14 sm:py-20 lg:py-24 px-4 sm:px-6 lg:px-8 bg-white border-t border-slate-200/75">
        <div class="max-w-3xl mx-auto">
          <div class="bg-white rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_16px_40px_-20px_rgba(15,23,42,0.12)] overflow-hidden">
            <div class="h-1.5 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>

            <!-- Card Header -->
            <div class="px-5 py-6 sm:px-10 sm:pt-9 sm:pb-6 bg-slate-50/55 border-b border-slate-100">
              <div class="flex items-start sm:items-center gap-3.5">
                <div class="w-11 h-11 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 flex items-center justify-center shrink-0">
                  <MessageSquare class="w-5 h-5" aria-hidden="true" />
                </div>
                <div class="min-w-0">
                  <h2 class="text-xl sm:text-2xl font-extrabold text-slate-900 tracking-tight leading-tight">
                    Send Us a Message
                  </h2>
                  <p class="text-sm sm:text-[15px] text-slate-600 mt-1 leading-relaxed">
                    We'll get back to you as soon as possible.
                  </p>
                </div>
              </div>
            </div>

            <div class="p-5 sm:p-10">
              <!-- Global API error banner -->
              <div
                v-if="globalError"
                role="alert"
                class="mb-6 flex items-start sm:items-center gap-2.5 px-4 py-3 bg-red-50 border border-red-200/90 rounded-xl text-red-700 text-sm font-medium"
              >
                <AlertCircle class="w-4 h-4 text-red-500 shrink-0 mt-0.5 sm:mt-0" aria-hidden="true" />
                <span class="break-words min-w-0">{{ globalError }}</span>
              </div>

              <form @submit.prevent="handleSubmit" novalidate class="space-y-5 sm:space-y-6">
                <div class="grid grid-cols-1 md:grid-cols-2 gap-5 sm:gap-6">
                  <div class="min-w-0">
                    <label for="contact-name" class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                      Full Name <span class="text-red-500">*</span>
                    </label>
                    <div class="relative">
                      <User class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                      <input
                        id="contact-name"
                        v-model="form.name"
                        type="text"
                        :class="inputClasses(errors.name, true)"
                        placeholder="John Doe"
                      />
                    </div>
                    <p v-if="errors.name" class="text-red-600 text-xs font-medium mt-1.5">{{ errors.name }}</p>
                  </div>

                  <div class="min-w-0">
                    <label for="contact-email" class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                      Email Address <span class="text-red-500">*</span>
                    </label>
                    <div class="relative">
                      <Mail class="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" aria-hidden="true" />
                      <input
                        id="contact-email"
                        v-model="form.email"
                        type="email"
                        :class="inputClasses(errors.email, true)"
                        placeholder="john@example.com"
                      />
                    </div>
                    <p v-if="errors.email" class="text-red-600 text-xs font-medium mt-1.5">{{ errors.email }}</p>
                  </div>
                </div>

                <div class="min-w-0">
                  <label for="contact-subject" class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                    Subject
                  </label>
                  <div class="relative">
                    <select
                      id="contact-subject"
                      v-model="form.subject"
                      :class="[inputClasses(false), 'appearance-none pr-10 cursor-pointer']"
                    >
                      <option>General Inquiry</option>
                      <option>Technical Support</option>
                      <option>Feedback</option>
                    </select>
                    <ChevronDown
                      class="w-4 h-4 text-slate-400 absolute right-3.5 top-1/2 -translate-y-1/2 pointer-events-none"
                      aria-hidden="true"
                    />
                  </div>
                </div>

                <div class="min-w-0">
                  <label for="contact-message" class="block text-xs sm:text-sm font-semibold text-slate-700 mb-1.5">
                    Message <span class="text-red-500">*</span>
                  </label>
                  <textarea
                    id="contact-message"
                    v-model="form.message"
                    rows="5"
                    :class="[inputClasses(errors.message), 'resize-y leading-relaxed']"
                    placeholder="Describe your message..."
                  ></textarea>
                  <p v-if="errors.message" class="text-red-600 text-xs font-medium mt-1.5">{{ errors.message }}</p>
                </div>

                <div class="min-w-0">
                  <label
                    for="terms"
                    class="flex items-start gap-3 cursor-pointer p-3.5 sm:p-4 rounded-xl border border-slate-200/80 bg-slate-50/60 hover:bg-blue-50/30 hover:border-blue-200/70 transition-colors"
                  >
                    <input
                      v-model="form.agreed"
                      type="checkbox"
                      id="terms"
                      class="w-4 h-4 mt-0.5 rounded border-slate-300 text-[#2563EB] focus:ring-[#2563EB] shrink-0 cursor-pointer"
                    />
                    <span class="text-xs sm:text-sm text-slate-600 leading-relaxed">
                      I agree that my information may be used to respond to my inquiry.
                      <span class="text-red-500">*</span>
                    </span>
                  </label>
                  <p v-if="errors.agreed" class="text-red-600 text-xs font-medium mt-1.5">{{ errors.agreed }}</p>
                </div>

                <button
                  type="submit"
                  :disabled="isSubmitting"
                  class="w-full min-h-[48px] inline-flex items-center justify-center gap-2 bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white py-3 px-6 rounded-xl text-sm sm:text-base font-semibold shadow-sm hover:shadow-md hover:shadow-blue-600/20 transition-all duration-200 disabled:opacity-60 disabled:cursor-not-allowed focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-2"
                >
                  <Loader2 v-if="isSubmitting" class="w-4 h-4 animate-spin shrink-0" aria-hidden="true" />
                  <Send v-else class="w-4 h-4 shrink-0" aria-hidden="true" />
                  <span>{{ isSubmitting ? 'Sending...' : 'Send Message' }}</span>
                </button>
              </form>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- Success Modal -->
    <transition name="fade">
      <div
        v-if="showSuccess"
        role="dialog"
        aria-modal="true"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/55 backdrop-blur-sm font-sans"
      >
        <div class="modal-panel bg-white rounded-2xl max-w-sm w-full text-center shadow-2xl border border-slate-200/80 overflow-hidden">
          <div class="h-1.5 w-full bg-gradient-to-r from-emerald-400 to-emerald-600" aria-hidden="true"></div>
          <div class="p-6 sm:p-8">
            <div class="w-16 h-16 bg-emerald-50 text-emerald-600 ring-1 ring-inset ring-emerald-600/20 rounded-2xl flex items-center justify-center mx-auto mb-5">
              <CheckCircle class="w-8 h-8" aria-hidden="true" />
            </div>
            <h3 class="text-xl font-extrabold text-slate-900 tracking-tight mb-2">Thank you!</h3>
            <p class="text-sm text-slate-600 mb-6 leading-relaxed">
              We have received your message and will respond soon.
            </p>
            <button
              type="button"
              @click="showSuccess = false"
              class="w-full min-h-[44px] bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] text-white py-2.5 px-5 rounded-xl text-sm font-semibold shadow-sm transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
            >
              Return Home
            </button>
          </div>
        </div>
      </div>
    </transition>

    <Footer />
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import {
  Mail, Phone, MapPin, Clock, CheckCircle,
  ArrowRight, MessageSquare, AlertCircle, User,
  ChevronDown, Send, Loader2
} from 'lucide-vue-next'
import axios from 'axios'

const isSubmitting = ref(false)
const showSuccess = ref(false)
const globalError = ref('')
const form = reactive({ name: '', email: '', subject: 'General Inquiry', message: '', agreed: false })
const errors = reactive({})

const contactInfo = [
  { title: 'Email', value: 'support@civicdesk.in', desc: 'For technical support', icon: Mail },
  { title: 'Phone', value: '+91 98765 43210', desc: 'Mon - Fri, 9am - 6pm', icon: Phone },
  { title: 'Office', value: 'Bhiwandi, Maharashtra', desc: 'CivicDesk Project Office', icon: MapPin },
  { title: 'Working Hours', value: 'Mon - Fri', desc: '9:00 AM - 6:00 PM', icon: Clock }
]

const inputClasses = (hasError, hasLeadingIcon = false) => [
  'w-full min-h-[46px] py-3 rounded-xl border text-sm text-slate-900 placeholder:text-slate-400 transition-all duration-200 shadow-[0_1px_2px_rgba(15,23,42,0.03)] focus:outline-none focus:ring-2',
  hasLeadingIcon ? 'pl-10 pr-4' : 'px-4',
  hasError
    ? 'border-red-400 bg-red-50/40 focus:border-red-500 focus:ring-red-200'
    : 'border-slate-200 bg-white hover:border-slate-300 focus:border-[#2563EB] focus:ring-[#2563EB]/20'
]

const handleSubmit = async () => {
  // Clear previous errors
  Object.keys(errors).forEach(key => delete errors[key])
  globalError.value = ''

  // Client-side validation (mirrors backend rules)
  if (form.name.length < 3) errors.name = 'Minimum 3 characters required'
  if (!form.email.includes('@')) errors.email = 'Valid email required'
  if (form.message.length < 20) errors.message = 'Minimum 20 characters required'
  if (!form.agreed) errors.agreed = 'You must agree to the terms'

  if (Object.keys(errors).length > 0) return

  isSubmitting.value = true

  try {
    const response = await axios.post('http://127.0.0.1:5000/api/contact', {
      name: form.name.trim(),
      email: form.email.trim().toLowerCase(),
      subject: form.subject.trim(),
      message: form.message.trim()
    })

    if (response.data.success) {
      showSuccess.value = true
      Object.assign(form, { name: '', email: '', subject: 'General Inquiry', message: '', agreed: false })
    }
  } catch (err) {
    if (err.response && err.response.data && err.response.data.message) {
      globalError.value = err.response.data.message
    } else {
      globalError.value = 'Something went wrong. Please try again later.'
    }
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

.hero-dot-pattern {
  background-image: radial-gradient(#cbd5e1 1px, transparent 1px);
  background-size: 24px 24px;
}

.animate-fade-in {
  animation: fadeIn 0.35s ease-out forwards;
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

.fade-enter-active .modal-panel {
  transition: all 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.fade-leave-active .modal-panel {
  transition: all 0.18s ease-in;
}

.fade-enter-from .modal-panel,
.fade-leave-to .modal-panel {
  opacity: 0;
  transform: scale(0.95) translateY(8px);
}
</style>