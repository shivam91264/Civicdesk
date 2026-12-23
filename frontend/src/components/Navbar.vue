<template>
  <!--
    The header becomes sticky, and its background transitions from transparent
    to a frosted solid white with a subtle border and shadow on scroll (or solid
    white while the mobile menu is open to avoid mobile blur compositing bugs).
  -->
  <header
    ref="headerRef"
    :class="[
      'fixed top-0 left-0 right-0 z-50 transition-all duration-300',
      isMobileMenuOpen
        ? 'bg-white border-b border-slate-200 shadow-[0_6px_24px_-12px_rgba(15,23,42,0.12)] py-2.5 sm:py-3'
        : isScrolled
          ? 'bg-white/95 backdrop-blur-md border-b border-slate-200/80 shadow-[0_6px_24px_-12px_rgba(15,23,42,0.12)] py-2.5 sm:py-3'
          : 'bg-transparent border-b border-transparent py-4 sm:py-5'
    ]"
  >
    <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-3 sm:gap-4 h-full">

      <!-- Left Side: Logo & Branding -->
      <div class="flex items-center min-w-0 shrink-0">
        <router-link
          to="/"
          class="flex items-center gap-2 sm:gap-2.5 group rounded-xl p-1 -m-1 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40 focus-visible:ring-offset-2"
          aria-label="CivicDesk Home"
        >
          <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-blue-50 text-[#2563EB] ring-1 ring-inset ring-blue-600/15 group-hover:bg-[#2563EB] group-hover:text-white group-hover:ring-[#2563EB] group-hover:shadow-sm group-hover:shadow-blue-600/20 flex items-center justify-center shrink-0 transition-all duration-200">
            <ShieldCheck class="w-5 h-5 sm:w-[22px] sm:h-[22px]" aria-hidden="true" />
          </div>
          <span class="text-lg sm:text-xl lg:text-2xl font-extrabold tracking-tight text-slate-900 whitespace-nowrap">
            CivicDesk
          </span>
        </router-link>

        <!-- Tagline shown on xl+ desktop to prevent crowding at 1024px -->
        <span class="hidden xl:block text-[11px] font-medium text-slate-500 border-l border-slate-200 pl-3 ml-3 leading-tight tracking-wide whitespace-nowrap">
          Civic Complaint Management Platform
        </span>
      </div>

      <!-- Center: Desktop Navigation -->
      <nav class="hidden lg:flex items-center gap-0.5 xl:gap-1.5" aria-label="Main Navigation">
        <router-link
          v-for="link in navLinks"
          :key="link.name"
          :to="link.path"
          class="nav-link relative px-3 py-2 text-sm font-medium text-slate-600 hover:text-[#2563EB] whitespace-nowrap rounded-lg transition-colors duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
          exact-active-class="is-active !text-[#2563EB] !font-semibold"
        >
          {{ link.name }}
        </router-link>
      </nav>

      <!-- Right Side: Auth / Profile Actions -->
      <div class="hidden lg:flex items-center gap-2.5 shrink-0">

        <!-- Not Logged In State -->
        <template v-if="!isLoggedIn">
          <router-link
            to="/login"
            class="nav-link nav-link-login relative text-sm font-semibold text-slate-600 hover:text-[#2563EB] transition-colors px-3.5 py-2 rounded-xl whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            exact-active-class="is-active !text-[#2563EB]"
          >
            Login
          </router-link>
          <router-link
            to="/register"
            class="min-h-[40px] inline-flex items-center justify-center text-sm font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.98] px-5 py-2 rounded-xl shadow-sm hover:shadow-md hover:shadow-blue-600/20 transition-all duration-200 whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 focus-visible:ring-[#2563EB]"
          >
            Register
          </router-link>
        </template>

        <!-- Logged In State -->
        <template v-else>
          <button
            type="button"
            @click="router.push(`/${rolePrefix}/notifications`)"
            class="relative w-10 h-10 flex items-center justify-center text-slate-500 hover:text-[#2563EB] hover:bg-blue-50 rounded-xl ring-1 ring-inset ring-transparent hover:ring-blue-600/15 transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
            aria-label="Notifications"
          >
            <Bell class="w-5 h-5" aria-hidden="true" />
            <span
              class="absolute top-2 right-2 w-2 h-2 bg-[#22C55E] rounded-full ring-2 ring-white"
              aria-hidden="true"
            ></span>
          </button>

          <!-- Profile Dropdown -->
          <div class="relative" ref="profileRef">
            <button
              type="button"
              @click.stop="toggleProfileDropdown"
              :class="[
                'h-10 pl-2 pr-2.5 inline-flex items-center gap-1.5 rounded-xl border transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40',
                isProfileDropdownOpen
                  ? 'bg-blue-50/70 border-[#2563EB]/40 text-[#2563EB] shadow-sm'
                  : 'bg-slate-50/80 border-slate-200/90 text-slate-600 hover:bg-white hover:border-[#2563EB]/40 hover:text-[#2563EB]'
              ]"
              aria-label="User Menu"
              aria-haspopup="menu"
              :aria-expanded="isProfileDropdownOpen"
            >
              <span class="w-7 h-7 rounded-lg bg-white ring-1 ring-inset ring-slate-200/80 flex items-center justify-center shrink-0 pointer-events-none">
                <User class="w-4 h-4" aria-hidden="true" />
              </span>
              <ChevronDown
                :class="[
                  'w-4 h-4 text-slate-400 transition-transform duration-200 shrink-0 pointer-events-none',
                  isProfileDropdownOpen ? 'rotate-180 text-[#2563EB]' : ''
                ]"
                aria-hidden="true"
              />
            </button>

            <!-- Dropdown Menu -->
            <transition name="dropdown">
              <div
                v-if="isProfileDropdownOpen"
                role="menu"
                class="absolute right-0 mt-2.5 w-60 bg-white border border-slate-200/85 rounded-2xl shadow-[0_16px_40px_-12px_rgba(15,23,42,0.18)] overflow-hidden z-50"
              >
                <div class="h-1 w-full bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6]" aria-hidden="true"></div>
                <div class="px-4 py-3 bg-slate-50/60 border-b border-slate-100">
                  <p class="text-sm font-bold text-slate-900 truncate">
                    {{ currentUser?.name || 'User' }}
                  </p>
                  <p class="text-xs font-medium text-slate-500 mt-0.5 truncate">
                    {{ currentUser?.role || 'Citizen' }} Account
                  </p>
                </div>

                <div class="p-1.5 space-y-0.5">
                  <router-link
                    :to="`/${rolePrefix}/dashboard`"
                    role="menuitem"
                    class="flex items-center gap-2.5 px-3 py-2.5 rounded-xl text-sm font-medium text-slate-700 hover:bg-blue-50/70 hover:text-[#2563EB] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
                    @click="isProfileDropdownOpen = false"
                  >
                    <LayoutDashboard class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>Dashboard</span>
                  </router-link>
                  <router-link
                    :to="`/${rolePrefix}/profile`"
                    role="menuitem"
                    class="flex items-center gap-2.5 px-3 py-2.5 rounded-xl text-sm font-medium text-slate-700 hover:bg-blue-50/70 hover:text-[#2563EB] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
                    @click="isProfileDropdownOpen = false"
                  >
                    <User class="w-4 h-4 text-slate-400 shrink-0" aria-hidden="true" />
                    <span>Profile</span>
                  </router-link>
                </div>

                <div class="p-1.5 pt-1 border-t border-slate-100">
                  <button
                    type="button"
                    role="menuitem"
                    @click="handleLogout"
                    class="flex items-center gap-2.5 w-full text-left px-3 py-2.5 rounded-xl text-sm font-medium text-red-600 hover:bg-red-50 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-red-400/40"
                  >
                    <LogOut class="w-4 h-4 shrink-0" aria-hidden="true" />
                    <span>Logout</span>
                  </button>
                </div>
              </div>
            </transition>
          </div>
        </template>
      </div>

      <!-- Mobile & Tablet Menu Toggle -->
      <button
        ref="mobileMenuButtonRef"
        type="button"
        class="lg:hidden relative z-20 w-10 h-10 flex items-center justify-center text-slate-600 hover:text-[#2563EB] hover:bg-blue-50 rounded-xl border border-slate-200/80 bg-white cursor-pointer touch-manipulation select-none transition-all duration-200 shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
        @click.stop="toggleMobileMenu"
        :aria-label="isMobileMenuOpen ? 'Close menu' : 'Open menu'"
        :aria-expanded="isMobileMenuOpen"
        aria-controls="mobile-nav-menu"
      >
        <X v-if="isMobileMenuOpen" class="w-5 h-5 pointer-events-none" aria-hidden="true" />
        <Menu v-else class="w-5 h-5 pointer-events-none" aria-hidden="true" />
      </button>
    </div>

    <!-- Mobile & Tablet Slide-Down Menu -->
    <transition name="slide-down">
      <div
        v-if="isMobileMenuOpen"
        id="mobile-nav-menu"
        class="mobile-drawer lg:hidden absolute top-full left-0 right-0 z-50 bg-white border-b border-slate-200 shadow-[0_20px_40px_-16px_rgba(15,23,42,0.18)] overflow-y-auto"
      >
        <div class="max-w-7xl mx-auto px-4 sm:px-6 py-4 flex flex-col gap-1">
          <nav class="flex flex-col gap-1" aria-label="Mobile Navigation">
            <router-link
              v-for="link in navLinks"
              :key="link.name"
              :to="link.path"
              class="mobile-nav-link group min-h-[44px] flex items-center px-3.5 py-2.5 rounded-xl text-[15px] font-medium text-slate-700 hover:bg-blue-50/70 hover:text-[#2563EB] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
              exact-active-class="is-active !bg-blue-50/80 !text-[#2563EB] !font-semibold"
              @click="closeMobileMenu"
            >
              <span class="mobile-nav-link-text relative inline-block pb-0.5">{{ link.name }}</span>
            </router-link>
          </nav>

          <div class="h-px bg-slate-100 my-2.5"></div>

          <template v-if="!isLoggedIn">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 pt-1">
              <router-link
                to="/login"
                class="min-h-[46px] inline-flex items-center justify-center text-sm sm:text-[15px] font-semibold text-slate-700 bg-white border border-slate-200 hover:border-slate-300 hover:bg-slate-50 hover:text-[#2563EB] px-5 py-2.5 rounded-xl transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/40"
                @click="closeMobileMenu"
              >
                Login
              </router-link>
              <router-link
                to="/register"
                class="min-h-[46px] inline-flex items-center justify-center text-sm sm:text-[15px] font-semibold text-white bg-[#2563EB] hover:bg-[#1E40AF] active:scale-[0.99] px-5 py-2.5 rounded-xl shadow-sm transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB]/50 focus-visible:ring-offset-1"
                @click="closeMobileMenu"
              >
                Register
              </router-link>
            </div>
          </template>

          <template v-else>
            <div class="flex flex-col gap-1">
              <router-link
                :to="`/${rolePrefix}/dashboard`"
                class="min-h-[44px] flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-[15px] font-medium text-slate-700 hover:bg-blue-50/70 hover:text-[#2563EB] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
                @click="closeMobileMenu"
              >
                <LayoutDashboard class="w-5 h-5 text-slate-400 shrink-0" aria-hidden="true" />
                <span>Dashboard</span>
              </router-link>
              <router-link
                :to="`/${rolePrefix}/profile`"
                class="min-h-[44px] flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-[15px] font-medium text-slate-700 hover:bg-blue-50/70 hover:text-[#2563EB] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-[#2563EB]/40"
                @click="closeMobileMenu"
              >
                <User class="w-5 h-5 text-slate-400 shrink-0" aria-hidden="true" />
                <span>Profile</span>
              </router-link>
              <button
                type="button"
                @click="handleLogout"
                class="min-h-[44px] flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-[15px] font-medium text-red-600 hover:bg-red-50 w-full text-left transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-red-400/40"
              >
                <LogOut class="w-5 h-5 shrink-0" aria-hidden="true" />
                <span>Logout</span>
              </button>
            </div>
          </template>
        </div>
      </div>
    </transition>

    <!-- Click/Tap-Outside Backdrop for Mobile Menu -->
    <Teleport to="body">
      <transition name="backdrop-fade">
        <div
          v-if="isMobileMenuOpen"
          class="fixed inset-0 z-40 bg-slate-900/25 lg:hidden"
          aria-hidden="true"
          @click="closeMobileMenu"
        ></div>
      </transition>
    </Teleport>
  </header>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'
