import Link from "next/link";
import ProductCard from "@/components/ProductCard";
import { get, type PublicProduct } from "@/lib/server";
import type { Category } from "@/lib/api";

type Result = { next: string | null; previous: string | null; results: PublicProduct[] };
type Search = { q?: string; category?: string; page?: string };

export default async function Home({ searchParams }: { searchParams: Promise<Search> }) {
  const { q = "", category = "", page = "1" } = await searchParams;
  const [data, categories] = await Promise.all([
    get<Result>(`/products/?${new URLSearchParams({ q, category, page })}`),
    get<Category[]>("/categories/"),
  ]);
  const link = (to: number) => `/?${new URLSearchParams({ q, category, page: String(to) })}`;

  return (
    <>
      <h1>電子商品マーケット</h1>
      <form>
        <input name="q" defaultValue={q} placeholder="キーワード" />
        <select name="category" defaultValue={category}>
          <option value="">すべて</option>
          {categories.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}
        </select>
        <button>検索</button>
      </form>
      {data.results.length === 0 && <p>商品がありません。</p>}
      <ul className="grid">{data.results.map((p) => <ProductCard key={p.id} product={p} />)}</ul>
      {data.previous && <Link href={link(Number(page) - 1)}>前へ</Link>}{" "}
      {data.next && <Link href={link(Number(page) + 1)}>次へ</Link>}
    </>
  );
}
