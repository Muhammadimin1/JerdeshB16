from django.contrib import admin
from .models import SocialNetwork


@admin.register(SocialNetwork)
class SocialNetworkAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'platform', 'url']
    search_fields = ['user__username', 'platform']
    list_filter = ['platform']
