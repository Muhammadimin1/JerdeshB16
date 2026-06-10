from django.urls import path
from .views import CategoryListView, ChildCategoryListView

urlpatterns = [
    path('', CategoryListView.as_view(), name='category-list'),
    path('<int:category_id>/children/', ChildCategoryListView.as_view(), name='child-category-list'),
]
