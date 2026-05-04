import pytest
from rest_framework.test import APIClient
from accounts.models import User

@pytest.fixture
def create_users(db):

    #Usuario superadministrador
    User.objects.create_user(
        first_name='Superadmin',
        last_name='Superadmin',
        username='superadmin',
        email='superadmin@gmail.com',
        password='123456789aA$',
        role='superadmin'
    )

    #Usuario administrador
    User.objects.create_user(
        first_name='Admin',
        last_name='Admin',
        username='admin',
        email='admin@gmail.com',
        password='123456789aA$',
        role='admin'
    )
    
    User.objects.create_user(
        first_name='Client',
        last_name='Client',
        username='client',
        email='client@gmail.com',
        password='123456789aA$',
        role='client'
    )


# Cliente con rol de superadmin
@pytest.fixture
def superadmin_client(create_users):

    client = APIClient()

    response = client.post('/accounts/login/', {
        'email': 'superadmin@gmail.com',
        'password': '123456789aA$'
    })

    data = response.json()
    session_token = data['session_token']

    client.credentials(HTTP_AUTHORIZATION=f'Bearer {session_token}')
    return client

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
        'email': 'client@gmail.com',
        'password': '123456789aA$'
    })

    data = response.json()
    session_token = data['session_token']

    client.credentials(HTTP_AUTHORIZATION=f'Bearer {session_token}')
    return client



def test_create_new_user(superadmin_client, admin_client, normal_client, create_users):

    new_data = {
        'first_name': 'Name',
        'last_name': 'Lastname',
        'email': 'newemail@gmail.com',
        'username': 'newusername',
        'password':'123456789Aaa$ddsa1',
        'role':'client'
    }
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.post('/admin_system/createNewUser/', new_data)
    assert response.status_code == 403

    # Un administrador tampoco puede acceder aquí
    response = admin_client.post('/admin_system/createNewUser/', new_data)
    assert response.status_code == 403

    # Un super administrador si que puede crear un nuevo usuario
    response = superadmin_client.post('/admin_system/createNewUser/', new_data)
    assert response.status_code == 201

    # Pero no puede volver a crearlo porque ya existe
    response = superadmin_client.post('/admin_system/createNewUser/', new_data)
    assert response.status_code == 409



def test_change_role_user(superadmin_client, admin_client, normal_client, create_users):
    new_data = {
        'first_name': 'Name',
        'last_name': 'Lastname',
        'email': 'newemail@gmail.com',
        'username': 'newusername',
        'password':'123456789Aaa$ddsa1',
        'role':'client'
    }

    # Se crea el nuevo usuario
    response = superadmin_client.post('/admin_system/createNewUser/', new_data)
    assert response.status_code == 201

    # Id del usuario
    user_id = response.json()['user_id']
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.post(f'/admin_system/changeRoleUser/{user_id}', {'new_role':'admin'})
    assert response.status_code == 403

    # Un administrador tampoco puede acceder aquí
    response = admin_client.post(f'/admin_system/changeRoleUser/{user_id}', {'new_role':'admin'})
    assert response.status_code == 403

    # Un super administrador puede cambiar el rol
    response = superadmin_client.post(f'/admin_system/changeRoleUser/{user_id}', {'new_role':'admin'})
    assert response.status_code == 200

    # No se le puede cambiar el rol, si el usuario ya tiene ese rol
    response = superadmin_client.post(f'/admin_system/changeRoleUser/{user_id}', {'new_role':'admin'})
    assert response.status_code == 400

    # No se le puede cambiar el rol a uno que no sea cliente o admin
    response = superadmin_client.post(f'/admin_system/changeRoleUser/{user_id}', {'new_role':'fake'})
    assert response.status_code == 400

    # No se le puede cambiar el rol a un usuario inexistente
    response = superadmin_client.post('/admin_system/changeRoleUser/50000', {'new_role':'admin'})
    assert response.status_code == 404


    
   

    