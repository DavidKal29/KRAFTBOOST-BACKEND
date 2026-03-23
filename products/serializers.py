from rest_framework.serializers import ModelSerializer
from .models import Category,Product, Brand


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductCardSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','image','price']

class BrandSerializer(ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'