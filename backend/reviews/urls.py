from django.urls import path

from . import views

urlpatterns = [
    path("products/<int:pk>/reviews/", views.ReviewListView.as_view()),
    path("reviews/<int:pk>/", views.ReviewDetailView.as_view()),
]
