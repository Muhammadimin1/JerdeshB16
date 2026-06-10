from django.urls import path
from .views import MetroListView

urlpatterns = [
    path('', MetroListView.as_view(), name='metro-list'),
]
