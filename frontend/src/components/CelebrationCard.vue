<template>
  <div class="glass-card-hover p-4 animate-fade-in" :style="{ animationDelay: `${index * 80}ms` }">
    <div class="flex items-center gap-3">
      <img
        v-if="employee.image"
        :src="employee.image"
        :alt="employee.employee_name"
        class="avatar avatar-md"
      />
      <div
        v-else
        class="avatar avatar-md bg-gradient-to-br from-amber-400 to-amber-600 flex items-center justify-center text-sm font-bold text-white"
      >
        {{ initials }}
      </div>
      <div class="flex-1 min-w-0">
        <p class="text-sm font-medium text-white truncate">{{ employee.employee_name }}</p>
        <p class="text-xs text-gray-400 truncate">{{ employee.designation }}</p>
      </div>
      <div class="text-right flex-shrink-0">
        <p v-if="type === 'birthday'" class="text-lg">🎂</p>
        <p v-else class="text-lg">🎉</p>
        <p class="text-xs text-gray-500 mt-0.5">
          <span v-if="daysUntil === 0" class="text-amber-400 font-medium">Today!</span>
          <span v-else-if="daysUntil === 1">Tomorrow</span>
          <span v-else>In {{ daysUntil }}d</span>
        </p>
      </div>
    </div>
    <div v-if="type === 'anniversary' && employee.years_of_service" class="mt-2 text-xs text-gray-500">
      🏆 {{ employee.years_of_service }} year{{ employee.years_of_service !== 1 ? 's' : '' }} of service
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  employee: { type: Object, required: true },
  type: { type: String, default: "birthday" }, // 'birthday' or 'anniversary'
  index: { type: Number, default: 0 },
});

const initials = computed(() => {
  const name = props.employee.employee_name || "";
  return name.split(" ").map((w) => w[0]).join("").toUpperCase().slice(0, 2);
});

const daysUntil = computed(() => props.employee.days_until || 0);
</script>
