from rest_framework import serializers
from .models import Favorite
from products.models import Product

class FavoriteSerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField(source='product.id', read_only=True)
    product_name = serializers.CharField(source='product.name',read_only=True)
    product_image = serializers.CharField(source='product.image',read_only=True)
    product_price = serializers.DecimalField(source='product.price',read_only=True,max_digits=10, decimal_places=2)
    
    class Meta:
        model=Favorite
        fields=['id','product_id','product_name','product_image','product_price']