<template>
  <div class="page-container">
    <h1 class="text-2xl font-bold text-white mb-6 animate-fade-in">Teams & Departments</h1>

    <!-- Loading -->
    <div v-if="loading" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <div v-for="i in 6" :key="i" class="skeleton h-40 rounded-2xl"></div>
    </div>

    <!-- Departments grid -->
    <div v-else-if="departments.length" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <router-link
        v-for="(dept, idx) in departments"
        :key="dept.department"
        :to="`/phonetool/teams/${encodeURIComponent(dept.department)}`"
        class="glass-card-hover p-5 group animate-fade-in"
        :style="{ animationDelay: `${idx * 50}ms` }"
      >
        <!-- Header -->
        <div class="flex items-start justify-between mb-3">
          <div>
            <h3 class="text-base font-semibold text-white group-hover:text-teal-300 transition-colors">
              {{ dept.department }}
            </h3>
            <p class="text-xs text-gray-500 mt-0.5">{{ dept.company }}</p>
          </div>
          <span class="text-2xl font-bold gradient-text">{{ dept.employee_count }}</span>
        </div>

        <!-- Department head -->
        <div v-if="dept.head_name" class="flex items-center gap-2 mt-3 pt-3 border-t border-white/5">
          <img
            v-if="dept.head_image"
            :src="dept.head_image"
            class="avatar avatar-sm"
          />
          <div v-else class="avatar avatar-sm bg-gradient-to-br from-teal-500 to-navy-600 flex items-center justify-center text-xs font-bold text-white">
            {{ (dept.head_name || '')[0] }}
          </div>
          <div>
            <p class="text-xs font-medium text-gray-300">{{ dept.head_name }}</p>
            <p class="text-xs text-gray-500">{{ dept.head_designation }}</p>
          </div>
        </div>

        <!-- Arrow -->
        <div class="flex justify-end mt-3">
          <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4 text-gray-600 group-hover:text-teal-400 group-hover:translate-x-1 transition-all duration-200" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="9 18 15 12 9 6" />
          </svg>
        </div>
      </router-link>
    </div>

    <!-- Empty -->
    <div v-else class="empty-state">
      <p class="text-4xl mb-3">👥</p>
      <p class="text-lg font-medium text-gray-300">No departments found</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from "vue";
import { useDepartments } from "@/composables/usePhoneTool";

const { fetchDepartments, departments, loading } = useDepartments();

onMounted(() => fetchDepartments());
</script>
