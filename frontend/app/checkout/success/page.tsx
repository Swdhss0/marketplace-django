import OrderStatus from "@/components/OrderStatus";

export default async function Page({ searchParams }: { searchParams: Promise<{ order?: string }> }) {
  const { order = "" } = await searchParams;
  return <OrderStatus id={order} />;
}
