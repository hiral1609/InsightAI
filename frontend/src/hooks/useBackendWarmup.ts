import { useEffect, useState } from "react";

export type BackendStatus = "checking" | "ready" | "sleeping" | "offline";

/**
 * Pings /health on mount (with clean timeout & bounded retries) so sleeping
 * cloud backends start waking up immediately and UI pages can show status.
 */
export function useBackendWarmup(): { status: BackendStatus } {
  const [status, setStatus] = useState<BackendStatus>("checking");

  useEffect(() => {
    const apiBase = import.meta.env.VITE_API_URL || "/api";
    const healthUrl = apiBase.endsWith("/api")
      ? `${apiBase.slice(0, -4)}/health`
      : "/health";

    let cancelled = false;
    let timer: ReturnType<typeof setTimeout> | undefined;
    let attempts = 0;
    const maxAttempts = 4;

    const ping = async () => {
      attempts += 1;
      const controller = new AbortController();
      const abortId = setTimeout(() => controller.abort(), 12000);
      try {
        const res = await fetch(healthUrl, {
          method: "GET",
          mode: "cors",
          signal: controller.signal,
        });
        clearTimeout(abortId);
        if (!cancelled && res.ok) {
          setStatus("ready");
          return;
        }
      } catch {
        clearTimeout(abortId);
      }

      if (cancelled) return;
      if (attempts < maxAttempts) {
        setStatus("sleeping");
        timer = setTimeout(ping, 4000);
      } else {
        setStatus("offline");
      }
    };

    ping();
    return () => {
      cancelled = true;
      if (timer) clearTimeout(timer);
    };
  }, []);

  return { status };
}
