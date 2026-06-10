from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('apps.users.urls')),
    path('api/categories/', include('apps.category.urls')),
    path('api/metro/', include('apps.metro.urls')),
    path('api/social/', include('apps.social.urls')),
    path('api/ads/', include('apps.ad.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
