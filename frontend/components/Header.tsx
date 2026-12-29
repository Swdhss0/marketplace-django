"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, type User } from "@/lib/api";

const menu = [
  ["/cart", "カート"],
  ["/purchases", "購入履歴"],
  ["/mylists", "マイリスト"],
  ["/following", "フォロー中"],
  ["/seller/onboarding", "販売者登録"],
  ["/seller/products", "出品した商品"],
  ["/seller/balance", "残高"],
];

export default function Header() {
  const [user, setUser] = useState<User | null>(null);

  useEffect(() => {
    api<User>("/auth/me/").then(setUser).catch(() => setUser(null));
  }, []);

  async function logout() {
    await api("/auth/logout/", {});
    window.location.assign("/");
  }

  return (
    <header>
      <Link href="/" className="brand">マーケット</Link>
      <nav>
        {user ? (
          <>
            {menu.map(([href, label]) => <Link key={href} href={href}>{label}</Link>)}
            <span>{user.display_name}さん</span>
            <button onClick={logout}>ログアウト</button>
          </>
        ) : (
          <>
            <Link href="/login">ログイン</Link>
            <Link href="/register">会員登録</Link>
          </>
        )}
      </nav>
    </header>
  );
}
