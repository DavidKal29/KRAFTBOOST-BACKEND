import re 
from rest_framework import serializers


def validate_password(value):
    if not value:
        return value
    if not re.search(r'[A-Z]', value):
        raise serializers.ValidationError('La contraseña debe tener al menos una letra mayúscula')
    if not re.search(r'[a-z]', value):
        raise serializers.ValidationError('La contraseña debe tener al menos una letra minúscula')
    if not re.search(r'\d', value):
        raise serializers.ValidationError('La contraseña debe tener al menos un número')
    if not re.search(r'[@$!%*?&]', value):
        raise serializers.ValidationError('La contraseña debe tener al menos un caracter especial')
    return value
