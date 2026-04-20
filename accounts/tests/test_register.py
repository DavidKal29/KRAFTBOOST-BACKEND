from rest_framework.test import APIClient
import pytest
from django.contrib.auth.hashers import make_password

@pytest.fixture
def client():
    return APIClient()

base_data = {
    "first_name":"Test",
    "last_name":"Test",
    "username":"usernametest",
    "email":"test@gmail.com",
    "password":"123456722a89aA$",
    "confirm_password":"123456722a89aA$"
}


def test_register(client,db):
    # Se testea la función básica del register 
    # con todos los datos correctos
    
    data = base_data.copy()
    
    response = client.post('/accounts/register/',data,format='json')
    assert response.status_code == 201
    
    data = response.json()
    assert 'session_token' in data

def test_register_password_not_equal(client,db):
    #Se testea con las contraseñas distintas

    data = base_data.copy()
    data['confirm_password'] = "123456789876aaA&"

    response = client.post('/accounts/register/',data,format='json')
    assert response.status_code == 400
    
    data = response.json()
    assert data['error'] == 'Las contraseñas no coinciden'

def test_register_invalid_email(client,db):
    # Se testea con un email inválido

    data = base_data.copy()
    data['email'] = "invalidemail"


    response = client.post('/accounts/register/',data,format='json')
    assert response.status_code == 400
    
    data = response.json()
    assert data['error'] == 'EL email debe ser válido'

def test_register_username_is_required(client,db):
    # Se testea sin el campo username

    data = base_data.copy()
    del data['username']

    response = client.post('/accounts/register/',data,format='json')
    assert response.status_code == 400
    
    data = response.json()
    assert data['error'] == 'El username es obligatorio'