import {
  ShieldCheck, Menu, X, Bell, User,
  LogOut, LayoutDashboard, ChevronDown
} from 'lucide-vue-next'

const router = useRouter()
const route = useRoute()

// Refs & State
const headerRef = ref(null)
const profileRef = ref(null)
const mobileMenuButtonRef = ref(null)
const isScrolled = ref(false)
const isMobileMenuOpen = ref(false)
const isProfileDropdownOpen = ref(false)
const isLoggedIn = ref(false)
const currentUser = ref(null)

const checkAuthState = () => {
  const token = localStorage.getItem('token')
  const storedUser = localStorage.getItem('user')
  isLoggedIn.value = !!token
  try {
    currentUser.value = storedUser ? JSON.parse(storedUser) : null
  } catch (err) {
    currentUser.value = null
  }
}

const rolePrefix = computed(() => {
  switch (currentUser.value?.role) {
    case 'Admin':
    case 'Administrator': return 'admin'
    case 'Officer': return 'officer'
    case 'Worker': return 'worker'
    default: return 'citizen'
  }
})

// Navigation configuration
const navLinks = [
  { name: 'Home', path: '/' },
  { name: 'About', path: '/about' },
  { name: 'Services', path: '/services' },
  { name: 'How It Works', path: '/how-it-works' },
  { name: 'FAQs', path: '/faq' },
  { name: 'Contact', path: '/contact' }
]

