import { createApp } from "vue";
import { FrappeUI, setConfig, frappeRequest } from "frappe-ui";
import App from "./App.vue";
import router from "./router";
import "./index.css";

// Configure Frappe UI to use the Frappe backend
setConfig("resourceFetcher", frappeRequest);

const app = createApp(App);
app.use(FrappeUI);
app.use(router);
app.mount("#app");
