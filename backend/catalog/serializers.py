from rest_framework import serializers

from .models import Category, Product
from .validators import product_file, thumbnail_file


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class SellerProductSerializer(serializers.ModelSerializer):
    thumbnail = serializers.FileField(validators=[thumbnail_file])
    file = serializers.FileField(validators=[product_file], write_only=True)

    class Meta:
        model = Product
        fields = ["id", "title", "description", "price", "category", "stock", "thumbnail", "file"]


class ProductSerializer(serializers.ModelSerializer):
    thumbnail = serializers.SerializerMethodField()
    seller_name = serializers.CharField(source="seller.display_name")
    category_name = serializers.CharField(source="category.name")
    rating_avg = serializers.FloatField(read_only=True, default=None)
    review_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Product
        fields = ["id", "title", "description", "price", "stock", "thumbnail", "seller", "seller_name", "category_name", "rating_avg", "review_count"]

    def get_thumbnail(self, product):
        return product.thumbnail.url if product.thumbnail else None
