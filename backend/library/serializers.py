from rest_framework import serializers

from catalog.models import Product
from catalog.serializers import ProductSerializer

from .models import MyList


class MyListSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyList
        fields = ["id", "name"]


class MyListDetailSerializer(MyListSerializer):
    products = serializers.SerializerMethodField()

    class Meta(MyListSerializer.Meta):
        fields = ["id", "name", "products"]

    def get_products(self, mylist):
        products = (
            Product.objects.filter(mylistitem__mylist=mylist, deleted_at=None)
            .select_related("seller", "category")
            .order_by("-mylistitem__id")
        )
        return ProductSerializer(products, many=True).data


class MyListItemSerializer(serializers.Serializer):
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.filter(deleted_at=None))
