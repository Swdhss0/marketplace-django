import Link from "next/link";
import FollowButton from "@/components/FollowButton";
import ProductCard from "@/components/ProductCard";
import { get, type PublicProduct } from "@/lib/server";

type Props = { params: Promise<{ id: string }>; searchParams: Promise<{ page?: string }> };
type Result = { next: string | null; previous: string | null; results: PublicProduct[] };

export default async function Page({ params, searchParams }: Props) {
  const { id } = await params;
  const page = Number((await searchParams).page ?? 1);
  const seller = await get<{ id: number; display_name: string }>(`/sellers/${encodeURIComponent(id)}/`);
  const data = await get<Result>(`/products/?${new URLSearchParams({ seller: String(seller.id), page: String(page) })}`);

  return (
    <>
      <h1>{seller.display_name}</h1>
      <FollowButton sellerId={seller.id} />
      <ul className="grid">{data.results.map((p) => <ProductCard key={p.id} product={p} />)}</ul>
      {data.previous && <Link href={`/sellers/${seller.id}?page=${page - 1}`}>前へ</Link>}{" "}
      {data.next && <Link href={`/sellers/${seller.id}?page=${page + 1}`}>次へ</Link>}
    </>
  );
}
