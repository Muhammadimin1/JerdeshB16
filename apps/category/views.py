from rest_framework import generics, permissions
from .models import Category, ChildCategory
from .serializers import CategorySerializer, ChildCategorySerializer


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.prefetch_related('children').all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class ChildCategoryListView(generics.ListAPIView):
    serializer_class = ChildCategorySerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return ChildCategory.objects.filter(category_id=self.kwargs['category_id'])
