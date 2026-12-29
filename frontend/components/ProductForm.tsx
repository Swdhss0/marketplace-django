"use client";

import { useEffect, useState, type FormEvent } from "react";
import { api, type Category, type Product } from "@/lib/api";

export default function ProductForm({ id }: { id?: string }) {
  const [categories, setCategories] = useState<Category[]>([]);
  const [product, setProduct] = useState<Product | null>(null);
  const [error, setError] = useState("");

  const showError = (e: unknown) => setError(e instanceof Error ? e.message : "エラーが発生しました。");

  useEffect(() => {
    api<Category[]>("/categories/").then(setCategories).catch(showError);
    if (id) api<Product>(`/seller/products/${id}/`).then(setProduct).catch(showError);
  }, [id]);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    for (const name of ["thumbnail", "file"]) {
      const value = data.get(name);
      if (value instanceof File && value.size === 0) data.delete(name);
    }
    try {
      await api(id ? `/seller/products/${id}/` : "/seller/products/", data, id ? "PATCH" : "POST");
      window.location.assign("/seller/products");
    } catch (e) {
      showError(e);
    }
  }

  if (!categories.length || (id && !product)) return <p>{error || "読み込み中"}</p>;

  return (
    <form className="panel" onSubmit={submit}>
      <h1>{id ? "商品の編集" : "商品の出品"}</h1>
      <p><input name="title" placeholder="商品名" defaultValue={product?.title} required /></p>
      <p><textarea name="description" placeholder="説明" defaultValue={product?.description} /></p>
      <p><input name="price" type="number" min={100} placeholder="価格" defaultValue={product?.price} required /></p>
      <p>
        <select name="category" defaultValue={product?.category}>
          {categories.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}
        </select>
      </p>
      <p><input name="stock" type="number" min={0} placeholder="在庫（空欄は無限）" defaultValue={product?.stock ?? ""} /></p>
      <p><label>サムネイル <input name="thumbnail" type="file" accept=".jpg,.jpeg,.png,.webp" required={!id} /></label></p>
      <p><label>商品ファイル <input name="file" type="file" accept=".jpg,.jpeg,.png,.webp,.mp4,.pdf" required={!id} /></label></p>
      {error && <p role="alert">{error}</p>}
      <button>保存</button>
    </form>
  );
}
