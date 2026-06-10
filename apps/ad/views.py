from rest_framework import generics, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Ad
from .serializers import AdListSerializer, AdDetailSerializer, AdCreateUpdateSerializer
from .filters import AdFilter
from .permissions import IsOwnerOrReadOnly


class AdListView(generics.ListAPIView):
    queryset = Ad.objects.filter(status='active').select_related(
        'user', 'child_category', 'child_category__category', 'metro'
    ).prefetch_related('images')
    serializer_class = AdListSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = AdFilter
    search_fields = ['title', 'description']
    ordering_fields = ['price', 'created_at', 'views_count']
    ordering = ['-created_at']


class AdCreateView(generics.CreateAPIView):
    serializer_class = AdCreateUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]


class AdDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ad.objects.select_related(
        'user', 'child_category', 'child_category__category', 'metro'
    ).prefetch_related('images')
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return AdCreateUpdateSerializer
        return AdDetailSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # увеличиваем счётчик просмотров
        Ad.objects.filter(pk=instance.pk).update(views_count=instance.views_count + 1)
        return super().retrieve(request, *args, **kwargs)


class MyAdListView(generics.ListAPIView):
    serializer_class = AdListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Ad.objects.filter(user=self.request.user).select_related(
            'child_category', 'child_category__category', 'metro'
        ).prefetch_related('images')
