export type Category = { id: number; name: string };
export type Product = {
  id: number;
  title: string;
  description: string;
  price: number;
  category: number;
  stock: number | null;
  thumbnail: string;
};
export type User = { id: number; email: string; display_name: string };

const csrfToken = () => document.cookie.match(/csrftoken=([^;]+)/)?.[1] ?? "";

export async function api<T>(path: string, body?: object, method = body ? "POST" : "GET"): Promise<T> {
  const headers: Record<string, string> = {};
  if (method !== "GET") {
    await fetch("/api/auth/csrf/");
    headers["X-CSRFToken"] = csrfToken();
  }
  const isForm = body instanceof FormData;
  if (body && !isForm) headers["Content-Type"] = "application/json";
  const res = await fetch(`/api${path}`, {
    method,
    headers,
    body: isForm ? body : body && JSON.stringify(body),
  });
  const data = res.status === 204 ? null : await res.json();
  if (!res.ok) throw new Error(Object.values(data).flat().join(" "));
  return data as T;
}
