import pytest
from rest_framework.test import APIClient
from accounts.models import User
from products.models import Category, Brand, Product
from orders.models import Order, OrderDetails

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def setup(db):

    user = User.objects.create_user(
        first_name='Name',
        last_name='Lastname',
        username='username',
        email='testemail@gmail.com',
        password='123456789aA$',
        role='client'
    )

    category = Category.objects.create(name='Category Test',image='')
    brand = Brand.objects.create(name='Brand Test')

    product = Product.objects.create(
        name='Product',
        price=0.50,
        category=category,
        brand=brand,
        description='',
        image='',
        sales=0,
        stock=100
    )

    return product

    

@pytest.fixture
def auth_client(client, setup):
    response = client.post('/accounts/login/', {
        'email': 'testemail@gmail.com',
        'password': '123456789aA$'
    })

    data = response.json()
    session_token = data['session_token']

    client.credentials(HTTP_AUTHORIZATION=f'Bearer {session_token}')
    return client



def test_create_order(auth_client, setup):

    product = setup

    # No debe dejar hacer nada si no están los datos de dirección
    response = auth_client.post('/orders/createOrder/')
    assert response.status_code == 400

    # Añadimos los datos de envío
    new_data = {
        'address': 'Calle Test 56',
        'city': 'Ciudad Test',
        'postal_code': 11111,
        'province': 'Provincia Test',
        'door': 12,
        'phone': 999999999,
    }
    response = auth_client.post('/accounts/editUserAddress/', new_data)


    # No debe dejar hacer nada si no hay carrito
    response = auth_client.post('/orders/createOrder/')
    assert response.status_code == 404

    
    cart = {
        'cart':[{'id':30000000,'quantity':100}]
    }

    # Debería notificar que en el carrito hay un producto que no existe
    response = auth_client.post('/orders/createOrder/',cart, format='json')
    data = response.json()
    assert data['error'] == 'Asegurate de que en el carrito hayan productos válidos'


    cart = {
        'cart':[{'id':product.id,'quantity':100000000000000000000000000}]
    }

    # Debería notificar que no se puede comprar más stock del que hay
    response = auth_client.post('/orders/createOrder/',cart, format='json')
    data = response.json()
    assert data['error'] == 'No puedes comprar más stock del disponible'

    cart = {
        'cart':[{'id':product.id,'quantity':4}]
    }

    # Debería crear el pedido ahora que todo está bien
    response = auth_client.post('/orders/createOrder/',cart, format='json')
    assert response.status_code == 201



