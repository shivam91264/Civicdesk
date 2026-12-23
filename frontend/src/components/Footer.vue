<template>
  <footer class="relative overflow-x-hidden bg-[#0F172A] text-slate-300 border-t border-slate-800/90 font-sans">
    <!-- Subtle top brand accent hairline -->
    <div
      class="absolute top-0 inset-x-0 h-[2px] bg-gradient-to-r from-transparent via-[#2563EB]/70 to-transparent pointer-events-none"
      aria-hidden="true"
    ></div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-5 sm:pt-11 sm:pb-6">

      <!-- Top Grid Section -->
      <div class="grid grid-cols-2 md:grid-cols-[minmax(0,0.9fr)_minmax(0,0.9fr)_minmax(0,0.95fr)_minmax(0,1.4fr)] lg:grid-cols-[minmax(0,1.5fr)_repeat(3,minmax(0,0.85fr))_minmax(0,1.3fr)] gap-x-6 xl:gap-x-8 gap-y-7 sm:gap-y-8 mb-7 sm:mb-8">

        <!-- Brand & Description -->
        <div class="col-span-2 md:col-span-4 lg:col-span-1 flex flex-col md:flex-row md:items-center md:justify-between lg:flex-col lg:items-start lg:justify-start gap-4 md:gap-8 lg:gap-0 lg:pr-2 min-w-0">
          <div class="min-w-0 max-w-md lg:max-w-none">
            <router-link
              to="/"
              class="inline-flex items-center gap-2.5 mb-3 group rounded-lg focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/60 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
              aria-label="CivicDesk"
            >
              <div class="w-8 h-8 rounded-lg bg-[#2563EB] flex items-center justify-center shrink-0 shadow-sm shadow-blue-950/50 group-hover:bg-[#1D4ED8] transition-colors duration-200">
                <ShieldCheck class="w-[18px] h-[18px] text-white" aria-hidden="true" />
              </div>
              <span class="text-xl font-extrabold tracking-tight text-white">CivicDesk</span>
            </router-link>

            <p class="text-slate-400 text-[13px] leading-relaxed lg:mb-4 break-words">
              CivicDesk helps citizens report civic issues, monitor complaint progress, and improve communication with local authorities to build better, safer communities.
            </p>
          </div>

          <!-- Social Icons -->
          <div class="flex items-center gap-2 shrink-0">
            <a
              v-for="social in socialLinks"
              :key="social.name"
              :href="social.url"
              :aria-label="social.name"
              class="w-8 h-8 rounded-lg bg-slate-800/90 ring-1 ring-inset ring-slate-700/80 text-slate-300 hover:text-white hover:bg-[#2563EB] hover:ring-[#2563EB] hover:-translate-y-0.5 flex items-center justify-center transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/60 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0F172A]"
            >
              <component :is="social.icon" class="w-3.5 h-3.5" aria-hidden="true" />
            </a>
          </div>
        </div>

        <!-- Quick Links -->
        <div class="col-span-1 min-w-0">
          <h4 class="text-white font-bold mb-3 uppercase text-xs tracking-wider">Quick Links</h4>
          <ul class="space-y-2 text-[13px]">
            <li><router-link to="/" class="footer-link">Home</router-link></li>
            <li><router-link to="/about" class="footer-link">About</router-link></li>
            <li><router-link to="/services" class="footer-link">Services</router-link></li>
            <li><router-link to="/faq" class="footer-link">FAQs</router-link></li>
            <li><router-link to="/contact" class="footer-link">Contact</router-link></li>
          </ul>
        </div>

        <!-- Platform Links -->
        <div class="col-span-1 min-w-0">
          <h4 class="text-white font-bold mb-3 uppercase text-xs tracking-wider">Platform</h4>
          <ul class="space-y-2 text-[13px]">
            <li><router-link to="/login" class="footer-link">Login</router-link></li>
            <li><router-link to="/register" class="footer-link">Register</router-link></li>
            <li><router-link to="/citizen/submit" class="footer-link">Report Complaint</router-link></li>
            <li><router-link to="/citizen/track" class="footer-link">Track Complaint</router-link></li>
          </ul>
        </div>

        <!-- Support -->
        <div class="col-span-2 sm:col-span-1 min-w-0">
          <h4 class="text-white font-bold mb-3 uppercase text-xs tracking-wider">Support</h4>
          <ul class="grid grid-cols-2 sm:grid-cols-1 gap-x-6 gap-y-2 text-[13px]">
            <li><a href="#" class="footer-link">Help Center</a></li>
            <li><a href="#" class="footer-link">Privacy Policy</a></li>
            <li><a href="#" class="footer-link">Terms &amp; Conditions</a></li>
            <li><a href="#" class="footer-link">Contact Support</a></li>
          </ul>
        </div>

        <!-- Contact Information -->
        <div class="col-span-2 sm:col-span-1 min-w-0">
          <h4 class="text-white font-bold mb-3 uppercase text-xs tracking-wider">Contact Info</h4>
          <ul class="space-y-2.5 text-[13px]">
            <li class="flex items-start gap-2.5 min-w-0">
              <span class="w-6 h-6 rounded-md bg-[#2563EB]/15 ring-1 ring-inset ring-[#2563EB]/25 flex items-center justify-center shrink-0 mt-0.5">
                <Mail class="w-3.5 h-3.5 text-[#60A5FA]" aria-hidden="true" />
              </span>
              <a
                href="mailto:support@civicdesk.in"
                class="text-slate-300 hover:text-white transition-colors pt-0.5 break-all sm:break-normal min-w-0"
              >
                support@civicdesk.in
              </a>
            </li>
            <li class="flex items-start gap-2.5 min-w-0">
              <span class="w-6 h-6 rounded-md bg-[#2563EB]/15 ring-1 ring-inset ring-[#2563EB]/25 flex items-center justify-center shrink-0 mt-0.5">
                <Phone class="w-3.5 h-3.5 text-[#60A5FA]" aria-hidden="true" />
              </span>
              <a
                href="tel:+917028539915"
                class="text-slate-300 hover:text-white transition-colors pt-0.5 tabular-nums whitespace-nowrap"
              >
                +91 98765 43210
              </a>
            </li>
            <li class="flex items-start gap-2.5 min-w-0">
              <span class="w-6 h-6 rounded-md bg-[#2563EB]/15 ring-1 ring-inset ring-[#2563EB]/25 flex items-center justify-center shrink-0 mt-0.5">
                <MapPin class="w-3.5 h-3.5 text-[#60A5FA]" aria-hidden="true" />
              </span>
              <address class="not-italic text-slate-400 leading-snug pt-0.5 min-w-0">
                Bhiwandi, Maharashtra,<br />
                India
              </address>
            </li>
          </ul>
        </div>
      </div>

      <!-- Bottom Footer -->
      <div class="pt-5 border-t border-slate-800/80 flex items-center justify-center text-xs text-slate-400 text-center">
        <p>&copy; 2026 CivicDesk. All Rights Reserved.</p>
      </div>

    </div>
  </footer>
