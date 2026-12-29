from django.urls import path

from . import views

urlpatterns = [
    path("sellers/<int:pk>/", views.SellerView.as_view()),
    path("sellers/<int:pk>/follow/", views.FollowView.as_view()),
    path("following/", views.FollowingView.as_view()),
]
