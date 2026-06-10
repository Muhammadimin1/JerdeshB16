from django.db import models
from apps.users.models import User


class SocialNetwork(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_networks')
    name = models.CharField(max_length=100)
    url = models.URLField()

    class Meta:
        verbose_name = 'Соцсеть'
        verbose_name_plural = 'Соцсети'

    def __str__(self):
        return f'{self.user.username} — {self.name}'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_networks')
    platform = models.CharField(max_length=20)
    url = models.URLField()

    class Meta:
        verbose_name = 'Соцсеть'
        verbose_name_plural = 'Соцсети'
        unique_together = ['platform']

    def __str__(self):
        return f'{self.user.username} — {self.platform}'
