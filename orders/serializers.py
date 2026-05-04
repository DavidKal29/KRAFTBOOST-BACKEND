from rest_framework import serializers
from .models import Order, OrderDetails
from products.models import Product
from accounts.models import User

class OrderSerializer(serializers.ModelSerializer):

    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model=Order
        fields=['id','number','created_at','total_price','status','user_username']

class FullOrderSerializer(serializers.ModelSerializer):

    class Meta:
        model=Order
        fields='__all__'

class OrderDetailsSerializer(serializers.ModelSerializer):
    product_image = serializers.CharField(source='product.image', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)


    class Meta:
        model=OrderDetails
        fields='__all__'