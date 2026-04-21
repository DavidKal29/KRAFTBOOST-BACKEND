from django.db import models
from products.models import Product
from accounts.models import User


class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    number = models.CharField(max_length=100, default='1')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=150)
    phone = models.IntegerField()
    door = models.IntegerField()
    city = models.CharField(max_length=100)
    province = models.CharField(max_length=100)
    postal_code = models.IntegerField()

    status = models.CharField(max_length=50,default='pending')


class OrderDetails(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

