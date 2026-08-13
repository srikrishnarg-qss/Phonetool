<template>
  <div class="page-container">
    <h1 class="text-2xl font-bold text-white mb-6 animate-fade-in">🎂 Celebrations</h1>

    <!-- Time range toggle -->
    <div class="flex gap-2 mb-6 animate-slide-up">
      <button
        v-for="range in timeRanges"
        :key="range.days"
        @click="selectedRange = range.days; loadCelebrations()"
        :class="[
          'px-4 py-2 rounded-xl text-sm font-medium transition-all duration-200',
          selectedRange === range.days
            ? 'bg-teal-500/20 text-teal-300 border border-teal-500/30'
            : 'bg-white/5 text-gray-400 border border-white/10 hover:bg-white/10',
        ]"
      >
        {{ range.label }}
      </button>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="grid md:grid-cols-2 gap-6">
      <div v-for="i in 4" :key="i" class="skeleton h-24 rounded-2xl"></div>
    </div>

    <template v-else>
      <!-- Tab: Birthdays / Anniversaries -->
      <div class="flex gap-2 mb-4">
        <button
          @click="activeTab = 'birthdays'"
          :class="[
            'px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200',
            activeTab === 'birthdays' ? 'bg-amber-500/20 text-amber-300' : 'text-gray-400 hover:text-white',
          ]"
        >
          🎂 Birthdays ({{ birthdays.length }})
        </button>
        <button
          @click="activeTab = 'anniversaries'"
          :class="[
            'px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200',
            activeTab === 'anniversaries' ? 'bg-teal-500/20 text-teal-300' : 'text-gray-400 hover:text-white',
          ]"
        >
          🎉 Anniversaries ({{ anniversaries.length }})
        </button>
      </div>

      <!-- Birthdays -->
      <div v-if="activeTab === 'birthdays'">
        <div v-if="birthdays.length" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
          <CelebrationCard
            v-for="(emp, idx) in birthdays"
            :key="emp.employee_id"
            :employee="emp"
            type="birthday"
            :index="idx"
          />
        </div>
        <div v-else class="empty-state">
          <p class="text-4xl mb-3">🎂</p>
          <p class="text-lg font-medium text-gray-300">No upcoming birthdays</p>
          <p class="text-sm mt-1">in the next {{ selectedRange }} days</p>
        </div>
      </div>

      <!-- Anniversaries -->
      <div v-if="activeTab === 'anniversaries'">
        <div v-if="anniversaries.length" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
          <CelebrationCard
            v-for="(emp, idx) in anniversaries"
            :key="emp.employee_id"
            :employee="emp"
            type="anniversary"
            :index="idx"
          />
        </div>
        <div v-else class="empty-state">
          <p class="text-4xl mb-3">🎉</p>
          <p class="text-lg font-medium text-gray-300">No upcoming work anniversaries</p>
          <p class="text-sm mt-1">in the next {{ selectedRange }} days</p>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useCelebrations } from "@/composables/usePhoneTool";
import CelebrationCard from "@/components/CelebrationCard.vue";

const { fetchCelebrations, birthdays, anniversaries, loading } = useCelebrations();

const activeTab = ref("birthdays");
const selectedRange = ref(30);

const timeRanges = [
  { label: "This Week", days: 7 },
  { label: "This Month", days: 30 },
  { label: "Next 3 Months", days: 90 },
];

async function loadCelebrations() {
  await fetchCelebrations(selectedRange.value);
}

onMounted(() => loadCelebrations());
</script>
