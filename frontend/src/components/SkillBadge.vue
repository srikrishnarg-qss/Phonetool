<template>
  <span :class="badgeClass">
    {{ skill.skill_name }}
    <span v-if="showProficiency" class="ml-1 opacity-60">· {{ skill.proficiency }}</span>
  </span>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  skill: {
    type: Object,
    required: true,
  },
  showProficiency: {
    type: Boolean,
    default: false,
  },
});

const badgeClass = computed(() => {
  const base = "skill-badge";
  const level = (props.skill.proficiency || "").toLowerCase();
  const variants = {
    beginner: "skill-badge-beginner",
    intermediate: "skill-badge-intermediate",
    advanced: "skill-badge-advanced",
    expert: "skill-badge-expert",
  };
  return `${base} ${variants[level] || ""}`;
});
</script>
