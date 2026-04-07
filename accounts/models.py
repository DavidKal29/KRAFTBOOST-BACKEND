from django.db import models
from products.models import Product


class User(models.Model):
    name = models.CharField(max_length=25)
    lastname = models.CharField(max_length=25)
    email = models.EmailField(max_length=150,unique=True)
    username = models.CharField(max_length=25,unique=True)
    password = models.CharField(max_length=255)
    role = models.CharField(max_length=50)
    address = models.CharField(max_length=150, default='')
    city = models.CharField(max_length=100, default='')
    postal_code = models.CharField(max_length=5, default='')
    recuperation_token = models.CharField(max_length=255, default='')
    created_at = models.DateTimeField(auto_now_add=True)

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'product')
