"use client";

import { useState, type FormEvent } from "react";
import { api } from "@/lib/api";

export default function AuthForm({ mode }: { mode: "login" | "register" }) {
  const [error, setError] = useState("");
  const title = mode === "login" ? "ログイン" : "会員登録";

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      await api(`/auth/${mode}/`, Object.fromEntries(new FormData(event.currentTarget)));
      window.location.assign("/");
    } catch (e) {
      setError(e instanceof Error ? e.message : "エラーが発生しました。");
    }
  }

  return (
    <form className="panel" onSubmit={submit}>
      <h1>{title}</h1>
      {mode === "register" && <p><input name="display_name" placeholder="表示名" required /></p>}
      <p><input name="email" type="email" placeholder="メールアドレス" required /></p>
      <p><input name="password" type="password" placeholder="パスワード" required /></p>
      {error && <p role="alert">{error}</p>}
      <button>{title}</button>
    </form>
  );
}