</template>

<script setup>
import {
  ShieldCheck, MapPin, Phone, Mail,
  Github, Linkedin, Twitter, Facebook, Instagram
} from 'lucide-vue-next'

// Configuration for social links allowing for simple additions/removals
const socialLinks = [
  { name: 'GitHub', url: '#', icon: Github },
  { name: 'LinkedIn', url: '#', icon: Linkedin },
  { name: 'Twitter', url: '#', icon: Twitter },
  { name: 'Facebook', url: '#', icon: Facebook },
  { name: 'Instagram', url: '#', icon: Instagram }
]
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

footer {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.footer-link {
  position: relative;
  display: inline-block;
  color: #cbd5e1;
  transition: color 0.2s ease;
}

.footer-link::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: -2px;
  height: 1.5px;
  border-radius: 9999px;
  background: linear-gradient(90deg, #2563EB 0%, #60A5FA 100%);
  transform: scaleX(0);
  transform-origin: left center;
  transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  pointer-events: none;
}

.footer-link:hover,
.footer-link:focus-visible {
  color: #60A5FA;
}

.footer-link:focus-visible {
  outline: none;
  border-radius: 4px;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.45);
}

.footer-link:hover::after,
.footer-link:focus-visible::after {
  transform: scaleX(1);
}
</style>