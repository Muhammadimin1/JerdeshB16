import django_filters
from .models import Ad, Category, Metro


class AdFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    category = django_filters.NumberFilter(field_name='child_category__category__id')
    child_category = django_filters.NumberFilter(field_name='child_category__id')
    metro = django_filters.NumberFilter(field_name='metro__id')
    condition = django_filters.CharFilter(field_name='condition')
    status = django_filters.CharFilter(field_name='status')

    class Meta:
        model = Ad
        fields = ['min_price', 'max_price', 'category', 'child_category', 'metro', 'condition', 'status']
