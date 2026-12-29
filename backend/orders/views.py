from urllib.parse import quote
from pathlib import Path
import logging
logger = logging.getLogger(__name__)

from django.http import HttpResponse
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from stripe import StripeError

from catalog.models import Product
from catalog.serializers import ProductSerializer

from .models import CartItem, Order
from .permissions import CanDownload
from .serializers import CartItemSerializer
from .services import start_checkout


class CartMixin:
    permission_classes = [IsAuthenticated]
    serializer_class = CartItemSerializer

    def get_queryset(self):
        return (
            CartItem.objects.filter(user=self.request.user, product__deleted_at=None)
            .select_related("product__seller", "product__category")
            .order_by("id")
        )


class CartView(CartMixin, generics.GenericAPIView):
    def get(self, request):
        items = self.get_queryset()
        total = sum(item.product.price for item in items)
        return Response({"items": self.get_serializer(items, many=True).data, "total": total})


class CartItemCreateView(CartMixin, generics.CreateAPIView):
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CartItemDeleteView(CartMixin, generics.DestroyAPIView):
    pass


class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            return Response({"checkout_url": start_checkout(request.user)})
        except StripeError as e:
            logger.error("Stripe error: %s", e)
            return Response({"detail": "Stripeとの通信に失敗しました。"}, status=502)

class OrderDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        order = generics.get_object_or_404(Order, pk=pk, user=request.user)
        return Response({"id": order.pk, "status": order.status, "total": order.total})


class PurchasePagination(PageNumberPagination):
    page_size = 12


class PurchaseListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProductSerializer
    pagination_class = PurchasePagination

    def get_queryset(self):
        return (
            Product.objects.filter(orderitem__order__user=self.request.user, orderitem__order__status="paid")
            .select_related("seller", "category")
            .order_by("-orderitem__order_id", "-id")
        )


class DownloadView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated, CanDownload]
    queryset = Product.objects.all()

    def get(self, request, pk):
        product = self.get_object()
        filename = quote(product.title + Path(product.file.name).suffix)
        response = HttpResponse()
        del response["Content-Type"]
        response["Content-Disposition"] = f"attachment; filename*=UTF-8''{filename}"
        response["X-Accel-Redirect"] = "/protected/" + quote(product.file.name.removeprefix("protected/"))
        return response
