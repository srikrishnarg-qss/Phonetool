<template>
  <div class="page-container">
    <!-- Header -->
    <div class="flex items-center gap-3 mb-6 animate-fade-in">
      <router-link to="/phonetool/teams" class="text-gray-400 hover:text-white transition-colors">
        <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <polyline points="15 18 9 12 15 6" />
        </svg>
      </router-link>
      <h1 class="text-2xl font-bold text-white">{{ decodedDepartment }}</h1>
      <span v-if="teamMembers.length" class="text-sm text-gray-500">
        ({{ teamMembers.length }} members)
      </span>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="grid gap-3">
      <div v-for="i in 5" :key="i" class="skeleton h-24 rounded-2xl"></div>
    </div>

    <!-- Members -->
    <div v-else-if="teamMembers.length" class="grid gap-3">
      <EmployeeCard
        v-for="(emp, idx) in teamMembers"
        :key="emp.employee_id"
        :employee="emp"
        :index="idx"
      />
    </div>

    <!-- Empty -->
    <div v-else class="empty-state">
      <p class="text-4xl mb-3">👥</p>
      <p class="text-lg font-medium text-gray-300">No members in this department</p>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, watch } from "vue";
import { useDepartments } from "@/composables/usePhoneTool";
import EmployeeCard from "@/components/EmployeeCard.vue";

const props = defineProps({
  department: { type: String, required: true },
});

const decodedDepartment = computed(() => decodeURIComponent(props.department));
const { fetchTeamMembers, teamMembers, loading } = useDepartments();

onMounted(() => fetchTeamMembers(decodedDepartment.value));

watch(() => props.department, (newDept) => {
  fetchTeamMembers(decodeURIComponent(newDept));
});
</script>
