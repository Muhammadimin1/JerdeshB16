from django.contrib import admin
from .models import Metro


@admin.register(Metro)
class MetroAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'address']
    search_fields = ['name']