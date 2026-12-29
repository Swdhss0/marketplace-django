"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

type Status = { registered: boolean; is_ready: boolean };

export default function Page() {
  const [status, setStatus] = useState<Status | null>(null);
  const [error, setError] = useState("");

  const showError = (e: unknown) => setError(e instanceof Error ? e.message : "エラーが発生しました。");

  useEffect(() => {
    api<Status>("/seller/status/").then(setStatus).catch(showError);
  }, []);

  async function start() {
    try {
      const { onboarding_url } = await api<{ onboarding_url: string }>("/seller/onboarding/", {});
      window.location.assign(onboarding_url);
    } catch (e) {
      showError(e);
    }
  }

  return (
    <>
      <h1>販売者登録</h1>
      {error && <p role="alert">{error}</p>}
      {status?.is_ready && <p>販売者登録済み</p>}
      {status && !status.is_ready && (
        <button onClick={start}>{status.registered ? "登録を続ける" : "登録する"}</button>
      )}
    </>
  );
}
