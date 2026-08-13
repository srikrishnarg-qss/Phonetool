<template>
  <div class="page-container">
    <h1 class="text-2xl font-bold text-white mb-6 animate-fade-in">📍 Office Locations</h1>

    <!-- Loading -->
    <div v-if="loading" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <div v-for="i in 3" :key="i" class="skeleton h-56 rounded-2xl"></div>
    </div>

    <!-- Locations grid -->
    <div v-else-if="locations.length" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
      <div
        v-for="(loc, idx) in locations"
        :key="loc.location_id"
        class="glass-card-hover overflow-hidden animate-fade-in cursor-pointer"
        :style="{ animationDelay: `${idx * 80}ms` }"
        @click="selectedLocation = loc"
      >
        <!-- Floor plan image or gradient placeholder -->
        <div class="h-32 relative overflow-hidden">
          <img
            v-if="loc.floor_plan_image"
            :src="loc.floor_plan_image"
            class="w-full h-full object-cover"
          />
          <div v-else class="w-full h-full bg-gradient-to-br from-teal-600/20 to-navy-800/40 flex items-center justify-center">
            <span class="text-4xl">🏢</span>
          </div>
          <div class="absolute inset-0 bg-gradient-to-t from-navy-950/80 to-transparent"></div>
          <div class="absolute bottom-3 left-4">
            <p class="text-white font-semibold text-sm">{{ loc.location_name }}</p>
            <p class="text-xs text-gray-300">{{ loc.city }}, {{ loc.country }}</p>
          </div>
        </div>

        <div class="p-4">
          <p v-if="loc.address" class="text-xs text-gray-400 mb-3 line-clamp-2">{{ loc.address }}</p>
          <div class="flex items-center justify-between text-sm">
            <span class="text-gray-400">
              <span class="text-white font-semibold">{{ loc.employee_count }}</span> employees
            </span>
            <span v-if="loc.total_floors" class="text-gray-500 text-xs">
              {{ loc.total_floors }} floor{{ loc.total_floors > 1 ? 's' : '' }}
            </span>
          </div>
        </div>
      </div>
    </div>

    <!-- Empty -->
    <div v-else class="empty-state">
      <p class="text-4xl mb-3">📍</p>
      <p class="text-lg font-medium text-gray-300">No office locations configured</p>
      <p class="text-sm mt-1">Add Office Location records in the Frappe Desk</p>
    </div>

    <!-- Location detail modal -->
    <transition
      enter-active-class="transition ease-out duration-200"
      enter-from-class="opacity-0"
      enter-to-class="opacity-100"
      leave-active-class="transition ease-in duration-150"
      leave-from-class="opacity-100"
      leave-to-class="opacity-0"
    >
      <div
        v-if="selectedLocation"
        class="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm flex items-center justify-center p-4"
        @click.self="selectedLocation = null"
      >
        <div class="glass-card max-w-lg w-full p-6 animate-slide-up">
          <div class="flex items-start justify-between mb-4">
            <div>
              <h2 class="text-xl font-bold text-white">{{ selectedLocation.location_name }}</h2>
              <p class="text-sm text-gray-400">{{ selectedLocation.city }}, {{ selectedLocation.country }}</p>
            </div>
            <button
              @click="selectedLocation = null"
              class="text-gray-500 hover:text-white transition-colors"
            >
              ✕
            </button>
          </div>

          <p v-if="selectedLocation.address" class="text-sm text-gray-300 mb-4">{{ selectedLocation.address }}</p>

          <div v-if="selectedLocation.floor_plan_image" class="rounded-xl overflow-hidden border border-white/10 mb-4">
            <img :src="selectedLocation.floor_plan_image" alt="Floor plan" class="w-full" />
          </div>

          <div class="grid grid-cols-2 gap-3 text-sm">
            <div class="bg-white/5 rounded-lg p-3 text-center">
              <p class="text-lg font-bold gradient-text">{{ selectedLocation.employee_count }}</p>
              <p class="text-xs text-gray-500">Employees</p>
            </div>
            <div class="bg-white/5 rounded-lg p-3 text-center">
              <p class="text-lg font-bold gradient-text">{{ selectedLocation.total_floors || '—' }}</p>
              <p class="text-xs text-gray-500">Floors</p>
            </div>
          </div>

          <div v-if="selectedLocation.latitude && selectedLocation.longitude" class="mt-4 text-xs text-gray-500">
            📌 {{ selectedLocation.latitude }}, {{ selectedLocation.longitude }}
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useLocations } from "@/composables/usePhoneTool";

const { fetchLocations, locations, loading } = useLocations();
const selectedLocation = ref(null);

onMounted(() => fetchLocations());
</script>
