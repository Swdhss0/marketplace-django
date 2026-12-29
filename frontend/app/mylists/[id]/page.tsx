"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

type Detail = { name: string; products: { id: number; title: string; price: number }[] };

export default function Page() {
  const { id } = useParams<{ id: string }>();
  const [list, setList] = useState<Detail | null>(null);
  const [error, setError] = useState("");
  const path = `/mylists/${encodeURIComponent(id)}/`;

  const load = () =>
    api<Detail>(path)
      .then(setList)
      .catch((e: Error) => setError(e.message));

  useEffect(() => {
    load();
  }, [path]);

  async function remove(productId: number) {
    await api(`${path}items/${productId}/`, undefined, "DELETE");
    await load();
  }

  if (!list) return <p>{error || "読み込み中"}</p>;

  return (
    <>
      <h1>{list.name}</h1>
      {list.products.length === 0 && <p>商品がありません。</p>}
      <ul>
        {list.products.map((p) => (
          <li key={p.id}>
            <Link href={`/products/${p.id}`}>{p.title}</Link> {p.price.toLocaleString()}円{" "}
            <button onClick={() => remove(p.id)}>外す</button>
          </li>
        ))}
      </ul>
    </>
  );
}
