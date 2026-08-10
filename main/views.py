# from rest_framework.generics import ListAPIView
# from rest_framework import generics, permissions
# from rest_framework.filters import SearchFilter, OrderingFilter
# from django_filters.rest_framework import DjangoFilterBackend
# from .models import Ad, Category, ChildCategory, Metro, SocialNetwork
# from .serializers import (
#     AdListSerializer, AdDetailSerializer, AdCreateUpdateSerializer,
#     CategorySerializer, ChildCategorySerializer,
#     MetroSerializer, SocialNetworkSerializer, UserFavoriteAdListSerializer
# )
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from rest_framework import status
# from .filters import AdFilter
# from .permissions import IsOwnerOrReadOnly


# from rest_framework import generics, permissions
# from rest_framework.filters import SearchFilter, OrderingFilter
# from django_filters.rest_framework import DjangoFilterBackend


# class AdListCreateView(generics.ListCreateAPIView):
#     queryset = Ad.objects.filter(
#         status='active'
#     ).select_related(
#         'user',
#         'child_category',
#         'child_category__category',
#         'metro'
#     ).prefetch_related('images')

#     filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
#     filterset_class = AdFilter
#     search_fields = ['title', 'description']
#     ordering_fields = ['price', 'created_at', 'views_count']
#     ordering = ['-created_at']

#     def get_serializer_class(self):
#         if self.request.method == 'POST':
#             return AdCreateUpdateSerializer
#         return AdListSerializer

#     def get_permissions(self):
#         if self.request.method == 'POST':
#             return [permissions.IsAuthenticated()]
#         return [permissions.AllowAny()]

# class AdDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Ad.objects.select_related(
#         'user', 'child_category', 'child_category__category', 'metro'
#     ).prefetch_related('images')
#     permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

#     def get_serializer_class(self):
#         if self.request.method in ['PUT', 'PATCH']:
#             return AdCreateUpdateSerializer
#         return AdDetailSerializer

#     def retrieve(self, request, *args, **kwargs):
#         instance = self.get_object()
#         Ad.objects.filter(pk=instance.pk).update(views_count=instance.views_count + 1)
#         return super().retrieve(request, *args, **kwargs)


# class MyAdListView(generics.ListAPIView):
#     serializer_class = AdListSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         return Ad.objects.filter(user=self.request.user).select_related(
#             'child_category', 'child_category__category', 'metro'
#         ).prefetch_related('images')


# class UserFavoriteAdListView(ListAPIView):
#     serializer_class = UserFavoriteAdListSerializer
#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):
#         return Ad.objects.filter(
#             favorite=True,

#         )


# class AddFavoriteAdView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request, ad_id):
#         try:
#             ad = Ad.objects.get(id=ad_id)
#         except Ad.DoesNotExist:
#             return Response(
#                 {"error": "Объявление не найдено"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         ad.favorite = True
#         ad.save()

#         return Response(
#             {"message": "Добавлено в избранное"},
#             status=status.HTTP_200_OK
#         )


# class CategoryListView(generics.ListAPIView):
#     queryset = Category.objects.prefetch_related('children').all()
#     serializer_class = CategorySerializer
#     permission_classes = [permissions.AllowAny]


# class ChildCategoryListView(generics.ListAPIView):
#     serializer_class = ChildCategorySerializer
#     permission_classes = [permissions.AllowAny]

#     def get_queryset(self):
#         return ChildCategory.objects.filter(category_id=self.kwargs['category_id'])


# class MetroListView(generics.ListAPIView):
#     queryset = Metro.objects.all()
#     serializer_class = MetroSerializer
#     permission_classes = [permissions.AllowAny]
#     filter_backends = [SearchFilter]
#     search_fields = ['name', 'line']


# class SocialNetworkListCreateView(generics.ListCreateAPIView):
#     serializer_class = SocialNetworkSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         return SocialNetwork.objects.filter(user=self.request.user)


# class SocialNetworkDetailView(generics.RetrieveUpdateDestroyAPIView):
#     serializer_class = SocialNetworkSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         return SocialNetwork.objects.filter(user=self.request.user)



from rest_framework.permissions import IsAuthenticated

from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render
from .models import TelegramMessage

from .models import Ad, Category, ChildCategory, Metro, SocialNetwork
from .serializers import (
    AdSerializer,
    AdListSerializer,
    AdDetailSerializer,
    AdCreateUpdateSerializer,
    CategorySerializer,
    ChildCategorySerializer,
    MetroSerializer,
    SocialNetworkSerializer,
    UserFavoriteAdListSerializer,
)
from .permissions import IsOwnerOrReadOnly
from .filters import AdFilter



class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.select_related(
        "user",
        "child_category",
        "child_category__category",
        "metro"
    ).prefetch_related("images")

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = AdFilter
    search_fields = ["title", "description"]
    ordering_fields = ["price", "created_at", "views_count"]
    ordering = ["-premium", "-created_at"]

    def get_queryset(self):
        if self.action == "list":
            return self.queryset.filter(status="active")
        return self.queryset

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return AdCreateUpdateSerializer

        if self.action == "retrieve":
            return AdDetailSerializer

        if self.action == "favorites":
            return AdListSerializer

        return AdListSerializer

    def get_permissions(self):
        if self.action in [
            "create",
            "favorite",
            "favorites",
        ]:
            return [permissions.IsAuthenticated()]

        if self.action in [
            "update",
            "partial_update",
            "destroy",
        ]:
            return [
                permissions.IsAuthenticated(),
                IsOwnerOrReadOnly(),
            ]

        return [permissions.AllowAny()]

    @action(
        detail=True,
        methods=["post", "delete"],
        permission_classes=[permissions.AllowAny]
    )
    def favorite(self, request, pk=None):
        ad = self.get_object()

        if request.method == "POST":
            ad.favorites.add(request.user)
            return Response(
                {"message": "Добавлено в избранное"},
                status=status.HTTP_200_OK,
            )

        ad.favorites.remove(request.user)
        return Response(
            {"message": "Удалено из избранного"},
            status=status.HTTP_200_OK,
        )

    @action(
        detail=False,
        methods=["get"],
        permission_classes=[permissions.AllowAny]
    )
    def favorites(self, request):
        ads = Ad.objects.filter(favorites=request.user)
        serializer = AdListSerializer(ads, many=True)
        return Response(serializer.data)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Category.objects.prefetch_related(
        'children'
    )

    serializer_class = CategorySerializer

    @action(
        detail=True,
        methods=['get']
    )
    def children(self, request, pk=None):

        queryset = ChildCategory.objects.filter(
            category_id=pk
        )

        serializer = ChildCategorySerializer(
            queryset,
            many=True
        )

        return Response(serializer.data)


class MetroViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Metro.objects.all()

    serializer_class = MetroSerializer

    filter_backends = [SearchFilter]

    search_fields = [
        'name',
        'line'
    ]


class SocialNetworkViewSet(viewsets.ModelViewSet):

    serializer_class = SocialNetworkSerializer

    permission_classes = [
        permissions.IsAuthenticated
    ]

    def get_queryset(self):

        return SocialNetwork.objects.filter(
            user=self.request.user
        )


    

class AdPaidViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AdSerializer

    def get_queryset(self):
        return Ad.objects.filter(paid=True)
    

def telegram_messages(request):
    messages = TelegramMessage.objects.all().order_by("-id")

    return render(request, "main/telegram_messages.html", {
        "messages": messages
    })