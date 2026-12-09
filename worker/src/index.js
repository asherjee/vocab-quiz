// vocab Worker 진입점: 라우팅 · CORS · 매일 백업 · 밤 11시 요약 메일.
import { handleSubmit, handleStatus, handleLifeClaim, json } from "./api.js";
import { handleAdmin, backup } from "./admin.js";
import { sendReport } from "./report.js";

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
    else if (url.pathname === "/api/health") res = json({ ok: true });
    else res = json({ ok: false, error: "not found" }, 404);
    for (const [k, v] of Object.entries(headers)) res.headers.set(k, v);
    return res;
  },
  async scheduled(event, env) {
    // 23:00 KST(14:00 UTC) 하루 요약 메일, 00:00 KST 백업
    if (event.cron === "0 14 * * *") {
      const r = await sendReport(env);
      if (!r.ok) console.log("report:", r.reason);
    } else await backup(env);
  },
};
