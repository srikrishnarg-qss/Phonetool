<template>
  <div class="page-container">
    <h1 class="text-2xl font-bold text-white mb-6 animate-fade-in">Organization Chart</h1>

    <!-- Controls -->
    <div class="glass-card p-4 mb-6 flex flex-wrap gap-3 items-center animate-slide-up">
      <button
        @click="zoomIn"
        class="px-3 py-1.5 rounded-lg bg-white/5 border border-white/10 text-gray-300 text-sm hover:bg-white/10 transition-colors"
      >
        🔍+
      </button>
      <button
        @click="zoomOut"
        class="px-3 py-1.5 rounded-lg bg-white/5 border border-white/10 text-gray-300 text-sm hover:bg-white/10 transition-colors"
      >
        🔍−
      </button>
      <button
        @click="resetZoom"
        class="px-3 py-1.5 rounded-lg bg-white/5 border border-white/10 text-gray-300 text-sm hover:bg-white/10 transition-colors"
      >
        Reset
      </button>
      <span class="text-xs text-gray-500 ml-auto">Scroll to zoom · Drag to pan</span>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="flex justify-center py-20">
      <div class="w-8 h-8 border-2 border-teal-500 border-t-transparent rounded-full animate-spin"></div>
    </div>

    <!-- Org Tree -->
    <div
      v-else
      ref="treeContainer"
      class="glass-card overflow-auto p-8"
      style="min-height: 500px; max-height: 80vh;"
      @wheel.prevent="handleWheel"
    >
      <div
        :style="{ transform: `scale(${zoom})`, transformOrigin: 'top center', transition: 'transform 0.2s ease' }"
      >
        <div v-if="tree.length" class="flex flex-col items-center gap-0">
          <OrgTreeNode
            v-for="node in tree"
            :key="node.employee_id"
            :node="node"
            :depth="0"
          />
        </div>
        <div v-else class="empty-state">
          <p class="text-4xl mb-3">🌳</p>
          <p class="text-lg font-medium text-gray-300">No org structure found</p>
          <p class="text-sm mt-1">Set the "Reports To" field on Employee records to build the hierarchy</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, defineComponent, h } from "vue";
import { useRouter } from "vue-router";
import { useOrgChart } from "@/composables/usePhoneTool";

const router = useRouter();
const { fetchTree, tree, loading } = useOrgChart();

const zoom = ref(1);
const treeContainer = ref(null);

function zoomIn() { zoom.value = Math.min(2, zoom.value + 0.1); }
function zoomOut() { zoom.value = Math.max(0.3, zoom.value - 0.1); }
function resetZoom() { zoom.value = 1; }
function handleWheel(e) {
  if (e.deltaY < 0) zoomIn();
  else zoomOut();
}

onMounted(() => fetchTree());

// ─── Recursive Org Tree Node Component ───
const OrgTreeNode = defineComponent({
  name: "OrgTreeNode",
  props: {
    node: { type: Object, required: true },
    depth: { type: Number, default: 0 },
  },
  setup(props) {
    const expanded = ref(props.depth < 2);

    const toggle = () => { expanded.value = !expanded.value; };
    const goToProfile = () => { router.push(`/phonetool/profile/${props.node.employee_id}`); };

    const hasChildren = props.node.children && props.node.children.length > 0;

    return () => {
      const initials = (props.node.employee_name || "")
        .split(" ")
        .map((w) => w[0])
        .join("")
        .toUpperCase()
        .slice(0, 2);

      // Node card
      const card = h(
        "div",
        {
          class: "flex flex-col items-center",
        },
        [
          // Vertical connector line from parent
          props.depth > 0
            ? h("div", { class: "w-px h-6 bg-white/10" })
            : null,
          // Card
          h(
            "div",
            {
              class: `glass-card-hover p-4 cursor-pointer min-w-[180px] max-w-[220px] text-center`,
              onClick: goToProfile,
            },
            [
              // Avatar
              props.node.image
                ? h("img", {
                    src: props.node.image,
                    alt: props.node.employee_name,
                    class: "avatar avatar-md mx-auto mb-2",
                  })
                : h(
                    "div",
                    {
                      class: "avatar avatar-md mx-auto mb-2 bg-gradient-to-br from-teal-500 to-navy-600 flex items-center justify-center text-sm font-bold text-white",
                    },
                    initials
                  ),
              // Name
              h("p", { class: "text-sm font-semibold text-white truncate" }, props.node.employee_name),
              // Designation
              h("p", { class: "text-xs text-gray-400 truncate mt-0.5" }, props.node.designation || ""),
              // Department
              h("p", { class: "text-xs text-gray-500 truncate" }, props.node.department || ""),
              // Expand toggle
              hasChildren
                ? h(
                    "button",
                    {
                      class: "mt-2 text-xs text-teal-400 hover:text-teal-300 transition-colors",
                      onClick: (e) => { e.stopPropagation(); toggle(); },
                    },
                    expanded.value
                      ? `▲ ${props.node.children.length} report${props.node.children.length > 1 ? "s" : ""}`
                      : `▼ ${props.node.children.length} report${props.node.children.length > 1 ? "s" : ""}`
                  )
                : null,
            ]
          ),
        ]
      );

      // Children
      const children =
        hasChildren && expanded.value
          ? h("div", { class: "flex flex-col items-center" }, [
              // Connector line down
              h("div", { class: "w-px h-6 bg-white/10" }),
              // Horizontal connector bar
              props.node.children.length > 1
                ? h("div", {
                    class: "h-px bg-white/10",
                    style: { width: `${Math.min(props.node.children.length * 200, 800)}px` },
                  })
                : null,
              // Child nodes
              h(
                "div",
                { class: "flex gap-4 justify-center flex-wrap" },
                props.node.children.map((child) =>
                  h(OrgTreeNode, {
                    key: child.employee_id,
                    node: child,
                    depth: props.depth + 1,
                  })
                )
              ),
            ])
          : null;

      return h("div", { class: "flex flex-col items-center" }, [card, children]);
    };
  },
});
</script>
