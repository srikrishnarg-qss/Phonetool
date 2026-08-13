import { createRouter, createWebHistory } from "vue-router";

const routes = [
  {
    path: "/phonetool",
    name: "Home",
    component: () => import("@/pages/Home.vue"),
  },
  {
    path: "/phonetool/search",
    name: "Search",
    component: () => import("@/pages/Search.vue"),
  },
  {
    path: "/phonetool/profile/:employeeId",
    name: "Profile",
    component: () => import("@/pages/Profile.vue"),
    props: true,
  },
  {
    path: "/phonetool/org-chart",
    name: "OrgChart",
    component: () => import("@/pages/OrgChart.vue"),
  },
  {
    path: "/phonetool/teams",
    name: "Teams",
    component: () => import("@/pages/Teams.vue"),
  },
  {
    path: "/phonetool/teams/:department",
    name: "TeamDetail",
    component: () => import("@/pages/TeamDetail.vue"),
    props: true,
  },
  {
    path: "/phonetool/locations",
    name: "Locations",
    component: () => import("@/pages/Locations.vue"),
  },
  {
    path: "/phonetool/celebrations",
    name: "Celebrations",
    component: () => import("@/pages/Celebrations.vue"),
  },
  {
    // Catch-all redirect to home
    path: "/phonetool/:pathMatch(.*)*",
    redirect: "/phonetool",
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition;
    return { top: 0, behavior: "smooth" };
  },
});

export default router;
