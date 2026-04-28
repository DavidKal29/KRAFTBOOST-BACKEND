from rest_framework import serializers
from .models import Category,Product, Brand


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','image','price']

class ProductInfoSerializer(serializers.ModelSerializer):
    category_id = serializers.CharField(source='category.id', read_only=True)
    brand_id = serializers.CharField(source='brand.id', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    brand_name = serializers.CharField(source='brand.name', read_only=True)

    class Meta:
        model = Product
        fields = '__all__'

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'



class EditProductDataSerializer(serializers.Serializer):
    name =  serializers.CharField(
        min_length=2, 
        max_length=50, 
        required=True,
        error_messages={
            'max_length': 'Máximo 50 caracteres en el nombre',
            'min_length': 'Mínimo 5 caracteres en el nombre',
            'required': 'El nombre es obligatorio',
            'blank': 'El nombre no puede estar en blanco',
        }
    )

    description =  serializers.CharField(
        min_length=10, 
        max_length=255, 
        required=True,
        error_messages={
            'max_length': 'Máximo 255 caracteres en la descripción',
            'min_length': 'Mínimo 10 caracteres en la descripción',
            'required': 'La descripción es obligatoria',
            'blank': 'La descripción no puede estar en blanco',
        }
    )

    stock =  serializers.IntegerField(
        min_value=0, 
        max_value=999, 
        required=True,
        error_messages={
            'max_value': 'El stock debe tener entre 0 y 999 unidades',
            'min_value': 'El stock debe tener entre 0 y 999 unidades',
            'invalid': 'El stock debe ser un número',
            'required': 'EL stock es obligatorio',
            'blank': 'El stock no puede estar en blanco',
        }
    )

    price =  serializers.DecimalField(
        max_digits=5,
        decimal_places=2,
        required=True,
        error_messages={
            'max_digits': 'El precio debe tener máximo 5 dígitos',
            'decimal_places': 'El precio solo puede tener 2 decimales',
            'invalid': 'El precio debe ser un decimal',
            'required': 'El precio es obligatorio',
            'blank': 'El precio no puede estar en blanco',
        }
    )

    brand_id =  serializers.IntegerField(
        min_value=1, 
        max_value=6, 
        required=True,
        error_messages={
            'max_value': 'El id de la marca debe estar entre 1 y 6',
            'min_value': 'El id de la marca debe estar entre 1 y 6',
            'invalid': 'El id de la marca debe ser un número',
            'required': 'La marca es obligatoria',
            'blank': 'La marca no puede estar en blanco',
        }
    )

    category_id =  serializers.IntegerField(
        min_value=1, 
        max_value=8, 
        required=True,
        error_messages={
            'max_value': 'El id de la categoría debe estar entre 1 y 8',
            'min_value': 'El id de la categoría debe estar entre 1 y 8',
            'invalid': 'El id de la categoría debe ser un número',
            'required': 'La categoría es obligatoria',
            'blank': 'La categoría no puede estar en blanco',
        }
    )

    def validate(self, data):
        for key, value in data.items():
            if isinstance(value, str):
                value = ' '.join(value.split()).strip()
                
                if key == 'name':
                    value = value.capitalize()
                
                if key == 'description':
                    value = value.title()
                
                data[key] = value 
        
        return data
    