/** The only fetch wrapper. Everything goes through the Next.js connection at /api/*. */
export class ApiError extends Error {
  constructor(message: string, public status: number, public code?: string) { super(message); }
}

const csrf = () => (typeof document === "undefined" ? "" : document.cookie.match(/csrftoken=([^;]+)/)?.[1] ?? "");

export async function api<T>(path: string, opts: { method?: string; json?: unknown } = {}): Promise<T> {
  const res = await fetch(`/api${path}`, {
    method: opts.method ?? "GET", credentials: "include",
    headers: { "Content-Type": "application/json", "X-CSRFToken": csrf() },
    body: opts.json === undefined ? undefined : JSON.stringify(opts.json),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new ApiError(body.detail ?? "Something went wrong", res.status, body.code);
  return body as T;
}
