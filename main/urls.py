# from django.urls import path
# from .views import (
#     AdListCreateView, AdDetailView, MyAdListView,
#     CategoryListView, ChildCategoryListView,
#     MetroListView,
#     SocialNetworkListCreateView, SocialNetworkDetailView,
#     UserFavoriteAdListView, AddFavoriteAdView
# )

# urlpatterns = [
#     path('ads/', AdListCreateView.as_view()),
#     path('ads/my/', MyAdListView.as_view(), name='my-ads'),
#     path('ads/<int:pk>/', AdDetailView.as_view(), name='ad-detail'),

#     path('ads/<int:ad_id>/favorites/', AddFavoriteAdView.as_view(), name='Add-favorite-ads'),
#     path('favorites/', UserFavoriteAdListView.as_view(), name='user-favorite-ads'),

#     path('categories/', CategoryListView.as_view(), name='category-list'),
#     path('categories/<int:category_id>/children/', ChildCategoryListView.as_view(), name='child-category-list'),

#     path('metro/', MetroListView.as_view(), name='metro-list'),
    
#     path('social-networks/', SocialNetworkListCreateView.as_view(), name='social-list'),
#     path('social-networks/<int:pk>/', SocialNetworkDetailView.as_view(), name='social-detail'),
# ]


from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    AdViewSet,
    CategoryViewSet,
    MetroViewSet,
    SocialNetworkViewSet,
    AdPaidViewSet
)
from .views import telegram_messages

router = DefaultRouter()

router.register(r'ads/paid', AdPaidViewSet, basename='paid-ads')

router.register(
    'ads',
    AdViewSet,
    basename='ads'
)

router.register(
    'categories',
    CategoryViewSet,
    basename='categories'
)

router.register(
    'metro',
    MetroViewSet,
    basename='metro'
)

router.register(
    'social-networks',
    SocialNetworkViewSet,
    basename='social-networks'
)

urlpatterns = [
    path("", include(router.urls)),

    path(
        "telegram/messages/",
        telegram_messages,
        name="telegram_messages"
    ),
]