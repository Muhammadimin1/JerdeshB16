from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.users.models import User
from django.conf import settings


class Metro(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = 'metro_metro'
        verbose_name = _('Станция metro')
        verbose_name_plural = _('Станции metro')

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        db_table = 'category_category'
        verbose_name = _('Категория')
        verbose_name_plural = _('Категории')

    def __str__(self):
        return self.name


class ChildCategory(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='children')

    class Meta:
        db_table = 'category_childcategory'
        verbose_name = _('Подкатегория')
        verbose_name_plural = _('Подкатегории')

    def __str__(self):
        return f'{self.category.name} → {self.name}'


class Ad(models.Model):
    STATUS_CHOICES = [
        ('active', _('Активно')),      
        ('inactive', _('Неактивно')), 
        ('sold', _('Продано')),       
    ]

    CONDITION_CHOICES = [
        ('new', _('Новое')), 
        ('used', _('Б/У')),  
    ]

    premium = models.BooleanField(default=False)
    paid = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ads')
    child_category = models.ForeignKey(ChildCategory, on_delete=models.SET_NULL, null=True, related_name='ads')
    metro = models.ForeignKey(Metro, on_delete=models.SET_NULL, null=True, blank=True, related_name='ads')

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default='used')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    address = models.CharField(max_length=255, blank=True, null=True)
    favorite = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="favorite_ads", blank=True)

    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ads_ad'
        verbose_name = _('Объявление')
        verbose_name_plural = _('Объявления')
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class AdImage(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='ads/')
    is_main = models.BooleanField(default=False)

    class Meta:
        db_table = 'ads_adimage'
        verbose_name = _('Фото объявления')
        verbose_name_plural = _('Фото объявлений')

    def __str__(self):
        return f'Фото для "{self.ad.title}"'


class SocialNetwork(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_networks')
    name = models.CharField(max_length=100)
    platform = models.CharField(max_length=20)
    url = models.URLField()

    class Meta:
        db_table = 'social_socialnetwork'
        verbose_name = _('Соцсеть')
        verbose_name_plural = _('Соцсети')
        unique_together = ['user', 'platform']

    def __str__(self):
        return f'{self.user.username} — {self.platform}'# models.py



class TelegramMessage(models.Model):
    chat_id = models.BigIntegerField()
    username = models.CharField(max_length=255, blank=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.text