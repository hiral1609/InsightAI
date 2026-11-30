import { useEffect } from "react";

/**
 * Fires a non-blocking /health ping so sleeping free-tier backends (e.g. Render)
 * start warming up as soon as a visitor opens the landing or login page.
 */
export function useBackendWarmup() {
  useEffect(() => {
    const apiBase = import.meta.env.VITE_API_URL || "/api";
    const healthUrl = apiBase.endsWith("/api")
      ? `${apiBase.slice(0, -4)}/health`
      : "/health";

    fetch(healthUrl, { method: "GET", mode: "cors" }).catch(() => {
      // Ignore transient cold-start network errors
    });
  }, []);
}
