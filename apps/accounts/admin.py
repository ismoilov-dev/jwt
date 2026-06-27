from django.contrib import admin
from .models import CustomUser
from django.contrib.auth.models import Group

admin.site.unregister(Group)

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username']

# Register your models here.
