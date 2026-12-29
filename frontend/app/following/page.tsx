"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import ProductCard from "@/components/ProductCard";
import { api } from "@/lib/api";
import type { PublicProduct } from "@/lib/server";

type Result = {
  next: string | null;
  previous: string | null;
  results: PublicProduct[];
  sellers: { id: number; display_name: string }[];
};

export default function Page() {
  const [page, setPage] = useState(1);
  const [data, setData] = useState<Result | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Result>(`/following/?page=${page}`)
      .then(setData)
      .catch((e: Error) => setError(e.message));
  }, [page]);

  if (!data) return <p>{error || "読み込み中"}</p>;

  return (
    <>
      <h1>フォロー中</h1>
      <ul>
        {data.sellers.map((s) => (
          <li key={s.id}><Link href={`/sellers/${s.id}`}>{s.display_name}</Link></li>
        ))}
      </ul>
      <h2>新着商品</h2>
      <ul className="grid">{data.results.map((p) => <ProductCard key={p.id} product={p} />)}</ul>
      {data.previous && <button onClick={() => setPage(page - 1)}>前へ</button>}
      {data.next && <button onClick={() => setPage(page + 1)}>次へ</button>}
    </>
  );
}
