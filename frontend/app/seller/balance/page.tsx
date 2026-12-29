"use client";

import { useEffect, useState, type FormEvent } from "react";
import { api } from "@/lib/api";

type Balance = { reflected: number; available: number };
type Payout = { id: number; amount: number; status: string };

export default function Page() {
  const [balance, setBalance] = useState<Balance | null>(null);
  const [payouts, setPayouts] = useState<Payout[]>([]);
  const [error, setError] = useState("");
  const [sending, setSending] = useState(false);

  const showError = (e: unknown) => setError(e instanceof Error ? e.message : "エラーが発生しました。");

  async function load() {
    try {
      setPayouts(await api<Payout[]>("/seller/payouts/"));
      setBalance(await api<Balance>("/seller/balance/"));
    } catch (e) {
      showError(e);
    }
  }

  useEffect(() => {
    load();
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const amount = Number(new FormData(event.currentTarget).get("amount"));
    setSending(true);
    setError("");
    try {
      await api("/seller/payouts/", { amount });
      await load();
    } catch (e) {
      showError(e);
    } finally {
      setSending(false);
    }
  }

  if (!balance) return <p>{error || "読み込み中"}</p>;

  return (
    <>
      <h1>残高・出金</h1>
      <p>反映済み: {balance.reflected.toLocaleString()}円</p>
      <p>出金可能: {balance.available.toLocaleString()}円</p>
      <p>残高は90日以内に出金してください。</p>
      <form onSubmit={submit}>
        <input name="amount" type="number" min={1} max={balance.available} required />
        <button disabled={sending || balance.available <= 0}>出金</button>
      </form>
      {error && <p role="alert">{error}</p>}
      <ul>
        {payouts.map((p) => (
          <li key={p.id}>{p.amount.toLocaleString()}円 ({p.status})</li>
        ))}
      </ul>
    </>
  );
}
