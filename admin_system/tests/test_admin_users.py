import pytest
from rest_framework.test import APIClient
from accounts.models import User

@pytest.fixture
def create_users(db):

    #Usuario administrador
    User.objects.create_user(
        id=1,
        first_name='Admin',
        last_name='Admin',
        username='admin',
        email='admin@gmail.com',
        password='123456789aA$',
        role='admin'
    )
    

    #20 Usuarios al azar
    for i in range(20):
        User.objects.create_user(
            id=i+2,
            first_name='Client',
            last_name='Client',
            username=f'client{i+1}',
            email=f'client{i+1}@gmail.com',
            password='123456789aA$',
            role='client'
        )


# Cliente con rol de admin
@pytest.fixture
def admin_client(create_users):

    client = APIClient()

    response = client.post('/accounts/login/', {
        'email': 'admin@gmail.com',
        'password': '123456789aA$'
    })

    data = response.json()
    session_token = data['session_token']

    client.credentials(HTTP_AUTHORIZATION=f'Bearer {session_token}')
    return client


# Cliente normal
@pytest.fixture
def normal_client(client, create_users):

    client = APIClient()

    response = client.post('/accounts/login/', {
        'email': 'client1@gmail.com',
        'password': '123456789aA$'
    })

    data = response.json()
    session_token = data['session_token']

    client.credentials(HTTP_AUTHORIZATION=f'Bearer {session_token}')
    return client



def test_users(admin_client, normal_client, create_users):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.get('/admin_system/users/')
    assert response.status_code == 403

    # Un admin puede acceder y además ver con éxito que 
    # están los 20 usuarios registrados
    response = admin_client.get('/admin_system/users/')
    assert response.status_code == 200
    data = response.json()
    assert len(data['users']) == 20


def test_user_data(admin_client, normal_client, create_users):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.get('/admin_system/userData/2')
    assert response.status_code == 403

    # Un admin puede acceder y ver al usuario
    response = admin_client.get('/admin_system/userData/2')
    assert response.status_code == 200

    # Un admin no puede visualizar usuarios adminsitradores
    response = admin_client.get('/admin_system/userData/1')
    assert response.status_code == 404

    # Si el usuario no existe no es posible obtener sus datos
    response = admin_client.get('/admin_system/userData/1')
    assert response.status_code == 404


def test_edit_user_data(admin_client, normal_client, create_users):

    new_data = {
        'first_name': 'Name',
        'last_name': 'Lastname',
        'email': 'newemail@gmail.com',
        'username': 'newusername'
    }
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.post('/admin_system/editUserData/5', new_data)
    assert response.status_code == 403

    # Un admin puede cambiar los datos de cualquier usuario cliente
    response = admin_client.post('/admin_system/editUserData/5', new_data)
    assert response.status_code == 200

    # Si intenta cambiarlos otra vez, no puede porque son los mismos datos
    response = admin_client.post('/admin_system/editUserData/5', new_data)
    assert response.status_code == 400

    # Un admin no puede editar los datos de un admin
    response = admin_client.post('/admin_system/editUserData/1', new_data)
    assert response.status_code == 404

    # Tampoco puede cambiar los datos de un usuario inexistente
    response = admin_client.post('/admin_system/editUserData/100000000000', new_data)
    assert response.status_code == 404



def test_delete_user(admin_client, normal_client, create_users):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.delete('/admin_system/deleteUser/5')
    assert response.status_code == 403

    # Un admin puede acceder y borrar a un usuario
    response = admin_client.delete('/admin_system/deleteUser/5')
    assert response.status_code == 200

    # Un admin no puede borrar un usuario ya borrado o inexistente
    response = admin_client.delete('/admin_system/deleteUser/5')
    assert response.status_code == 404

    # Un admin no puede borrar usuarios administradores
    response = admin_client.delete('/admin_system/deleteUser/1')
    assert response.status_code == 404

    