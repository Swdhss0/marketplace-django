"use client";

import Link from "next/link";
import { useEffect, useState, type FormEvent } from "react";
import { api } from "@/lib/api";

type MyList = { id: number; name: string };

export default function Page() {
  const [lists, setLists] = useState<MyList[]>([]);
  const [error, setError] = useState("");

  const showError = (e: unknown) => setError(e instanceof Error ? e.message : "エラーが発生しました。");
  const load = () => api<MyList[]>("/mylists/").then(setLists).catch(showError);

  useEffect(() => {
    load();
  }, []);

  async function create(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    try {
      await api("/mylists/", Object.fromEntries(new FormData(form)));
      form.reset();
      await load();
    } catch (e) {
      showError(e);
    }
  }

  async function rename(event: FormEvent<HTMLFormElement>, id: number) {
    event.preventDefault();
    try {
      await api(`/mylists/${id}/`, Object.fromEntries(new FormData(event.currentTarget)), "PATCH");
      await load();
    } catch (e) {
      showError(e);
    }
  }

  async function remove(id: number) {
    await api(`/mylists/${id}/`, undefined, "DELETE");
    await load();
  }

  return (
    <>
      <h1>マイリスト</h1>
      <form onSubmit={create}>
        <input name="name" maxLength={50} placeholder="新しいリスト名" required />
        <button>作成</button>
      </form>
      {error && <p role="alert">{error}</p>}
      <ul>
        {lists.map((list) => (
          <li key={list.id}>
            <Link href={`/mylists/${list.id}`}>{list.name}</Link>
            <form onSubmit={(e) => rename(e, list.id)}>
              <input name="name" maxLength={50} defaultValue={list.name} required />
              <button>名前を変更</button>
              <button type="button" onClick={() => remove(list.id)}>削除</button>
            </form>
          </li>
        ))}
      </ul>
    </>
  );
}
