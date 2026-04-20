from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    role = models.CharField(max_length=50)
    
    address = models.CharField(max_length=150, default='')
    phone = models.IntegerField(null=True, blank=True)
    door = models.IntegerField(null=True, blank=True)
    city = models.CharField(max_length=100, default='')
    province = models.CharField(max_length=100, default='')
    postal_code = models.IntegerField(null=True, blank=True)
    
    recuperation_token = models.CharField(max_length=255, default='', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)


