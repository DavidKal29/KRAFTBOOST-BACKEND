from rest_framework import serializers
from .utils import validate_password
from .models import User

class UserRegisterSerializer(serializers.Serializer):
    name =  serializers.CharField(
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

    lastname =  serializers.CharField(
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

    password =  serializers.CharField(
        min_length=8, 
        max_length=255, 
        required=True,
        error_messages={
            'max_length': 'Máximo 255 caracteres en la contraseña',
            'min_length': 'Mínimo 8 caracteres en la contraseña',
            'required': 'La contraseña es obligatoria',
            'blank': 'La contraseña no puede estar en blanco',
        }
    )

    confirm_password =  serializers.CharField(
        min_length=8, 
        max_length=255, 
        required=True,
        error_messages={
            'max_length': 'Máximo 255 caracteres en la contraseña',
            'min_length': 'Mínimo 8 caracteres en la contraseña',
            'required': 'La contraseña es obligatoria',
            'blank': 'La contraseña no puede estar en blanco',
        }
    )

    def validate(self, data):
        for key, value in data.items():
            if isinstance(value, str):
                value = ''.join(value.split()).strip()

                if key not in ['password', 'confirm_password','name','lastname']:
                    value = value.lower()
                
                if key in ['name', 'lastname']:
                    value = value.title()

                data[key] = value

        validate_password(data['password'])

        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError('Las contraseñas no coinciden')

        return data
        

class UserLoginSerializer(serializers.Serializer):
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

    password =  serializers.CharField(
        min_length=8, 
        max_length=255, 
        required=True,
        error_messages={
            'max_length': 'Máximo 255 caracteres en la contraseña',
            'min_length': 'Mínimo 8 caracteres en la contraseña',
            'required': 'La contraseña es obligatoria',
            'blank': 'La contraseña no puede estar en blanco',
        }
    )

    def validate(self, data):
        for key, value in data.items():
            if isinstance(value, str):
                value = ''.join(value.split()).strip()

                if key != 'password':
                    value = value.lower()

                data[key] = value

        return data

class UserForgotPasswordSerializer(serializers.Serializer):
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
                value = ''.join(value.split()).strip().lower()

                data[key] = value

        return data


class UserChangePasswordSerializer(serializers.Serializer):

    password =  serializers.CharField(
        min_length=8, 
        max_length=255, 
        required=True,
        error_messages={
            'max_length': 'Máximo 255 caracteres en la contraseña',
            'min_length': 'Mínimo 8 caracteres en la contraseña',
            'required': 'La contraseña es obligatoria',
            'blank': 'La contraseña no puede estar en blanco',
        }
    )

    confirm_password =  serializers.CharField(
        min_length=8, 
        max_length=255, 
        required=True,
        error_messages={
            'max_length': 'Máximo 255 caracteres en la contraseña',
            'min_length': 'Mínimo 8 caracteres en la contraseña',
            'required': 'La contraseña es obligatoria',
            'blank': 'La contraseña no puede estar en blanco',
        }
    )

    def validate(self, data):
        for key, value in data.items():
            if isinstance(value, str):
                value = ''.join(value.split()).strip()

                data[key] = value

        validate_password(data['password'])

        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError('Las contraseñas no coinciden')

        return data
    


class UserDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'lastname', 'email', 'username']
    
    

class EditUserDataSerializer(serializers.Serializer):
    name =  serializers.CharField(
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

    lastname =  serializers.CharField(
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
                
                if key in ['name', 'lastname']:
                    value = value.capitalize()
                else:
                    value = value.lower()
                
                data[key] = value

                
        
        return data
   

    