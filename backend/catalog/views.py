from django.db.models import Avg, Count
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAuthenticated

from payments.permissions import IsSeller

from .filters import ProductFilter
from .models import Category, Product
from .permissions import IsOwner
from .serializers import CategorySerializer, ProductSerializer, SellerProductSerializer


class CategoryListView(generics.ListAPIView):
    permission_classes = [AllowAny]
    queryset = Category.objects.order_by("id")
    serializer_class = CategorySerializer


class SellerProductMixin:
    permission_classes = [IsAuthenticated, IsSeller, IsOwner]
    serializer_class = SellerProductSerializer

    def get_queryset(self):
        return Product.objects.filter(seller=self.request.user, deleted_at=None).order_by("-created_at")


class SellerProductListView(SellerProductMixin, generics.ListCreateAPIView):
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


class SellerProductDetailView(SellerProductMixin, generics.RetrieveUpdateDestroyAPIView):
    def perform_destroy(self, instance):
        instance.deleted_at = timezone.now()
        instance.save(update_fields=["deleted_at"])


class ProductPagination(PageNumberPagination):
    page_size = 12


class PublicProductMixin:
    permission_classes = [AllowAny]
    serializer_class = ProductSerializer
    queryset = (
        Product.objects.filter(deleted_at=None)
        .select_related("seller", "category")
        .annotate(rating_avg=Avg("reviews__rating"), review_count=Count("reviews"))
        .order_by("-created_at", "-id")
    )


class ProductListView(PublicProductMixin, generics.ListAPIView):
    pagination_class = ProductPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = ProductFilter


class ProductDetailView(PublicProductMixin, generics.RetrieveAPIView):
    pass
