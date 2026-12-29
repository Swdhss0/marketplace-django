from django.urls import path

from . import views

urlpatterns = [
    path("onboarding/", views.OnboardingView.as_view()),
    path("status/", views.SellerStatusView.as_view()),
    path("balance/", views.BalanceView.as_view()),
    path("payouts/", views.PayoutView.as_view()),
]
