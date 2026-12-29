"use client";

import Link from "next/link";
import { useState } from "react";
import { api } from "@/lib/api";

export default function AddToCart({ productId }: { productId: number }) {
  const [added, setAdded] = useState(false);
  const [error, setError] = useState("");

  async function add() {
    try {
      await api("/cart/items/", { product_id: productId });
      setAdded(true);
      setError("");
    } catch (e) {
      setError(e instanceof Error ? e.message : "エラーが発生しました。");
    }
  }

  if (added) return <Link href="/cart">カートを見る</Link>;

  return (
    <>
      <button onClick={add}>カートに入れる</button>
      {error && <p role="alert">{error}</p>}
    </>
  );
}
