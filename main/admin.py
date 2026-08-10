from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin
from .models import Ad, AdImage, Category, ChildCategory, Metro, SocialNetwork


class AdImageInline(admin.TabularInline):
    model = AdImage
    extra = 1


@admin.register(Ad)
class AdAdmin(TabbedTranslationAdmin):
    list_display = ['id', 'title', 'user', 'paid', 'price', 'condition', 'status', 'created_at']
    search_fields = ['title', 'user__username']
    list_filter = ['status', 'condition', 'child_category__category']
    inlines = [AdImageInline]
    readonly_fields = ['views_count', 'created_at', 'updated_at']


@admin.register(AdImage)
class AdImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'ad', 'is_main']


class ChildCategoryInline(admin.TabularInline):
    model = ChildCategory
    extra = 1


@admin.register(Category)
class CategoryAdmin(TabbedTranslationAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    inlines = [ChildCategoryInline]


@admin.register(ChildCategory)
class ChildCategoryAdmin(TabbedTranslationAdmin):
    list_display = ['id', 'name', 'category']
    search_fields = ['name']
    list_filter = ['category']


@admin.register(Metro)
class MetroAdmin(TabbedTranslationAdmin):
    list_display = ['id', 'name', 'address']
    search_fields = ['name']


@admin.register(SocialNetwork)
class SocialNetworkAdmin(TabbedTranslationAdmin):
    list_display = ['id', 'user', 'platform', 'url']
    search_fields = ['user__username', 'platform']
    list_filter = ['platform']
