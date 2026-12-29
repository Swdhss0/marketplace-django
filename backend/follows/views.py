from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from catalog.models import Product
from catalog.serializers import ProductSerializer

from .models import Follow


def get_seller(pk):
    return generics.get_object_or_404(User, pk=pk, deleted_at=None, selleraccount__is_ready=True)


class SellerView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        seller = get_seller(pk)
        following = request.user.is_authenticated and seller.followers.filter(follower=request.user).exists()
        return Response({"id": seller.pk, "display_name": seller.display_name, "is_following": following})


class FollowView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        seller = get_seller(pk)
        if seller.pk == request.user.pk:
            return Response({"detail": "自分はフォローできません。"}, status=400)
        Follow.objects.get_or_create(follower=request.user, seller=seller)
        return Response(status=201)

    def delete(self, request, pk):
        Follow.objects.filter(follower=request.user, seller_id=pk).delete()
        return Response(status=204)


class FollowingPagination(PageNumberPagination):
    page_size = 12


class FollowingView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProductSerializer
    pagination_class = FollowingPagination

    def get_follows(self):
        return Follow.objects.filter(follower=self.request.user, seller__deleted_at=None).select_related("seller")

    def get_queryset(self):
        return (
            Product.objects.filter(seller__in=self.get_follows().values("seller"), deleted_at=None)
            .select_related("seller", "category")
            .order_by("-created_at", "-id")
        )

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        response.data["sellers"] = [
            {"id": f.seller_id, "display_name": f.seller.display_name} for f in self.get_follows().order_by("id")
        ]
        return response
