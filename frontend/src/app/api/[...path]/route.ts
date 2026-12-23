/**
 * The Next.js "connection": the browser only ever talks to /api/*; this handler forwards to Django.
 * One place for the backend URL, cookie + CSRF forwarding and error shape. The browser never sees BACKEND_URL.
 */
import type { NextRequest } from "next/server";

export const dynamic = "force-dynamic";

const BACKEND = process.env.BACKEND_URL ?? "http://localhost:8000";
const FORWARD_HEADERS = ["cookie", "content-type", "x-csrftoken", "accept"];

async function proxy(req: NextRequest, ctx: { params: Promise<{ path: string[] }> }) {
  const { path } = await ctx.params;
  const target = `${BACKEND}/api/v1/${path.join("/")}${req.nextUrl.search}`;
  const headers = new Headers();
  FORWARD_HEADERS.forEach((h) => { const v = req.headers.get(h); if (v) headers.set(h, v); });
  const hasBody = !["GET", "HEAD"].includes(req.method);

  try {
    const upstream = await fetch(target, { method: req.method, headers, body: hasBody ? await req.text() : undefined, redirect: "manual" });
    const out = new Headers();
    ["content-type", "content-disposition"].forEach((h) => { const v = upstream.headers.get(h); if (v) out.set(h, v); });
    upstream.headers.getSetCookie().forEach((c) => out.append("set-cookie", c));
    return new Response(upstream.body, { status: upstream.status, headers: out });
  } catch {
    return Response.json({ detail: "The finance server is not reachable.", code: "BackendUnavailable" }, { status: 502 });
  }
}

export { proxy as GET, proxy as POST, proxy as PUT, proxy as PATCH, proxy as DELETE };