// Methods
const handleScroll = () => {
  isScrolled.value = window.scrollY > 20
}

const handleResize = () => {
  if (window.innerWidth >= 1024 && isMobileMenuOpen.value) {
    isMobileMenuOpen.value = false
  }
}

const toggleMobileMenu = () => {
  isProfileDropdownOpen.value = false
  isMobileMenuOpen.value = !isMobileMenuOpen.value
}

const closeMobileMenu = () => {
  isMobileMenuOpen.value = false
}

const toggleProfileDropdown = () => {
  isMobileMenuOpen.value = false
  isProfileDropdownOpen.value = !isProfileDropdownOpen.value
}

const isEventInside = (el, event) => {
  if (!el) return false
  const path = typeof event.composedPath === 'function' ? event.composedPath() : []
  return path.length > 0 ? path.includes(el) : el.contains(event.target)
}

const handleDocumentClick = (event) => {
  if (isProfileDropdownOpen.value && !isEventInside(profileRef.value, event)) {
    isProfileDropdownOpen.value = false
  }
  if (
    isMobileMenuOpen.value &&
    !isEventInside(headerRef.value, event) &&
    !isEventInside(mobileMenuButtonRef.value, event)
  ) {
    isMobileMenuOpen.value = false
  }
}

const handleKeydown = (event) => {
  if (event.key === 'Escape') {
    isProfileDropdownOpen.value = false
    isMobileMenuOpen.value = false
  }
}

