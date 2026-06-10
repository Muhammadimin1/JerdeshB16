from rest_framework import serializers
from .models import Ad, AdImage
from apps.users.serializers import UserPublicSerializer
from apps.category.serializers import ChildCategorySerializer
from apps.metro.serializers import MetroSerializer


class AdImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdImage
        fields = ['id', 'image', 'is_main']


class AdListSerializer(serializers.ModelSerializer):
    main_image = serializers.SerializerMethodField()
    user = UserPublicSerializer(read_only=True)
    child_category = ChildCategorySerializer(read_only=True)
    metro = MetroSerializer(read_only=True)

    class Meta:
        model = Ad
        fields = [
            'id', 'title', 'price', 'condition', 'status',
            'address', 'metro', 'child_category', 'user',
            'main_image', 'views_count', 'created_at',
        ]

    def get_main_image(self, obj):
        image = obj.images.filter(is_main=True).first() or obj.images.first()
        if image:
            return AdImageSerializer(image, context=self.context).data
        return None


class AdDetailSerializer(serializers.ModelSerializer):
    images = AdImageSerializer(many=True, read_only=True)
    user = UserPublicSerializer(read_only=True)
    child_category = ChildCategorySerializer(read_only=True)
    metro = MetroSerializer(read_only=True)

    class Meta:
        model = Ad
        fields = [
            'id', 'title', 'description', 'price', 'condition', 'status',
            'address', 'metro', 'child_category', 'user',
            'images', 'views_count', 'created_at', 'updated_at',
        ]


class AdCreateUpdateSerializer(serializers.ModelSerializer):
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(), write_only=True, required=False
    )

    class Meta:
        model = Ad
        fields = [
            'title', 'description', 'price', 'condition', 'status',
            'address', 'metro', 'child_category', 'uploaded_images',
        ]

    def create(self, validated_data):
        images = validated_data.pop('uploaded_images', [])
        validated_data['user'] = self.context['request'].user
        ad = Ad.objects.create(**validated_data)
        for i, image in enumerate(images):
            AdImage.objects.create(ad=ad, image=image, is_main=(i == 0))
        return ad

    def update(self, instance, validated_data):
        images = validated_data.pop('uploaded_images', [])
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if images:
            instance.images.all().delete()
            for i, image in enumerate(images):
                AdImage.objects.create(ad=instance, image=image, is_main=(i == 0))
        return instance
