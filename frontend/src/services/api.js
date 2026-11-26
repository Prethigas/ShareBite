const API = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

/** Thin fetch wrapper: adds the auth token and turns API errors into Error messages. */
export async function api(path, { method = "GET", body, token } = {}) {
  const res = await fetch(API + path, {
    method,
    headers: {
      "Content-Type": "application/json",
      ...(token && { Authorization: `Token ${token}` }),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = res.status === 204 ? null : await res.json().catch(() => null);
  if (!res.ok) {
    throw new Error(data ? Object.values(data).flat().join(" ") : "Request failed");
  }
  return data;
}
