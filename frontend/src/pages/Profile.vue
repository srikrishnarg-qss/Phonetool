<template>
  <div class="page-container">
    <!-- Loading skeleton -->
    <div v-if="loading" class="animate-pulse">
      <div class="skeleton h-64 rounded-2xl mb-6"></div>
      <div class="grid md:grid-cols-2 gap-6">
        <div class="skeleton h-48 rounded-2xl"></div>
        <div class="skeleton h-48 rounded-2xl"></div>
      </div>
    </div>

    <!-- Profile content -->
    <template v-else-if="profile">
      <!-- Hero Card -->
      <section class="glass-card overflow-hidden mb-6 animate-fade-in">
        <!-- Gradient banner -->
        <div class="h-32 bg-gradient-to-r from-teal-600/30 via-navy-700/30 to-amber-600/20 relative">
          <div class="absolute inset-0 bg-gradient-to-t from-navy-950/80 to-transparent"></div>
        </div>

        <div class="px-6 pb-6 -mt-16 relative">
          <div class="flex flex-col md:flex-row md:items-end gap-5">
            <!-- Avatar -->
            <div class="flex-shrink-0">
              <img
                v-if="profile.image"
                :src="profile.image"
                :alt="profile.employee_name"
                class="avatar avatar-xl border-4 border-navy-950 shadow-xl"
              />
              <div
                v-else
                class="avatar avatar-xl bg-gradient-to-br from-teal-500 to-navy-600 flex items-center justify-center text-3xl font-bold text-white border-4 border-navy-950 shadow-xl"
              >
                {{ initials }}
              </div>
            </div>

            <!-- Name & title -->
            <div class="flex-1">
              <h1 class="text-2xl md:text-3xl font-bold text-white">
                {{ profile.nickname || profile.employee_name }}
                <span v-if="profile.nickname" class="text-lg font-normal text-gray-400">
                  ({{ profile.employee_name }})
                </span>
              </h1>
              <p class="text-teal-400 font-medium mt-0.5">{{ profile.designation }}</p>
              <div class="flex flex-wrap items-center gap-3 mt-2 text-sm text-gray-400">
                <span v-if="profile.department" class="flex items-center gap-1">
                  <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/></svg>
                  {{ profile.department }}
                </span>
                <span v-if="profile.office_location" class="flex items-center gap-1">
                  <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
                  {{ profile.office_location }}
                  <span v-if="profile.floor">(Floor {{ profile.floor }})</span>
                </span>
                <span v-if="profile.pronouns" class="flex items-center gap-1 text-gray-500">
                  {{ profile.pronouns }}
                </span>
                <span v-if="profile.timezone" class="flex items-center gap-1 text-gray-500">
                  🕐 {{ profile.timezone }}
                </span>
              </div>
            </div>
          </div>

          <!-- Contact actions -->
          <div class="flex flex-wrap gap-2 mt-5">
            <a
              v-if="profile.company_email"
              :href="`mailto:${profile.company_email}`"
              class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-teal-500/15 text-teal-300 text-sm font-medium hover:bg-teal-500/25 border border-teal-500/20 transition-all duration-200"
            >
              <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              Email
            </a>
            <a
              v-if="profile.cell_phone"
              :href="`tel:${profile.cell_phone}`"
              class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-blue-500/15 text-blue-300 text-sm font-medium hover:bg-blue-500/25 border border-blue-500/20 transition-all duration-200"
            >
              <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
              Call
            </a>
            <a
              v-if="profile.slack_handle"
              :href="`#`"
              class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-purple-500/15 text-purple-300 text-sm font-medium hover:bg-purple-500/25 border border-purple-500/20 transition-all duration-200"
            >
              💬 {{ profile.slack_handle }}
            </a>
            <a
              v-if="profile.github_handle"
              :href="`https://github.com/${profile.github_handle}`"
              target="_blank"
              class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-gray-500/15 text-gray-300 text-sm font-medium hover:bg-gray-500/25 border border-gray-500/20 transition-all duration-200"
            >
              GitHub
            </a>
            <a
              v-if="profile.linkedin_url"
              :href="profile.linkedin_url"
              target="_blank"
              class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-sky-500/15 text-sky-300 text-sm font-medium hover:bg-sky-500/25 border border-sky-500/20 transition-all duration-200"
            >
              LinkedIn
            </a>
          </div>
        </div>
      </section>

      <!-- Grid: Bio + Org -->
      <div class="grid md:grid-cols-2 gap-6 mb-6">
        <!-- About -->
        <section class="glass-card p-6 animate-slide-up" style="animation-delay: 100ms">
          <h2 class="text-lg font-semibold text-white mb-3">About</h2>
          <p v-if="profile.bio" class="text-gray-300 leading-relaxed">{{ profile.bio }}</p>
          <p v-else class="text-gray-500 italic">No bio added yet</p>

          <div v-if="profile.fun_fact" class="mt-4 p-3 rounded-xl bg-amber-500/10 border border-amber-500/15">
            <p class="text-xs text-amber-400 font-medium mb-1">✨ Fun Fact</p>
            <p class="text-sm text-amber-200">{{ profile.fun_fact }}</p>
          </div>
        </section>

        <!-- Org Context -->
        <section class="glass-card p-6 animate-slide-up" style="animation-delay: 200ms">
          <h2 class="text-lg font-semibold text-white mb-3">Organization</h2>

          <!-- Manager -->
          <div v-if="profile.reports_to" class="mb-4">
            <p class="text-xs text-gray-500 uppercase tracking-wider mb-2">Reports To</p>
            <router-link
              :to="`/phonetool/profile/${profile.reports_to}`"
              class="flex items-center gap-3 p-3 rounded-xl bg-white/5 hover:bg-white/10 border border-white/5 transition-colors group"
            >
              <img
                v-if="profile.reports_to_image"
                :src="profile.reports_to_image"
                class="avatar avatar-md"
              />
              <div v-else class="avatar avatar-md bg-gradient-to-br from-navy-500 to-navy-700 flex items-center justify-center text-sm font-bold text-white">
                {{ (profile.reports_to_name || '')[0] }}
              </div>
              <div>
                <p class="text-sm font-medium text-white group-hover:text-teal-300 transition-colors">
                  {{ profile.reports_to_name }}
                </p>
                <p class="text-xs text-gray-500">{{ profile.reports_to_designation }}</p>
              </div>
            </router-link>
          </div>

          <!-- Direct Reports -->
          <div v-if="profile.direct_reports && profile.direct_reports.length">
            <p class="text-xs text-gray-500 uppercase tracking-wider mb-2">
              Direct Reports ({{ profile.direct_reports.length }})
            </p>
            <div class="space-y-2 max-h-48 overflow-y-auto">
              <router-link
                v-for="report in profile.direct_reports"
                :key="report.employee_id"
                :to="`/phonetool/profile/${report.employee_id}`"
                class="flex items-center gap-3 p-2 rounded-lg hover:bg-white/5 transition-colors group"
              >
                <img
                  v-if="report.image"
                  :src="report.image"
                  class="avatar avatar-sm"
                />
                <div v-else class="avatar avatar-sm bg-gradient-to-br from-teal-500 to-navy-600 flex items-center justify-center text-xs font-bold text-white">
                  {{ (report.employee_name || '')[0] }}
                </div>
                <div>
                  <p class="text-sm text-gray-300 group-hover:text-white transition-colors">
                    {{ report.employee_name }}
                  </p>
                  <p class="text-xs text-gray-500">{{ report.designation }}</p>
                </div>
              </router-link>
            </div>
          </div>
          <p v-else class="text-sm text-gray-500">No direct reports</p>
        </section>
      </div>

      <!-- Skills -->
      <section v-if="profile.skills && profile.skills.length" class="glass-card p-6 mb-6 animate-slide-up" style="animation-delay: 300ms">
        <h2 class="text-lg font-semibold text-white mb-3">Skills & Expertise</h2>
        <div class="flex flex-wrap gap-2">
          <SkillBadge
            v-for="skill in profile.skills"
            :key="skill.skill_name"
            :skill="skill"
            :showProficiency="true"
          />
        </div>
      </section>

      <!-- Workspace Location -->
      <section v-if="profile.office_details" class="glass-card p-6 animate-slide-up" style="animation-delay: 400ms">
        <h2 class="text-lg font-semibold text-white mb-3">📍 Workspace</h2>
        <div class="grid md:grid-cols-2 gap-4">
          <div>
            <p class="text-white font-medium">{{ profile.office_details.location_name }}</p>
            <p class="text-sm text-gray-400 mt-1">{{ profile.office_details.address }}</p>
            <p class="text-sm text-gray-400">{{ profile.office_details.city }}, {{ profile.office_details.country }}</p>
            <div class="flex gap-4 mt-3 text-sm text-gray-300">
              <span v-if="profile.floor">Floor: <strong class="text-white">{{ profile.floor }}</strong></span>
              <span v-if="profile.desk_number">Desk: <strong class="text-white">{{ profile.desk_number }}</strong></span>
            </div>
          </div>
          <div v-if="profile.office_details.floor_plan_image" class="rounded-xl overflow-hidden border border-white/10">
            <img :src="profile.office_details.floor_plan_image" alt="Floor plan" class="w-full h-auto" />
          </div>
        </div>
      </section>
    </template>

    <!-- Error / Not Found -->
    <div v-else class="empty-state">
      <p class="text-4xl mb-3">😕</p>
      <p class="text-lg font-medium text-gray-300">Employee not found</p>
      <router-link to="/phonetool/search" class="mt-4 text-teal-400 hover:text-teal-300 text-sm">
        ← Back to search
      </router-link>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, watch } from "vue";
import { useEmployeeProfile } from "@/composables/usePhoneTool";
import SkillBadge from "@/components/SkillBadge.vue";

const props = defineProps({
  employeeId: { type: String, required: true },
});

const { fetchProfile, profile, loading } = useEmployeeProfile();

const initials = computed(() => {
  const name = profile.value?.employee_name || "";
  return name.split(" ").map((w) => w[0]).join("").toUpperCase().slice(0, 2);
});

onMounted(() => fetchProfile(props.employeeId));

watch(() => props.employeeId, (newId) => {
  if (newId) fetchProfile(newId);
});
</script>
