from rest_framework.permissions import BasePermission

from .models import SellerAccount


class IsSeller(BasePermission):
    message = "販売者登録が必要です。"

    def has_permission(self, request, view):
        return SellerAccount.objects.filter(user_id=request.user.pk, is_ready=True).exists()
