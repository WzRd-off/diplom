from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class UserNeiron(models.Model):
    neiron_file = models.FileField(upload_to='files/')
    profile_user = models.ForeignKey(User, on_delete=models.CASCADE)


class UserImage(models.Model):
    razpoz_img = models.ImageField(upload_to='images/')
    objectimg = models.CharField(null=True, blank=True, max_length=50)
    objectveroit = models.CharField(null=True, blank=True, max_length=50)
    profile_user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)