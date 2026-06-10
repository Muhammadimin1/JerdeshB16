from django.urls import path
from .views import SocialNetworkListCreateView, SocialNetworkDetailView

urlpatterns = [
    path('', SocialNetworkListCreateView.as_view(), name='social-list'),
    path('<int:pk>/', SocialNetworkDetailView.as_view(), name='social-detail'),
]
