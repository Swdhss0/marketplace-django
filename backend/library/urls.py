from django.urls import path

from . import views

urlpatterns = [
    path("mylists/", views.MyListListView.as_view()),
    path("mylists/<int:pk>/", views.MyListDetailView.as_view()),
    path("mylists/<int:pk>/items/", views.MyListItemCreateView.as_view()),
    path("mylists/<int:pk>/items/<int:product_id>/", views.MyListItemDeleteView.as_view()),
]
