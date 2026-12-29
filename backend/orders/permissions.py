from rest_framework.permissions import BasePermission

from .services import has_purchased


class CanDownload(BasePermission):
    def has_object_permission(self, request, view, product):
        user = request.user
        return user.is_staff or product.seller_id == user.pk or has_purchased(user, product)
