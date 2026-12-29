from django.urls import path

from . import views

urlpatterns = [
    path("categories/", views.CategoryListView.as_view()),
    path("products/", views.ProductListView.as_view()),
    path("products/<int:pk>/", views.ProductDetailView.as_view()),
    path("seller/products/", views.SellerProductListView.as_view()),
    path("seller/products/<int:pk>/", views.SellerProductDetailView.as_view()),
]
