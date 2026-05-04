from rest_framework import serializers
from ..models import User
    
class UserDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','role', 'first_name', 'last_name', 'email', 'username', 'address', 'city', 'postal_code', 'phone', 'province', 'door','date_joined']


class UserInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','first_name','last_name','username','email','date_joined','role']
    

class EditUserDataSerializer(serializers.Serializer):
    first_name =  serializers.CharField(
        min_length=2, 
        max_length=25, 
        required=True,
        error_messages={
            'max_length': 'Máximo 25 caracteres en el nombre',
            'min_length': 'Mínimo 2 caracteres en el nombre',
            'required': 'El nombre es obligatorio',
            'blank': 'El nombre no puede estar en blanco',
        }
    )

    last_name =  serializers.CharField(
        min_length=2, 
        max_length=25, 
        required=True,
        error_messages={
            'max_length': 'Máximo 25 caracteres en el apellido',
            'min_length': 'Mínimo 2 caracteres en el apellido',
            'required': 'El apellido es obligatorio',
            'blank': 'El apellido no puede estar en blanco',
        }
    )

    username =  serializers.CharField(
        min_length=2, 
        max_length=15, 
        required=True,
        error_messages={
            'max_length': 'Máximo 15 caracteres en el username',
            'min_length': 'Mínimo 2 caracteres en el username',
            'required': 'El username es obligatorio',
            'blank': 'El username no puede estar en blanco',
        }
    )

    email =  serializers.EmailField(
        min_length=10, 
        max_length=150, 
        required=True,
        error_messages={
            'max_length': 'Máximo 150 caracteres en el email',
            'min_length': 'Mínimo 2 caracteres en el email',
            'invalid': 'EL email debe ser válido',
            'required': 'El email es obligatorio',
            'blank': 'El email no puede estar en blanco',
        }
    )

    def validate(self, data):
        for key, value in data.items():
            if isinstance(value, str):
                value = ''.join(value.split()).strip()
                
                if key in ['first_name', 'last_name']:
                    value = value.capitalize()
                else:
                    value = value.lower()
                
                data[key] = value

                
        
        return data
    


class EditUserAddressSerializer(serializers.Serializer):
    address =  serializers.CharField(
        min_length=5, 
        max_length=100, 
        required=False,
        allow_blank=True,
        error_messages={
            'max_length': 'Máximo 100 caracteres en el domicilio',
            'min_length': 'Mínimo 5 caracteres en el domicilio',
        }
    )

    door =  serializers.IntegerField(
        min_value=1, 
        max_value=999, 
        required=False,
        allow_null=True,
        error_messages={
            'max_value': 'La puerta debe tener entre 1 y 3 dígitos, y no ser 0',
            'min_value': 'La puerta debe tener entre 1 y 3 dígitos, y no ser 0',
            'invalid': 'La puerta debe ser un número',
        }
    )

    phone =  serializers.IntegerField(
        min_value=100000000, 
        max_value=999999999, 
        required=False,
        allow_null=True,
        error_messages={
            'max_value': 'El teléfono debe tener 9 dígitos',
            'min_value': 'El teléfono debe tener 9 dígitos',
            'invalid': 'El teléfono debe ser un número',
        }
    )

    postal_code =  serializers.IntegerField(
        min_value=11111, 
        max_value=99999, 
        required=False,
        allow_null=True,
        error_messages={
            'max_value': 'El código postal debe tener 5 dígitos',
            'min_value': 'El código postal debe tener 5 dígitos',
            'invalid': 'El código postal debe ser un número',
        }
    )


    city =  serializers.CharField(
        min_length=2, 
        max_length=50, 
        required=False,
        allow_blank=True,
        error_messages={
            'max_length': 'Máximo 50 caracteres en la ciudad',
            'min_length': 'Mínimo 2 caracteres en la ciudad',
        }
    )

    province =  serializers.CharField(
        min_length=2, 
        max_length=50, 
        required=False,
        allow_blank=True,
        error_messages={
            'max_length': 'Máximo 50 caracteres en la ciudad',
            'min_length': 'Mínimo 2 caracteres en la ciudad',
        }
    )

    

    def validate(self, data):
        for key, value in data.items():
            if isinstance(value, str):
                value = ' '.join(value.split()).strip()
                if key in ['city', 'address', 'province']:
                    value = value.title()

                data[key] = value
                
        
        return data
    
   

    