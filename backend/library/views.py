from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import MyList, MyListItem
from .serializers import MyListDetailSerializer, MyListItemSerializer, MyListSerializer


class OwnListMixin:
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MyList.objects.filter(user=self.request.user).order_by("id")


class MyListListView(OwnListMixin, generics.ListCreateAPIView):
    serializer_class = MyListSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MyListDetailView(OwnListMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MyListDetailSerializer


class MyListItemCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        mylist = generics.get_object_or_404(MyList, pk=pk, user=request.user)
        serializer = MyListItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        _, created = MyListItem.objects.get_or_create(mylist=mylist, product=serializer.validated_data["product_id"])
        if not created:
            return Response({"detail": "すでに追加されています。"}, status=400)
        return Response(status=201)


class MyListItemDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk, product_id):
        generics.get_object_or_404(MyListItem, mylist_id=pk, mylist__user=request.user, product_id=product_id).delete()
        return Response(status=204)
