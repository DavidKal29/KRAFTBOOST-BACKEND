from rest_framework.serializers import ModelSerializer, CharField
from .models import Category,Product, Brand


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductCardSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','image','price']

class ProductInfoSerializer(ModelSerializer):
    category_name = CharField(source='category.name', read_only=True)
    brand_name = CharField(source='brand.name', read_only=True)

    class Meta:
        model = Product
        fields = '__all__'

class BrandSerializer(ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'