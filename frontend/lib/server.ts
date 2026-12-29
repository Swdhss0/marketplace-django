import { notFound } from "next/navigation";

export type PublicProduct = {
  id: number;
  title: string;
  description: string;
  price: number;
  stock: number | null;
  thumbnail: string | null;
  seller: number;
  seller_name: string;
  category_name: string;
  rating_avg: number | null;
  review_count: number;
};

export async function get<T>(path: string): Promise<T> {
  const res = await fetch(`http://backend:8000/api${path}`, { cache: "no-store" });
  if (res.status === 404) notFound();
  if (!res.ok) throw new Error("データを取得できませんでした。");
  return res.json() as Promise<T>;
}
