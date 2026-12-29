from django.shortcuts import get_object_or_404
from rest_framework.permissions import SAFE_METHODS, BasePermission

from catalog.models import Product
from orders.services import has_purchased


class HasPurchased(BasePermission):
    message = "購入者だけがレビューできます。"

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        product = get_object_or_404(Product, pk=view.kwargs["pk"], deleted_at=None)
        return request.user.is_authenticated and has_purchased(request.user, product)


class IsAuthor(BasePermission):
    def has_object_permission(self, request, view, review):
        return review.user_id == request.user.pk
