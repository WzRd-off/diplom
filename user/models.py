from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class UserNeiron(models.Model):
    neiron_file = models.FileField(upload_to='files/', verbose_name='Файл нейромережі')
    profile_user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Користувач')

    class Meta:
        verbose_name = 'Нейромережа користувача'
        verbose_name_plural = 'Нейромережі користувачів'


class UserImage(models.Model):
    razpoz_img = models.ImageField(upload_to='images/', verbose_name='Зображення')
    objectimg = models.CharField(null=True, blank=True, max_length=50, verbose_name='Клас об\'єкта')
    objectveroit = models.CharField(null=True, blank=True, max_length=50, verbose_name='Ймовірність')
    profile_user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, verbose_name='Користувач')

    class Meta:
        verbose_name = 'Зображення користувача'
        verbose_name_plural = 'Зображення користувачів'