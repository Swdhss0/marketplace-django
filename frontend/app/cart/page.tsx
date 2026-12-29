"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

type Cart = { total: number; items: { id: number; product: { id: number; title: string; price: number } }[] };

export default function Page() {
  const [cart, setCart] = useState<Cart | null>(null);
  const [error, setError] = useState("");

  const load = () =>
    api<Cart>("/cart/")
      .then(setCart)
      .catch((e: Error) => setError(e.message));

  useEffect(() => {
    load();
  }, []);

  async function remove(id: number) {
    await api(`/cart/items/${id}/`, undefined, "DELETE");
    await load();
  }

  async function checkout() {
    try {
      const { checkout_url } = await api<{ checkout_url: string }>("/checkout/", {});
      window.location.assign(checkout_url);
    } catch (e) {
      setError(e instanceof Error ? e.message : "エラーが発生しました。");
    }
  }

  if (!cart) return <p>{error || "読み込み中"}</p>;

  return (
    <>
      <h1>カート</h1>
      {cart.items.length === 0 && <p>カートは空です。</p>}
      <ul>
        {cart.items.map(({ id, product }) => (
          <li key={id}>
            <Link href={`/products/${product.id}`}>{product.title}</Link> {product.price.toLocaleString()}円{" "}
            <button onClick={() => remove(id)}>削除</button>
          </li>
        ))}
      </ul>
      <p>合計: {cart.total.toLocaleString()}円</p>
      {error && <p role="alert">{error}</p>}
      {cart.items.length > 0 && <button onClick={checkout}>購入する</button>}
    </>
  );
}
