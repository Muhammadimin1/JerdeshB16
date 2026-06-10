from django.db import models
from apps.users.models import User
from apps.category.models import ChildCategory
from apps.metro.models import Metro


class Ad(models.Model):
    STATUS_CHOICES = [
        ('active', 'Активно'),
        ('inactive', 'Неактивно'),
        ('sold', 'Продано'),
    ]

    CONDITION_CHOICES = [
        ('new', 'Новое'),
        ('used', 'Б/У'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ads')
    child_category = models.ForeignKey(ChildCategory, on_delete=models.SET_NULL, null=True, related_name='ads')
    metro = models.ForeignKey(Metro, on_delete=models.SET_NULL, null=True, blank=True, related_name='ads')

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default='used')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    address = models.CharField(max_length=255, blank=True, null=True)

    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class AdImage(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='ads/')
    is_main = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Фото объявления'
        verbose_name_plural = 'Фото объявлений'

    def __str__(self):
        return f'Фото для "{self.ad.title}"'
