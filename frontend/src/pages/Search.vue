<template>
  <div class="page-container">
    <h1 class="text-2xl font-bold text-white mb-6 animate-fade-in">Search People</h1>

    <!-- Search bar + Filters -->
    <div class="glass-card p-6 mb-6 animate-slide-up">
      <!-- Search input -->
      <div class="relative mb-4">
        <svg xmlns="http://www.w3.org/2000/svg" class="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="11" cy="11" r="8" /><line x1="21" y1="21" x2="16.65" y2="16.65" />
        </svg>
        <input
          id="search-input"
          v-model="query"
          @input="debouncedSearch"
          type="text"
          placeholder="Search by name, department, skill..."
          class="search-input pl-12"
          autofocus
        />
        <span v-if="totalCount > 0" class="absolute right-4 top-1/2 -translate-y-1/2 text-xs text-gray-500">
          {{ totalCount }} result{{ totalCount !== 1 ? 's' : '' }}
        </span>
      </div>

      <!-- Filter pills -->
      <div class="flex flex-wrap gap-2">
        <select
          v-model="filterDepartment"
          @change="doSearch"
          class="bg-white/5 border border-white/10 rounded-lg px-3 py-1.5 text-sm text-gray-300 focus:outline-none focus:border-teal-500/50"
        >
          <option value="">All Departments</option>
          <option v-for="dept in departmentOptions" :key="dept" :value="dept">{{ dept }}</option>
        </select>

        <select
          v-model="filterLocation"
          @change="doSearch"
          class="bg-white/5 border border-white/10 rounded-lg px-3 py-1.5 text-sm text-gray-300 focus:outline-none focus:border-teal-500/50"
        >
          <option value="">All Locations</option>
          <option v-for="loc in locationOptions" :key="loc" :value="loc">{{ loc }}</option>
        </select>

        <input
          v-model="filterSkill"
          @input="debouncedSearch"
          type="text"
          placeholder="Filter by skill..."
          class="bg-white/5 border border-white/10 rounded-lg px-3 py-1.5 text-sm text-gray-300 placeholder-gray-500 focus:outline-none focus:border-teal-500/50 w-40"
        />

        <button
          v-if="hasActiveFilters"
          @click="clearFilters"
          class="text-xs text-gray-400 hover:text-white px-3 py-1.5 rounded-lg hover:bg-white/5 transition-colors"
        >
          ✕ Clear filters
        </button>
      </div>
    </div>

    <!-- Results -->
    <div v-if="loading" class="grid gap-3">
      <div v-for="i in 6" :key="i" class="skeleton h-24 rounded-2xl"></div>
    </div>

    <div v-else-if="results.length" class="grid gap-3">
      <EmployeeCard
        v-for="(emp, idx) in results"
        :key="emp.employee_id"
        :employee="emp"
        :index="idx"
      />

      <!-- Pagination -->
      <div v-if="totalCount > 20" class="flex justify-center gap-2 mt-6">
        <button
          :disabled="currentPage <= 1"
          @click="goToPage(currentPage - 1)"
          class="px-4 py-2 rounded-lg text-sm bg-white/5 border border-white/10 text-gray-300 hover:bg-white/10 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
        >
          ← Previous
        </button>
        <span class="px-4 py-2 text-sm text-gray-400">
          Page {{ currentPage }} of {{ totalPages }}
        </span>
        <button
          :disabled="currentPage >= totalPages"
          @click="goToPage(currentPage + 1)"
          class="px-4 py-2 rounded-lg text-sm bg-white/5 border border-white/10 text-gray-300 hover:bg-white/10 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
        >
          Next →
        </button>
      </div>
    </div>

    <!-- Empty state -->
    <div v-else-if="hasSearched" class="empty-state">
      <p class="text-4xl mb-3">🔍</p>
      <p class="text-lg font-medium text-gray-300">No results found</p>
      <p class="text-sm mt-1">Try adjusting your search or filters</p>
    </div>

    <!-- Initial state -->
    <div v-else class="empty-state">
      <p class="text-4xl mb-3">👆</p>
      <p class="text-lg font-medium text-gray-300">Start typing to search</p>
      <p class="text-sm mt-1">Find people by name, department, skill, or location</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from "vue";
import { useRoute } from "vue-router";
import { useEmployeeSearch, useDepartments, useLocations } from "@/composables/usePhoneTool";
import EmployeeCard from "@/components/EmployeeCard.vue";

const route = useRoute();

const query = ref("");
const filterDepartment = ref("");
const filterLocation = ref("");
const filterSkill = ref("");
const hasSearched = ref(false);

const { search, results, totalCount, currentPage, loading } = useEmployeeSearch();
const { fetchDepartments, departments } = useDepartments();
const { fetchLocations, locations } = useLocations();

const departmentOptions = computed(() =>
  (departments.value || []).map((d) => d.department)
);
const locationOptions = computed(() =>
  (locations.value || []).map((l) => l.location_name)
);
const totalPages = computed(() => Math.ceil(totalCount.value / 20));
const hasActiveFilters = computed(
  () => filterDepartment.value || filterLocation.value || filterSkill.value
);

let debounceTimer = null;
function debouncedSearch() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(doSearch, 300);
}

async function doSearch(page = 1) {
  hasSearched.value = true;
  await search({
    query: query.value,
    department: filterDepartment.value,
    location: filterLocation.value,
    skill: filterSkill.value,
    page: typeof page === "number" ? page : 1,
  });
}

function goToPage(page) {
  doSearch(page);
}

function clearFilters() {
  filterDepartment.value = "";
  filterLocation.value = "";
  filterSkill.value = "";
  doSearch();
}

onMounted(async () => {
  // Load filter options
  fetchDepartments().catch(() => {});
  fetchLocations().catch(() => {});

  // If query param is present, auto-search
  if (route.query.q) {
    query.value = route.query.q;
    doSearch();
  }
});
</script>
