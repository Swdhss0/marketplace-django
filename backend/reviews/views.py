from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from catalog.models import Product

from .models import Review
from .permissions import HasPurchased, IsAuthor
from .serializers import ReviewSerializer


class ReviewListView(generics.ListCreateAPIView):
    permission_classes = [HasPurchased]
    serializer_class = ReviewSerializer

    def get_product(self):
        return get_object_or_404(Product, pk=self.kwargs["pk"], deleted_at=None)

    def get_queryset(self):
        return Review.objects.filter(product=self.get_product()).select_related("user").order_by("-id")

    def perform_create(self, serializer):
        try:
            with transaction.atomic():
                serializer.save(user=self.request.user, product=self.get_product())
        except IntegrityError:
            raise ValidationError({"detail": "レビューは1商品につき1件です。"})


class ReviewDetailView(generics.UpdateAPIView, generics.DestroyAPIView):
    permission_classes = [IsAuthenticated, IsAuthor]
    serializer_class = ReviewSerializer
    queryset = Review.objects.all()
