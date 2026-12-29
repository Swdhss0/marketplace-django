from rest_framework import serializers

from catalog.models import Product
from catalog.serializers import ProductSerializer

from .models import CartItem
from .services import has_purchased, is_sold_out


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.filter(deleted_at=None), source="product", write_only=True
    )

    class Meta:
        model = CartItem
        fields = ["id", "product", "product_id"]

    def validate_product_id(self, product):
        user = self.context["request"].user
        if product.seller_id == user.pk:
            raise serializers.ValidationError("自分の商品は購入できません。")
        if CartItem.objects.filter(user=user, product=product).exists():
            raise serializers.ValidationError("すでにカートに入っています。")
        if has_purchased(user, product):
            raise serializers.ValidationError("購入済みの商品です。")
        if is_sold_out(product):
            raise serializers.ValidationError("在庫がありません。")
        return product
