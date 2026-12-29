"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function OrderStatus({ id }: { id: string }) {
  const [paid, setPaid] = useState(false);

  useEffect(() => {
    const check = () =>
      api<{ status: string }>(`/orders/${encodeURIComponent(id)}/`)
        .then((order) => setPaid(order.status === "paid"))
        .catch(() => setPaid(false));
    check();
    const timer = setInterval(check, 2000);
    return () => clearInterval(timer);
  }, [id]);

  return <h1>{paid ? "購入が完了しました" : "支払いを確認しています"}</h1>;
}
