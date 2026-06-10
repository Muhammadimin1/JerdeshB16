from rest_framework import serializers
from .models import Metro


class MetroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metro
        fields = ['id', 'name', 'address']