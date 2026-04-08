from rest_framework.test import APIClient
import pytest
from accounts.models import User
from django.contrib.auth.hashers import make_password

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def create_user(db):

    hashed_password = make_password('123456789aA$')

    User.objects.create(
        name='Name',
        lastname='Lastname',
        username='Username',
        email='testemail@gmail.com',
        password=hashed_password,
        role='client'
    )

def test_change_password(client, create_user):
    # Flujo entero, desde el envío de email hasta 
    # el cambio de contraseña, todo integrado
    
    incorrect_email = {
        'email':'incorrect@gmail.com',
    }

    correct_email = {
        'email':'testemail@gmail.com',
    }
    
    # Email no existente
    response = client.post('/accounts/forgotPassword/',incorrect_email)
    assert response.status_code == 404

    # Email correcto
    response = client.post('/accounts/forgotPassword/',correct_email)
    assert response.status_code == 200

    # Token obtenido directamente 
    token = User.objects.filter(email='testemail@gmail.com').first().recuperation_token

    correct_passwords = {
        "password":"987654321aA$",
        "confirm_password":"987654321aA$"
    }

    not_equal_passwords = {
        "password":"987654321aA$",
        "confirm_password":"1987654321aA$"
    }

    old_password_equals = {
        "password":"123456789aA$",
        "confirm_password":"123456789aA$"
    }

    incorrect_token = '19348rutyhfcnsmjkwo24uryhfjckdioeusiwo3jh4rfji3uhe'


    # Token incorrecto
    response = client.post(f'/accounts/changePassword/{incorrect_token}/',correct_passwords)
    assert response.status_code == 400
    data = response.json()
    assert data['error'] == 'Enlace de recuperación erróneo'

    # Contraseñas no coinciden
    response = client.post(f'/accounts/changePassword/{token}/',not_equal_passwords)
    assert response.status_code == 400
    data = response.json()
    assert data['error'] == 'Las contraseñas no coinciden'

    # Contraseña nueva es igual a la vieja
    response = client.post(f'/accounts/changePassword/{token}/',old_password_equals)
    assert response.status_code == 400
    data = response.json()
    assert data['error'] == 'La contraseña no puede ser igual a la anterior'

    # Contraseña nueva correcta
    response = client.post(f'/accounts/changePassword/{token}/',correct_passwords)
    assert response.status_code == 200

    # Intentar cambiar de nuevo con token expirado
    response = client.post(f'/accounts/changePassword/{token}/',correct_passwords)
    assert response.status_code == 400
    data = response.json()
    assert data['error'] == 'Enlace de recuperación expirado'
    