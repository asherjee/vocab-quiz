// vocab Worker 진입점: 라우팅 · CORS · 매일 백업 · 주간 요약 메일.
import { handleSubmit, handleStatus, handleLifeClaim, handleDashboard, json } from "./api.js";
import { handleAdmin, backup } from "./admin.js";
import { sendWeekly } from "./report.js";

const WEEKLY_CRON = "0 22 * * SUN"; // 월요일 07:00 KST (wrangler.toml 과 같아야 한다)

function cors(request, env) {
  const origin = request.headers.get("origin") || "";
  const allowed = String(env.ALLOWED_ORIGINS || "").split(",").map((s) => s.trim());
  if (!allowed.includes(origin)) return {};
  return {
    "access-control-allow-origin": origin,
    "access-control-allow-methods": "GET, POST, OPTIONS",
    "access-control-allow-headers": "content-type",
    "access-control-max-age": "86400",
    vary: "origin",
  };
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/admin" || url.pathname.startsWith("/admin/")) return handleAdmin(request, env, url);

    const headers = cors(request, env);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers });
    let res;
    if (url.pathname === "/api/submit" && request.method === "POST") res = await handleSubmit(request, env);
    else if (url.pathname === "/api/status" && request.method === "GET") res = await handleStatus(url, env);
    else if (url.pathname === "/api/life" && request.method === "POST") res = await handleLifeClaim(request, env);
    else if (url.pathname === "/api/dashboard" && request.method === "GET") res = await handleDashboard(env);
    else if (url.pathname === "/api/health") res = json({ ok: true });
    else res = json({ ok: false, error: "not found" }, 404);
    for (const [k, v] of Object.entries(headers)) res.headers.set(k, v);
    return res;
  },
  async scheduled(event, env) {
    if (event.cron === WEEKLY_CRON) {
      const r = await sendWeekly(env);
      if (!r.ok) throw new Error(r.reason); // 실패가 Cloudflare 기록에 남게
      return;
    }
    await backup(env);
  },
};
