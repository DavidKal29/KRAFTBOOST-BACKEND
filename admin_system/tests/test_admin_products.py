import pytest
from rest_framework.test import APIClient
from accounts.models import User
from products.models import Category, Brand, Product


@pytest.fixture
def setup(db):
    category = Category.objects.create(id=1,name='Category',image='')

    brand = Brand.objects.create(id=1,name='Brand')

    Product.objects.create(
        id=1,
        name='Product 1',
        price=0.99,
        category=category,
        brand=brand,
        description='',
        image='',
    )
        

    # Usuario administrador
    User.objects.create_user(
        id=1,
        first_name='Admin',
        last_name='Admin',
        username='admin',
        email='admin@gmail.com',
        password='123456789aA$',
        role='admin'
    )

    # Usuario cliente 
    User.objects.create_user(
        id=2,
        first_name='Client',
        last_name='Client',
        username='client',
        email='client1@gmail.com',
        password='123456789aA$',
        role='client'
    )


# Cliente con rol de admin
@pytest.fixture
def admin_client(setup):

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
def normal_client(client, setup):

    client = APIClient()

    response = client.post('/accounts/login/', {
        'email': 'client1@gmail.com',
        'password': '123456789aA$'
    })

    data = response.json()
    session_token = data['session_token']

    client.credentials(HTTP_AUTHORIZATION=f'Bearer {session_token}')
    return client



def test_set_active_product(admin_client, normal_client, setup):

    # Un cliente no puede acceder a esta ruta
    response = normal_client.post('/admin_system/setActiveProduct/1')
    assert response.status_code == 403

    # Un admin siempre puede acceder, y cambiar indefinidamente 
    # entre true y false el active del producto
    response = admin_client.post('/admin_system/setActiveProduct/1')
    assert response.status_code == 200

    # No se podrá cambiar el estado de un producto inexistente
    response = admin_client.post('/admin_system/setActiveProduct/10000000')
    assert response.status_code == 404

    # Tampoco si el id es inválido
    response = admin_client.post('/admin_system/setActiveProduct/qooidjnskio344dn')
    assert response.status_code == 400


def test_product_data(admin_client, normal_client, setup):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.get('/admin_system/productData/1')
    assert response.status_code == 403

    # Un admin puede acceder y ver el producto, las categorias y las marcas 
    response = admin_client.get('/admin_system/productData/1')
    assert response.status_code == 200

    data = response.json()
    assert 'productData' in data
    assert 'categories' in data
    assert 'brands' in data

    # No se puede obtener un producto inexistente
    response = admin_client.get('/admin_system/productData/102938439201')
    assert response.status_code == 404


def test_edit_product_data(admin_client, normal_client, setup):

    new_data = {
        'name': 'New Name',
        'price': 12.99,
        'stock': 999,
        'description': 'New Description',
        'brand_id': 1,
        'category_id': 1,      
    }
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.post('/admin_system/editProductData/1', new_data)
    assert response.status_code == 403

    # Un admin puede cambiar los datos de cualquier producto
    response = admin_client.post('/admin_system/editProductData/1', new_data)
    assert response.status_code == 200

    # Si intenta cambiarlos otra vez, no puede porque son los mismos datos
    response = admin_client.post('/admin_system/editProductData/1', new_data)
    assert response.status_code == 400

    # Tampoco puede cambiar los datos de un producto inexistente
    response = admin_client.post('/admin_system/editProductData/10000000000', new_data)
    assert response.status_code == 404

    incorrect_data = {
        'name': 'New Name',
        'price': 12.99,
        'stock': 99999999999,
        'description': 'New Description',
        'brand_id': 111111111111,
        'category_id': 1111111111,      
    }

    # Si los datos para cambiar son categories inexistentes, 
    # stocks masivos, etc; no permitirá el cambio
    response = admin_client.post('/admin_system/editProductData/1', incorrect_data)
    assert response.status_code == 400







