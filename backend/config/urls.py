from django.contrib import admin
from django.urls import include, path

from payments.webhooks import stripe_webhook

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/webhooks/stripe/", stripe_webhook),
    path("api/auth/", include("accounts.urls")),
    path("api/seller/", include("payments.urls")),
    path("api/", include("catalog.urls")),
    path("api/", include("orders.urls")),
    path("api/", include("reviews.urls")),
    path("api/", include("library.urls")),
    path("api/", include("follows.urls")),
]
