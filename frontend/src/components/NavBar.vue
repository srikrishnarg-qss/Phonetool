<template>
  <nav class="fixed top-0 left-0 right-0 z-50 bg-navy-950/80 backdrop-blur-xl border-b border-white/5">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        <!-- Logo / Brand -->
        <router-link to="/phonetool" class="flex items-center gap-3 group">
          <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-teal-400 to-teal-600 flex items-center justify-center shadow-lg group-hover:shadow-teal-500/20 transition-shadow duration-300">
            <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" />
              <circle cx="9" cy="7" r="4" />
              <path d="M23 21v-2a4 4 0 0 0-3-3.87" />
              <path d="M16 3.13a4 4 0 0 1 0 7.75" />
            </svg>
          </div>
          <span class="text-lg font-bold text-white tracking-tight">
            Phone<span class="gradient-text">Tool</span>
          </span>
        </router-link>

        <!-- Desktop Navigation -->
        <div class="hidden md:flex items-center gap-1">
          <router-link
            v-for="link in navLinks"
            :key="link.to"
            :to="link.to"
            :class="[
              'nav-link',
              isActive(link.to) ? 'nav-link-active' : '',
            ]"
          >
            <component :is="link.icon" class="w-4 h-4" />
            {{ link.label }}
          </router-link>
        </div>

        <!-- Quick search (desktop) -->
        <div class="hidden lg:flex items-center gap-3">
          <div class="relative">
            <svg xmlns="http://www.w3.org/2000/svg" class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="11" cy="11" r="8" />
              <line x1="21" y1="21" x2="16.65" y2="16.65" />
            </svg>
            <input
              v-model="quickSearch"
              @keydown.enter="goToSearch"
              type="text"
              placeholder="Search people..."
              class="w-56 bg-white/5 border border-white/10 rounded-lg pl-9 pr-4 py-2 text-sm text-white placeholder-gray-500 focus:outline-none focus:border-teal-500/50 focus:ring-1 focus:ring-teal-500/20 transition-all duration-200"
            />
          </div>
        </div>

        <!-- Mobile menu button -->
        <button
          @click="mobileMenuOpen = !mobileMenuOpen"
          class="md:hidden p-2 rounded-lg text-gray-400 hover:text-white hover:bg-white/5 transition-colors"
        >
          <svg v-if="!mobileMenuOpen" xmlns="http://www.w3.org/2000/svg" class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="3" y1="12" x2="21" y2="12" /><line x1="3" y1="6" x2="21" y2="6" /><line x1="3" y1="18" x2="21" y2="18" />
          </svg>
          <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" y1="6" x2="6" y2="18" /><line x1="6" y1="6" x2="18" y2="18" />
          </svg>
        </button>
      </div>
    </div>

    <!-- Mobile menu -->
    <transition
      enter-active-class="transition ease-out duration-200"
      enter-from-class="opacity-0 -translate-y-1"
      enter-to-class="opacity-100 translate-y-0"
      leave-active-class="transition ease-in duration-150"
      leave-from-class="opacity-100 translate-y-0"
      leave-to-class="opacity-0 -translate-y-1"
    >
      <div v-if="mobileMenuOpen" class="md:hidden bg-navy-950/95 backdrop-blur-xl border-b border-white/5 px-4 pb-4">
        <div class="relative mb-3">
          <input
            v-model="quickSearch"
            @keydown.enter="goToSearch"
            type="text"
            placeholder="Search people..."
            class="search-input text-sm"
          />
        </div>
        <router-link
          v-for="link in navLinks"
          :key="link.to"
          :to="link.to"
          @click="mobileMenuOpen = false"
          :class="[
            'nav-link w-full mb-1',
            isActive(link.to) ? 'nav-link-active' : '',
          ]"
        >
          <component :is="link.icon" class="w-4 h-4" />
          {{ link.label }}
        </router-link>
      </div>
    </transition>
  </nav>
</template>

