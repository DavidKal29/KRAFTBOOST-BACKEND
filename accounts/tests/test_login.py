from rest_framework.test import APIClient
import pytest
from accounts.models import User

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def create_user(db):

    User.objects.create_user(
        first_name='Name',
        last_name='Lastname',
        username='Username',
        email='testemail@gmail.com',
        password='123456789aA$',
        role='client'
    )

def test_login(client, create_user):
    # Testing del login

    correct_data = {
        'email':'testemail@gmail.com',
        'password':'123456789aA$'
    }

    incorrect_email = {
        'email':'testemaiaaa1l@gmail.com',
        'password':'123456789aA$'
    }

    incorrect_password = {
        'email':'testemail@gmail.com',
        'password':'123456722a89aA$'
    }
    
    # Email incorrecto
    response = client.post('/accounts/login/',incorrect_email)
    assert response.status_code == 404

    # Contraseña incorrecta
    response = client.post('/accounts/login/',incorrect_password)
    assert response.status_code == 404

    # Todos los datos correctos
    response = client.post('/accounts/login/',correct_data)
    assert response.status_code == 200
    data = response.json()
    assert 'session_token' in data