const handleLogout = async () => {
  const token = localStorage.getItem('token')
  const refreshToken = localStorage.getItem('refresh_token')

  if (token) {
    try {
      await axios.post(
        'http://127.0.0.1:5000/api/logout',
        { refresh_token: refreshToken },
        { headers: { Authorization: `Bearer ${token}` } }
      )
    } catch (err) {
      // Ignore — we clear local state below no matter what.
    }
  }

  localStorage.removeItem('token')
  localStorage.removeItem('refresh_token')
  localStorage.removeItem('user')

  isLoggedIn.value = false
  currentUser.value = null
  isProfileDropdownOpen.value = false
  isMobileMenuOpen.value = false

  router.push('/login')
}

onMounted(() => {
  handleScroll()
  window.addEventListener('scroll', handleScroll, { passive: true })
  window.addEventListener('resize', handleResize, { passive: true })
  document.addEventListener('click', handleDocumentClick)
  document.addEventListener('keydown', handleKeydown)
  checkAuthState()
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
  window.removeEventListener('resize', handleResize)
  document.removeEventListener('click', handleDocumentClick)
  document.removeEventListener('keydown', handleKeydown)
})

watch(() => route.fullPath, () => {
  checkAuthState()
  isMobileMenuOpen.value = false
  isProfileDropdownOpen.value = false
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

header {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* Valid cross-browser mobile drawer height (supports dynamic mobile viewports) */
.mobile-drawer {
  max-height: calc(100vh - 64px);
  max-height: calc(100dvh - 64px);
  overscroll-behavior: contain;
  -webkit-overflow-scrolling: touch;
}

/* Animated gradient hover / active underline for desktop navbar links */
.nav-link::after {
  content: '';
  position: absolute;
  left: 0.75rem;
  right: 0.75rem;
  bottom: 0.2rem;
  height: 2px;
  border-radius: 9999px;
  background: linear-gradient(90deg, #1E40AF 0%, #2563EB 60%, #3B82F6 100%);
  transform: scaleX(0);
  transform-origin: left center;
  transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1);
  pointer-events: none;
}

.nav-link-login::after {
  left: 0.875rem;
  right: 0.875rem;
}

.nav-link:hover::after,
.nav-link:focus-visible::after,
.nav-link.is-active::after,
.nav-link.router-link-exact-active::after {
  transform: scaleX(1);
}

/* Matching subtle underline on mobile drawer nav labels */
.mobile-nav-link-text::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 2px;
  border-radius: 9999px;
  background: linear-gradient(90deg, #1E40AF 0%, #2563EB 60%, #3B82F6 100%);
  transform: scaleX(0);
  transform-origin: left center;
  transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1);
  pointer-events: none;
}

.mobile-nav-link:hover .mobile-nav-link-text::after,
.mobile-nav-link:focus-visible .mobile-nav-link-text::after,
.mobile-nav-link.is-active .mobile-nav-link-text::after,
.mobile-nav-link.router-link-exact-active .mobile-nav-link-text::after {
  transform: scaleX(1);
}

.slide-down-enter-active,
.slide-down-leave-active {
  transition: opacity 0.24s ease, transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  transform-origin: top;
}

.slide-down-enter-from,
.slide-down-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}

.backdrop-fade-enter-active,
.backdrop-fade-leave-active {
  transition: opacity 0.2s ease;
}

.backdrop-fade-enter-from,
.backdrop-fade-leave-to {
  opacity: 0;
}

.dropdown-enter-active,
.dropdown-leave-active {
  transition: opacity 0.18s ease, transform 0.18s cubic-bezier(0.22, 1, 0.36, 1);
  transform-origin: top right;
}

.dropdown-enter-from,
.dropdown-leave-to {
  opacity: 0;
  transform: translateY(-6px) scale(0.97);
}
</style>