import AddToMyList from "@/components/AddToMyList";
import Reviews from "@/components/Reviews";
import Stars from "@/components/Stars";
import AddToCart from "@/components/AddToCart";
import { get, type PublicProduct } from "@/lib/server";

export default async function Page({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const product = await get<PublicProduct>(`/products/${encodeURIComponent(id)}/`);

  return (
    <article className="detail">
      <div>
      <h1>{product.title}</h1>
      {product.thumbnail && <img src={product.thumbnail} alt="" className="thumb" />}
      </div>
      <div>
      <Stars value={product.rating_avg} count={product.review_count} />
      <p className="price">{product.price.toLocaleString()}円</p>
      <p>{product.category_name} / <a href={`/sellers/${product.seller}`}>{product.seller_name}</a></p>
      <p>在庫: {product.stock ?? "無限"}</p>
      <p>{product.description}</p>
      <AddToCart productId={product.id} />
      <AddToMyList productId={product.id} />
      </div>
      <Reviews productId={product.id} />
    </article>
  );
}
