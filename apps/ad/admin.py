from django.contrib import admin
from .models import Ad, AdImage


class AdImageInline(admin.TabularInline):
    model = AdImage
    extra = 1


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'user', 'price', 'condition', 'status', 'created_at']
    search_fields = ['title', 'user__username']
    list_filter = ['status', 'condition', 'child_category__category']
    inlines = [AdImageInline]
    readonly_fields = ['views_count', 'created_at', 'updated_at']


@admin.register(AdImage)
class AdImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'ad', 'is_main']
