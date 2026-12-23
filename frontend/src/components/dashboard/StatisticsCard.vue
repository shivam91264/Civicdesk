<template>
  <article
    class="group relative flex flex-col h-full min-w-0 overflow-hidden bg-white p-4 sm:p-5 lg:p-6 rounded-2xl border border-slate-200/80 shadow-[0_1px_3px_rgba(15,23,42,0.05),0_10px_28px_-20px_rgba(15,23,42,0.12)] transition-all duration-200 ease-out hover:border-blue-300/75 hover:shadow-[0_14px_30px_-14px_rgba(15,23,42,0.16)] hover:-translate-y-0.5 motion-reduce:transition-none motion-reduce:hover:translate-y-0 font-sans"
  >
    <!-- Subtle Hover Top Accent Hairline -->
    <div
      class="absolute top-0 inset-x-0 h-[2.5px] bg-gradient-to-r from-[#1E40AF] via-[#2563EB] to-[#3B82F6] opacity-0 group-hover:opacity-100 transition-opacity duration-200 motion-reduce:transition-none pointer-events-none"
      aria-hidden="true"
    ></div>

    <!-- Subtle Ambient Corner Glow -->
    <div
      class="absolute -top-10 -right-10 w-24 h-24 rounded-full bg-slate-100/70 group-hover:bg-blue-50/90 blur-2xl transition-colors duration-300 motion-reduce:transition-none pointer-events-none"
      aria-hidden="true"
    ></div>

    <!-- Top Row: Icon & Trend Badge -->
    <div class="relative z-10 flex flex-wrap items-start justify-between gap-2 sm:gap-3 mb-3.5 sm:mb-5 min-w-0">
      <div
        :class="[
          'w-10 h-10 sm:w-11 sm:h-11 lg:w-12 lg:h-12 rounded-xl ring-1 ring-inset ring-slate-900/[0.06] flex items-center justify-center shrink-0 shadow-[0_1px_2px_rgba(15,23,42,0.04)] transition-transform duration-200 ease-out group-hover:scale-105 motion-reduce:transition-none motion-reduce:group-hover:scale-100',
          iconBg || 'bg-slate-100'
        ]"
      >
        <component
          v-if="icon"
          :is="icon"
          :class="[
            'w-5 h-5 sm:w-[22px] sm:h-[22px] lg:w-6 lg:h-6 shrink-0',
            iconColor || 'text-slate-600'
          ]"
          aria-hidden="true"
        />
      </div>

      <span
        v-if="trend"
        class="inline-flex items-center max-w-full px-2 sm:px-2.5 py-1 rounded-full bg-slate-50/90 group-hover:bg-white ring-1 ring-inset ring-slate-200/80 text-[10px] sm:text-[11px] font-bold text-slate-500 uppercase tracking-[0.06em] leading-tight break-words text-left sm:text-right transition-colors duration-200 motion-reduce:transition-none"
      >
        {{ trend }}
      </span>
    </div>

    <!-- Metric Content -->
    <div class="relative z-10 min-w-0">
      <h3 class="text-2xl sm:text-3xl lg:text-[32px] font-extrabold text-slate-900 group-hover:text-[#0F172A] tracking-[-0.025em] leading-[1.1] tabular-nums break-words">
        {{ count }}
      </h3>
      <p class="text-xs sm:text-sm font-medium text-slate-500 group-hover:text-slate-600 leading-snug mt-1.5 break-words transition-colors duration-200 motion-reduce:transition-none">
        {{ title }}
      </p>
    </div>
  </article>
</template>

<script setup>
defineProps({
  title: String,
  count: [String, Number],
  trend: String,
  icon: Object,
  iconBg: String,
  iconColor: String
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-sans {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}
</style>