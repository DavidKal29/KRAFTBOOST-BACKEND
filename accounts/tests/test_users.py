import pytest
from rest_framework.test import APIClient
from accounts.models import User

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def create_user(db):

    User.objects.create_user(
        first_name='Name',
        last_name='Lastname',
        username='username',
        email='testemail@gmail.com',
        password='123456789aA$',
        role='client'
    )

@pytest.fixture
def auth_client(client, create_user):
    response = client.post('/accounts/login/', {
        'email': 'testemail@gmail.com',
        'password': '123456789aA$'
    })
    
    return client

def test_dashboard(auth_client, create_user):

    # Testear si se puede acceder con cliente logueado (debería dejar entrar sin problemas, 200 OK)
    response = auth_client.get('/accounts/dashboard/')

    assert response.status_code == 200

    # Testear si se puede acceder sin cliente (no debería dejar entrar, 403 Forbidden)

    client = APIClient()

    response = client.get('/accounts/dashboard/')

    assert response.status_code == 403


def test_edit_user(auth_client, create_user):

    old_data = {
        'first_name': 'Name',
        'last_name': 'Lastname',
        'email': 'testemail@gmail.com',
        'username': 'username'
    }

    new_data = {
        'first_name': 'Newname',
        'last_name': 'Newlastname',
        'email': 'newemail@email.test',
        'username': 'newusername45'
    }
    
    #Intentar cambiar datos enviando los mismos datos 
    # (debería mandar 400 Bad Request, ya que se necesita al menos un campo distinto)
    response = auth_client.post('/accounts/editUserData/', old_data)

    assert response.status_code == 400

    #Intentar cambiar datos enviando distintos datos
    # (debería cambiar los datos correctamente, 200 OK)
    response = auth_client.post('/accounts/editUserData/', new_data)

    assert response.status_code == 200


def test_delete_user(auth_client, create_user):

    #Intentar borrar la cuenta
    # (debería borrar todo, 200 OK)
    response = auth_client.delete('/accounts/deleteUser/')

    assert response.status_code == 200


def test_edit_and_delete_address(auth_client, create_user):

    new_data = {
        'address': 'Calle Test 56',
        'city': 'Ciudad Test',
        'postal_code': 11111,
        'province': 'Provincia Test',
        'door': 12,
        'phone': 999999999,
    }
    
    #Intentar cambiar los datos, que vienen vacíos por defecto
    # (debería cambiar los datos correctamente, 200 OK)
    response = auth_client.post('/accounts/editUserAddress/', new_data)

    assert response.status_code == 200

    #Intentar volver a cambiar los datos
    # (No debería dejar, ya que son los mismos datos, 400 Bad Request)
    response = auth_client.post('/accounts/editUserAddress/', new_data)

    assert response.status_code == 400

    #Intentar borrar la dirección de envío
    # (debería borrar todo, 200 OK)
    response = auth_client.delete('/accounts/deleteAddress/')

    assert response.status_code == 200

    #Intentar borrar la dirección otra vez
    # (no debería permitirlo, ya que ya fue borrada, 400 Bad Request)
    response = auth_client.delete('/accounts/deleteAddress/')

    assert response.status_code == 400


def test_logout(auth_client):
    # Hacer logout
    response = auth_client.get('/accounts/logout/')

    assert response.status_code == 200

    # Una vez cerrada la sesión, jamás se podrá acceder a otras rutas
    response = auth_client.get('/accounts/logout/')
    assert response.status_code == 403

    response = auth_client.get('/accounts/dashboard/')
    assert response.status_code == 403
