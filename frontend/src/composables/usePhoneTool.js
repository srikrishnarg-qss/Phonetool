import { ref, reactive } from "vue";

/**
 * Composable for making Frappe API calls.
 * Wraps the standard fetch with Frappe's CSRF handling.
 */
export function useFrappeCall() {
  const loading = ref(false);
  const error = ref(null);

  async function call(method, params = {}) {
    loading.value = true;
    error.value = null;

    try {
      const response = await fetch(`/api/method/${method}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-Frappe-CSRF-Token": getCSRFToken(),
        },
        body: JSON.stringify(params),
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      return data.message;
    } catch (err) {
      error.value = err.message;
      console.error(`[PhoneTool API] ${method}:`, err);
      throw err;
    } finally {
      loading.value = false;
    }
  }

  return { call, loading, error };
}

/**
 * Composable for employee search functionality.
 */
export function useEmployeeSearch() {
  const { call, loading, error } = useFrappeCall();

  const results = ref([]);
  const totalCount = ref(0);
  const currentPage = ref(1);

  async function search({ query = "", department = "", location = "", skill = "", page = 1 } = {}) {
    const data = await call("phonetool.phonetool.api.search_employees", {
      query,
      department,
      location,
      skill,
      page,
      page_size: 20,
    });

    results.value = data.results || [];
    totalCount.value = data.total_count || 0;
    currentPage.value = data.page || 1;

    return data;
  }

  return { search, results, totalCount, currentPage, loading, error };
}

/**
 * Composable for fetching a single employee profile.
 */
export function useEmployeeProfile() {
  const { call, loading, error } = useFrappeCall();
  const profile = ref(null);

  async function fetchProfile(employeeId) {
    profile.value = await call("phonetool.phonetool.api.get_employee_profile", {
      employee_id: employeeId,
    });
    return profile.value;
  }

  async function updateProfile(profileData) {
    return await call("phonetool.phonetool.api.update_my_profile", {
      profile_data: JSON.stringify(profileData),
    });
  }

  return { fetchProfile, updateProfile, profile, loading, error };
}

/**
 * Composable for the org chart tree.
 */
export function useOrgChart() {
  const { call, loading, error } = useFrappeCall();
  const tree = ref([]);

  async function fetchTree(rootEmployee = null) {
    tree.value = await call("phonetool.phonetool.api.get_org_tree", {
      root_employee: rootEmployee,
      max_depth: 5,
    });
    return tree.value;
  }

  return { fetchTree, tree, loading, error };
}

/**
 * Composable for dashboard quick stats.
 */
export function useQuickStats() {
  const { call, loading, error } = useFrappeCall();
  const stats = ref({
    total_employees: 0,
    total_departments: 0,
    total_locations: 0,
    new_joiners_this_month: 0,
  });

  async function fetchStats() {
    stats.value = await call("phonetool.phonetool.api.get_quick_stats");
    return stats.value;
  }

  return { fetchStats, stats, loading, error };
}

/**
 * Composable for celebrations (birthdays & anniversaries).
 */
export function useCelebrations() {
  const { call, loading, error } = useFrappeCall();
  const birthdays = ref([]);
  const anniversaries = ref([]);

  async function fetchCelebrations(days = 30) {
    const data = await call("phonetool.phonetool.api.get_upcoming_celebrations", { days });
    birthdays.value = data.birthdays || [];
    anniversaries.value = data.anniversaries || [];
    return data;
  }

  return { fetchCelebrations, birthdays, anniversaries, loading, error };
}

/**
 * Composable for departments/teams.
 */
export function useDepartments() {
  const { call, loading, error } = useFrappeCall();
  const departments = ref([]);
  const teamMembers = ref([]);

  async function fetchDepartments() {
    departments.value = await call("phonetool.phonetool.api.get_department_list");
    return departments.value;
  }

  async function fetchTeamMembers(department) {
    teamMembers.value = await call("phonetool.phonetool.api.get_team_members", { department });
    return teamMembers.value;
  }

  return { fetchDepartments, fetchTeamMembers, departments, teamMembers, loading, error };
}

/**
 * Composable for office locations.
 */
export function useLocations() {
  const { call, loading, error } = useFrappeCall();
  const locations = ref([]);

  async function fetchLocations() {
    locations.value = await call("phonetool.phonetool.api.get_office_locations");
    return locations.value;
  }

  return { fetchLocations, locations, loading, error };
}

// ─── Helpers ───

function getCSRFToken() {
  // Frappe injects the CSRF token into a cookie or a meta tag
  const cookie = document.cookie
    .split("; ")
    .find((row) => row.startsWith("csrf_token="));
  if (cookie) return cookie.split("=")[1];

  // Fallback: meta tag
  const meta = document.querySelector('meta[name="csrf_token"]');
  if (meta) return meta.content;

  return "None"; // Development mode with ignore_csrf
}
