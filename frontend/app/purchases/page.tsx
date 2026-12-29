"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

type Result = {
  next: string | null;
  previous: string | null;
  results: { id: number; title: string; seller_name: string }[];
};

export default function Page() {
  const [page, setPage] = useState(1);
  const [data, setData] = useState<Result | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Result>(`/purchases/?page=${page}`)
      .then(setData)
      .catch((e: Error) => setError(e.message));
  }, [page]);

  if (!data) return <p>{error || "読み込み中"}</p>;

  return (
    <>
      <h1>購入履歴</h1>
      {data.results.length === 0 && <p>購入した商品はありません。</p>}
      <ul>
        {data.results.map((p) => (
          <li key={p.id}>
            {p.title} / {p.seller_name} <a href={`/api/products/${p.id}/download/`}>ダウンロード</a>
          </li>
        ))}
      </ul>
      {data.previous && <button onClick={() => setPage(page - 1)}>前へ</button>}
      {data.next && <button onClick={() => setPage(page + 1)}>次へ</button>}
    </>
  );
}
