"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, type Product } from "@/lib/api";

export default function Page() {
  const [products, setProducts] = useState<Product[]>([]);
  const [error, setError] = useState("");

  const load = () =>
    api<Product[]>("/seller/products/")
      .then(setProducts)
      .catch((e: Error) => setError(e.message));

  useEffect(() => {
    load();
  }, []);

  async function remove(id: number) {
    await api(`/seller/products/${id}/`, undefined, "DELETE");
    await load();
  }

  return (
    <>
      <h1>出品した商品</h1>
      {error && <p role="alert">{error}</p>}
      <Link href="/seller/products/new">出品する</Link>
      <ul>
        {products.map((p) => (
          <li key={p.id}>
            {p.title} {p.price}円 <Link href={`/seller/products/${p.id}/edit`}>編集</Link>{" "}
            <a href={`/api/products/${p.id}/download/`}>ダウンロード</a>{" "}
            <button onClick={() => remove(p.id)}>削除</button>
          </li>
        ))}
      </ul>
    </>
  );
}
