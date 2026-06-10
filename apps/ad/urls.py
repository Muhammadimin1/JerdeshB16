from django.urls import path
from .views import AdListView, AdCreateView, AdDetailView, MyAdListView

urlpatterns = [
    path('', AdListView.as_view(), name='ad-list'),
    path('create/', AdCreateView.as_view(), name='ad-create'),
    path('my/', MyAdListView.as_view(), name='my-ads'),
    path('<int:pk>/', AdDetailView.as_view(), name='ad-detail'),
]
