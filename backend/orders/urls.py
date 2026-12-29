from django.urls import path

from . import views

urlpatterns = [
    path("cart/", views.CartView.as_view()),
    path("cart/items/", views.CartItemCreateView.as_view()),
    path("cart/items/<int:pk>/", views.CartItemDeleteView.as_view()),
    path("checkout/", views.CheckoutView.as_view()),
    path("orders/<int:pk>/", views.OrderDetailView.as_view()),
    path("purchases/", views.PurchaseListView.as_view()),
    path("products/<int:pk>/download/", views.DownloadView.as_view()),
]
