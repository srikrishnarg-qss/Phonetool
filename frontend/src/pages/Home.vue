<template>
  <div class="page-container">
    <!-- Hero Section -->
    <section class="text-center py-12 md:py-20 animate-fade-in">
      <h1 class="text-4xl md:text-6xl font-extrabold tracking-tight">
        Find your <span class="gradient-text">people</span>
      </h1>
      <p class="mt-4 text-lg text-gray-400 max-w-xl mx-auto">
        Search the company directory, explore teams, and connect with colleagues.
      </p>

      <!-- Hero search -->
      <div class="mt-8 max-w-2xl mx-auto relative">
        <svg xmlns="http://www.w3.org/2000/svg" class="absolute left-5 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="11" cy="11" r="8" /><line x1="21" y1="21" x2="16.65" y2="16.65" />
        </svg>
        <input
          id="hero-search-input"
          v-model="searchQuery"
          @keydown.enter="goToSearch"
          type="text"
          placeholder="Search by name, department, skill, or location..."
          class="search-input pl-14 py-4 text-lg rounded-2xl glow-teal"
        />
        <button
          @click="goToSearch"
          class="absolute right-3 top-1/2 -translate-y-1/2 px-5 py-2 bg-gradient-to-r from-teal-500 to-teal-600 text-white text-sm font-medium rounded-xl hover:from-teal-400 hover:to-teal-500 transition-all duration-200 shadow-lg shadow-teal-500/20"
        >
          Search
        </button>
      </div>
    </section>

    <!-- Quick Stats -->
    <section class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-12 animate-slide-up" style="animation-delay: 200ms">
      <div class="stat-card">
        <div class="stat-value">{{ stats.total_employees }}</div>
        <div class="stat-label">Employees</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.total_departments }}</div>
        <div class="stat-label">Departments</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.total_locations }}</div>
        <div class="stat-label">Offices</div>
      </div>
      <div class="stat-card">
        <div class="stat-value gradient-text-amber">{{ stats.new_joiners_this_month }}</div>
        <div class="stat-label">New This Month</div>
      </div>
    </section>

    <!-- Two-column: Celebrations + Quick Links -->
    <div class="grid md:grid-cols-2 gap-6">
      <!-- Upcoming Celebrations -->
      <section class="animate-slide-up" style="animation-delay: 300ms">
        <div class="flex items-center justify-between mb-4">
          <h2 class="section-header mb-0">🎂 Celebrations This Week</h2>
          <router-link to="/phonetool/celebrations" class="text-sm text-teal-400 hover:text-teal-300 transition-colors">
            View all →
          </router-link>
        </div>
        <div class="space-y-3">
          <template v-if="loadingCelebrations">
            <div v-for="i in 3" :key="i" class="skeleton h-16 rounded-xl"></div>
          </template>
          <template v-else-if="recentCelebrations.length">
            <CelebrationCard
              v-for="(item, idx) in recentCelebrations"
              :key="item.employee_id"
              :employee="item"
              :type="item._type"
              :index="idx"
            />
          </template>
          <div v-else class="glass-card p-8 text-center text-gray-500">
            <p class="text-2xl mb-2">🎈</p>
            <p>No celebrations coming up this week</p>
          </div>
        </div>
      </section>

      <!-- Quick Links -->
      <section class="animate-slide-up" style="animation-delay: 400ms">
        <h2 class="section-header">Quick Links</h2>
        <div class="grid grid-cols-2 gap-3">
          <router-link
            v-for="link in quickLinks"
            :key="link.to"
            :to="link.to"
            class="glass-card-hover p-5 flex flex-col items-center text-center group"
          >
            <div :class="[
              'w-12 h-12 rounded-xl flex items-center justify-center text-2xl mb-3',
              link.bgClass,
            ]">
              {{ link.emoji }}
            </div>
            <span class="text-sm font-medium text-gray-300 group-hover:text-white transition-colors">
              {{ link.label }}
            </span>
          </router-link>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useQuickStats, useCelebrations } from "@/composables/usePhoneTool";
import CelebrationCard from "@/components/CelebrationCard.vue";

const router = useRouter();
const searchQuery = ref("");

// Stats
const { fetchStats, stats } = useQuickStats();

// Celebrations
const { fetchCelebrations, birthdays, anniversaries, loading: loadingCelebrations } = useCelebrations();

const recentCelebrations = computed(() => {
  const bdays = (birthdays.value || [])
    .filter((b) => b.days_until <= 7)
    .map((b) => ({ ...b, _type: "birthday" }));
  const annis = (anniversaries.value || [])
    .filter((a) => a.days_until <= 7)
    .map((a) => ({ ...a, _type: "anniversary" }));
  return [...bdays, ...annis]
    .sort((a, b) => a.days_until - b.days_until)
    .slice(0, 5);
});

const quickLinks = [
  { to: "/phonetool/search", label: "Search People", emoji: "🔍", bgClass: "bg-teal-500/15" },
  { to: "/phonetool/org-chart", label: "Org Chart", emoji: "🌳", bgClass: "bg-emerald-500/15" },
  { to: "/phonetool/teams", label: "Browse Teams", emoji: "👥", bgClass: "bg-blue-500/15" },
  { to: "/phonetool/locations", label: "Office Map", emoji: "📍", bgClass: "bg-amber-500/15" },
];

function goToSearch() {
  if (searchQuery.value.trim()) {
    router.push({ path: "/phonetool/search", query: { q: searchQuery.value.trim() } });
  }
}

onMounted(() => {
  fetchStats().catch(() => {});
  fetchCelebrations(7).catch(() => {});
});
</script>
