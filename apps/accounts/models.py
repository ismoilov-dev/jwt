from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=50)
    bio = models.TextField()
    avatar = models.ImageField(upload_to='images/')

    class Meta:
        verbose_name = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"


    def __str__(self):
        return self.phone_number
    
