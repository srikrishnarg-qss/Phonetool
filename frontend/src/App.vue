<template>
  <div class="min-h-screen bg-navy-950">
    <!-- Background gradient orbs for visual depth -->
    <div class="fixed inset-0 overflow-hidden pointer-events-none -z-10">
      <div
        class="absolute -top-40 -right-40 w-96 h-96 bg-teal-500/5 rounded-full blur-3xl animate-float"
      ></div>
      <div
        class="absolute top-1/2 -left-40 w-96 h-96 bg-navy-600/10 rounded-full blur-3xl animate-float"
        style="animation-delay: -3s"
      ></div>
      <div
        class="absolute -bottom-40 right-1/3 w-96 h-96 bg-amber-500/5 rounded-full blur-3xl animate-float"
        style="animation-delay: -1.5s"
      ></div>
    </div>

    <!-- Navigation -->
    <NavBar />

    <!-- Page Content -->
    <main class="pt-16">
      <router-view v-slot="{ Component, route }">
        <transition name="page" mode="out-in">
          <component :is="Component" :key="route.path" />
        </transition>
      </router-view>
    </main>
  </div>
</template>

<script setup>
import NavBar from "@/components/NavBar.vue";
</script>
