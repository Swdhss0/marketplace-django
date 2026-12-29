"use client";

import Link from "next/link";
import { useEffect, useState, type FormEvent } from "react";
import { api } from "@/lib/api";

export default function AddToMyList({ productId }: { productId: number }) {
  const [lists, setLists] = useState<{ id: number; name: string }[] | null>(null);
  const [message, setMessage] = useState("");

  useEffect(() => {
    api<{ id: number; name: string }[]>("/mylists/").then(setLists).catch(() => setLists(null));
  }, []);

  async function add(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const listId = new FormData(event.currentTarget).get("list");
    try {
      await api(`/mylists/${listId}/items/`, { product_id: productId });
      setMessage("追加しました。");
    } catch (e) {
      setMessage(e instanceof Error ? e.message : "エラーが発生しました。");
    }
  }

  if (!lists) return null;
  if (lists.length === 0) return <p><Link href="/mylists">マイリストを作成する</Link></p>;

  return (
    <form onSubmit={add}>
      <select name="list">
        {lists.map((l) => <option key={l.id} value={l.id}>{l.name}</option>)}
      </select>
      <button>マイリストに追加</button>
      {message && <span role="status">{message}</span>}
    </form>
  );
}
