"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function FollowButton({ sellerId }: { sellerId: number }) {
  const [following, setFollowing] = useState<boolean | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<{ is_following: boolean }>(`/sellers/${sellerId}/`)
      .then((s) => setFollowing(s.is_following))
      .catch((e: Error) => setError(e.message));
  }, [sellerId]);

  async function toggle() {
    try {
      await api(`/sellers/${sellerId}/follow/`, undefined, following ? "DELETE" : "POST");
      setFollowing(!following);
      setError("");
    } catch (e) {
      setError(e instanceof Error ? e.message : "エラーが発生しました。");
    }
  }

  return (
    <>
      {following !== null && <button onClick={toggle}>{following ? "フォロー解除" : "フォローする"}</button>}
      {error && <p role="alert">{error}</p>}
    </>
  );
}
