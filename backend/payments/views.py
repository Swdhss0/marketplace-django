import logging

from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from stripe import StripeError

from . import services
from .models import Payout, SellerAccount
from .permissions import IsSeller
from .serializers import PayoutSerializer

logger = logging.getLogger(__name__)


class StripeView(APIView):
    permission_classes = [IsAuthenticated]

    def handle_exception(self, exc):
        if isinstance(exc, StripeError):
            logger.error("Stripe error: %s", exc)
            return Response({"detail": "Stripeとの通信に失敗しました。"}, status=502)
        return super().handle_exception(exc)


class OnboardingView(StripeView):
    def post(self, request):
        seller = services.get_or_create_seller(request.user)
        return Response({"onboarding_url": services.create_onboarding_url(seller)})


class SellerStatusView(StripeView):
    def get(self, request):
        seller = SellerAccount.objects.filter(user=request.user).first()
        if seller and not seller.is_ready:
            services.refresh_status(seller)
        return Response({"registered": bool(seller), "is_ready": bool(seller and seller.is_ready)})


class BalanceView(StripeView):
    permission_classes = [IsAuthenticated, IsSeller]

    def get(self, request):
        seller = get_object_or_404(SellerAccount, user=request.user)
        return Response(
            {"reflected": services.reflected_amount(seller), "available": services.available_amount(seller)}
        )


class PayoutView(StripeView):
    permission_classes = [IsAuthenticated, IsSeller]

    def get(self, request):
        seller = get_object_or_404(SellerAccount, user=request.user)
        services.sync_payouts(seller)
        payouts = Payout.objects.filter(seller=seller).order_by("-id")
        return Response(PayoutSerializer(payouts, many=True).data)

    def post(self, request):
        seller = get_object_or_404(SellerAccount, user=request.user)
        serializer = PayoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        payout = services.create_payout(seller, serializer.validated_data["amount"])
        return Response(PayoutSerializer(payout).data, status=201)