<script setup>
import { ref, h } from "vue";
import { useRouter, useRoute } from "vue-router";

const router = useRouter();
const route = useRoute();

const mobileMenuOpen = ref(false);
const quickSearch = ref("");

// Simple inline SVG icon components
const HomeIcon = { render: () => h("svg", { xmlns: "http://www.w3.org/2000/svg", class: "w-4 h-4", viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "2", "stroke-linecap": "round", "stroke-linejoin": "round" }, [h("path", { d: "M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" }), h("polyline", { points: "9 22 9 12 15 12 15 22" })]) };
const SearchIcon = { render: () => h("svg", { xmlns: "http://www.w3.org/2000/svg", class: "w-4 h-4", viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "2", "stroke-linecap": "round", "stroke-linejoin": "round" }, [h("circle", { cx: "11", cy: "11", r: "8" }), h("line", { x1: "21", y1: "21", x2: "16.65", y2: "16.65" })]) };
const OrgIcon = { render: () => h("svg", { xmlns: "http://www.w3.org/2000/svg", class: "w-4 h-4", viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "2", "stroke-linecap": "round", "stroke-linejoin": "round" }, [h("rect", { x: "2", y: "2", width: "8", height: "4", rx: "1" }), h("rect", { x: "14", y: "2", width: "8", height: "4", rx: "1" }), h("rect", { x: "8", y: "18", width: "8", height: "4", rx: "1" }), h("path", { d: "M6 6v4a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V6" }), h("path", { d: "M12 12v6" })]) };
const TeamIcon = { render: () => h("svg", { xmlns: "http://www.w3.org/2000/svg", class: "w-4 h-4", viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "2", "stroke-linecap": "round", "stroke-linejoin": "round" }, [h("path", { d: "M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" }), h("circle", { cx: "9", cy: "7", r: "4" }), h("path", { d: "M23 21v-2a4 4 0 0 0-3-3.87" }), h("path", { d: "M16 3.13a4 4 0 0 1 0 7.75" })]) };
const LocationIcon = { render: () => h("svg", { xmlns: "http://www.w3.org/2000/svg", class: "w-4 h-4", viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "2", "stroke-linecap": "round", "stroke-linejoin": "round" }, [h("path", { d: "M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" }), h("circle", { cx: "12", cy: "10", r: "3" })]) };
const CakeIcon = { render: () => h("svg", { xmlns: "http://www.w3.org/2000/svg", class: "w-4 h-4", viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": "2", "stroke-linecap": "round", "stroke-linejoin": "round" }, [h("path", { d: "M20 21v-8a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8" }), h("path", { d: "M4 16s.5-1 2-1 2.5 2 4 2 2.5-2 4-2 2.5 2 4 2 2-1 2-1" }), h("path", { d: "M2 21h20" }), h("path", { d: "M7 8v3" }), h("path", { d: "M12 8v3" }), h("path", { d: "M17 8v3" }), h("path", { d: "M7 4h.01" }), h("path", { d: "M12 4h.01" }), h("path", { d: "M17 4h.01" })]) };

const navLinks = [
  { to: "/phonetool", label: "Home", icon: HomeIcon },
  { to: "/phonetool/search", label: "Search", icon: SearchIcon },
  { to: "/phonetool/org-chart", label: "Org Chart", icon: OrgIcon },
  { to: "/phonetool/teams", label: "Teams", icon: TeamIcon },
  { to: "/phonetool/locations", label: "Locations", icon: LocationIcon },
  { to: "/phonetool/celebrations", label: "Celebrations", icon: CakeIcon },
];

function isActive(path) {
  if (path === "/phonetool") {
    return route.path === "/phonetool";
  }
  return route.path.startsWith(path);
}

function goToSearch() {
  if (quickSearch.value.trim()) {
    router.push({ path: "/phonetool/search", query: { q: quickSearch.value.trim() } });
    quickSearch.value = "";
    mobileMenuOpen.value = false;
  }
}
</script>
