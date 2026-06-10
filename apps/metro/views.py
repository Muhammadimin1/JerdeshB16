from rest_framework import generics, permissions
from rest_framework.filters import SearchFilter
from .models import Metro
from .serializers import MetroSerializer


class MetroListView(generics.ListAPIView):
    queryset = Metro.objects.all()
    serializer_class = MetroSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [SearchFilter]
    search_fields = ['name', 'line']
