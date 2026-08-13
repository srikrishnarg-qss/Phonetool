<template>
  <router-link
    :to="`/phonetool/profile/${employee.employee_id}`"
    class="glass-card-hover p-5 block group animate-fade-in"
    :style="{ animationDelay: `${index * 50}ms` }"
  >
    <div class="flex items-start gap-4">
      <!-- Avatar -->
      <div class="relative flex-shrink-0">
        <img
          v-if="employee.image"
          :src="employee.image"
          :alt="employee.employee_name"
          class="avatar avatar-lg group-hover:border-teal-500/30 transition-colors duration-300"
        />
        <div
          v-else
          class="avatar avatar-lg bg-gradient-to-br from-teal-500 to-navy-600 flex items-center justify-center text-xl font-bold text-white"
        >
          {{ initials }}
        </div>
        <!-- Online indicator (visual only) -->
        <div class="absolute -bottom-0.5 -right-0.5 w-4 h-4 bg-emerald-500 rounded-full border-2 border-navy-950"></div>
      </div>

      <!-- Info -->
      <div class="flex-1 min-w-0">
        <h3 class="text-base font-semibold text-white group-hover:text-teal-300 transition-colors duration-200 truncate">
          {{ employee.nickname || employee.employee_name }}
        </h3>
        <p class="text-sm text-gray-400 truncate mt-0.5">
          {{ employee.designation || "Team Member" }}
        </p>
        <div class="flex items-center gap-3 mt-2 text-xs text-gray-500">
          <span v-if="employee.department" class="flex items-center gap-1">
            <svg xmlns="http://www.w3.org/2000/svg" class="w-3 h-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" /><circle cx="9" cy="7" r="4" />
            </svg>
            {{ employee.department }}
          </span>
          <span v-if="employee.office_location" class="flex items-center gap-1">
            <svg xmlns="http://www.w3.org/2000/svg" class="w-3 h-3" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" /><circle cx="12" cy="10" r="3" />
            </svg>
            {{ employee.office_location }}
          </span>
        </div>
      </div>

      <!-- Arrow indicator -->
      <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5 text-gray-600 group-hover:text-teal-400 group-hover:translate-x-1 transition-all duration-200 flex-shrink-0 mt-1" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="9 18 15 12 9 6" />
      </svg>
    </div>
  </router-link>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  employee: {
    type: Object,
    required: true,
  },
  index: {
    type: Number,
    default: 0,
  },
});

const initials = computed(() => {
  const name = props.employee.employee_name || "";
  return name
    .split(" ")
    .map((w) => w[0])
    .join("")
    .toUpperCase()
    .slice(0, 2);
});
</script>
