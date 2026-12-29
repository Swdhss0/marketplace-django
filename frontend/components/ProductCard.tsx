import Stars from "./Stars";
import Link from "next/link";
import type { PublicProduct } from "@/lib/server";

export default function ProductCard({ product }: { product: PublicProduct }) {
  return (
    <li>
      <Link href={`/products/${product.id}`}>
        {product.thumbnail && <img className="thumb" src={product.thumbnail} alt="" />}
        <p>{product.title}</p>
      </Link>
      <p>{product.price.toLocaleString()}円 / {product.seller_name}</p>
      <Stars value={product.rating_avg} count={product.review_count} />
    </li>
  );
}
