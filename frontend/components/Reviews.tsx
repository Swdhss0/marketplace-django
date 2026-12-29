"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState, type FormEvent } from "react";
import { api, type User } from "@/lib/api";
import Stars from "./Stars";

type Review = { id: number; user: number; user_name: string; rating: number; comment: string };

export default function Reviews({ productId }: { productId: number }) {
  const router = useRouter();
  const [reviews, setReviews] = useState<Review[] | null>(null);
  const [user, setUser] = useState<User | null>(null);
  const [error, setError] = useState("");
  const path = `/products/${productId}/reviews/`;
  const mine = reviews?.find((r) => r.user === user?.id);

  const showError = (e: unknown) => setError(e instanceof Error ? e.message : "エラーが発生しました。");
  const load = () => api<Review[]>(path).then(setReviews).catch(showError);

  useEffect(() => {
    load();
    api<User>("/auth/me/").then(setUser).catch(() => setUser(null));
  }, [path]);

  async function send(url: string, body: object | undefined, method: string) {
    setError("");
    try {
      await api(url, body, method);
      await load();
      router.refresh();
    } catch (e) {
      showError(e);
    }
  }

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const body = Object.fromEntries(new FormData(event.currentTarget));
    send(mine ? `/reviews/${mine.id}/` : path, body, mine ? "PATCH" : "POST");
  }

  if (!reviews) return <p>{error || "読み込み中"}</p>;

  return (
    <section>
      <h2>レビュー</h2>
      <ul>
        {reviews.map((r) => (
          <li key={r.id}>
            <Stars value={r.rating} /> {r.user_name}
            <p>{r.comment}</p>
          </li>
        ))}
      </ul>
      {user && (
        <form key={mine?.id ?? "new"} onSubmit={submit}>
          <select name="rating" defaultValue={mine?.rating ?? 5}>
            {[5, 4, 3, 2, 1].map((n) => <option key={n} value={n}>星{n}</option>)}
          </select>
          <textarea name="comment" defaultValue={mine?.comment} placeholder="コメント" />
          <button>{mine ? "更新" : "投稿"}</button>
          {mine && (
            <button type="button" onClick={() => send(`/reviews/${mine.id}/`, undefined, "DELETE")}>削除</button>
          )}
        </form>
      )}
      {error && <p role="alert">{error}</p>}
    </section>
  );
}
