from django.contrib import admin
from .models import Category, ChildCategory


class ChildCategoryInline(admin.TabularInline):
    model = ChildCategory
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    inlines = [ChildCategoryInline]


@admin.register(ChildCategory)
class ChildCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category']
    search_fields = ['name']
    list_filter = ['category']
