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
        id=1,
        first_name='Name',
        last_name='Lastname',
        username='username',
        email='testemail@gmail.com',
        password='123456789aA$',
        role='client',
        address='Calle Test 56',
        city='Ciudad Test',
        postal_code=11111,
        province='Provincia Test',
        door=12,
        phone=999999999
    )

    category = Category.objects.create(name='Category Test',image='')
    brand = Brand.objects.create(name='Brand Test')

    product = Product.objects.create(
        id=1,
        name='Product',
        price=0.50,
        category=category,
        brand=brand,
        description='',
        image='',
        sales=0,
        stock=100
    )

    order = Order.objects.create(
        id=1,
        number='1',
        total_price=1.00,
        user=user,
        name=f'{user.first_name} {user.last_name}',
        address=user.address,
        door=user.door,
        phone=user.phone,
        city=user.city,
        province=user.province,
        postal_code=user.postal_code,
    )

    OrderDetails.objects.create(
        order=order,
        product=product,
        quantity=2,
        price=1.00
    )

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



def test_get_user_orders(auth_client, setup):

    # Al haber un pedido, la lista no está vacía
    response = auth_client.get('/orders/userOrders/')
    data = response.json()

    assert len(data['orders']) != 0


def test_get_full_order(auth_client, setup):

    # Si el número de pedido coincide con un pedido existente, 
    # obtendremos el pedido entero con sus detalles 
    response = auth_client.get('/orders/userFullOrder/1')
    assert response.status_code == 200

    data = response.json()

    assert 'order' in data
    assert 'orderDetails' in data

    # Si el número de pedido no coincide con un pedido existente, 
    # el servidor no podrá encontrar ese pedido
    response = auth_client.get('/orders/userFullOrder/1000000000')
    assert response.status_code == 404


def test_delete_user_order(auth_client, setup):
    
    # En principio el pedido existe
    response = auth_client.get('/orders/userFullOrder/1')
    assert response.status_code == 200


    # Si lo eliminamos usando su id, este se elimina
    response = auth_client.delete('/orders/deleteUserOrder/1')
    assert response.status_code == 200

    # Ya no podemos encontrar ese pedido
    response = auth_client.get('/orders/userFullOrder/1')
    assert response.status_code == 404

    # Si intentamos eliminar un pedido inexistente, no se podrá
    response = auth_client.delete('/orders/deleteUserOrder/1')
    assert response.status_code == 404

    
    

    



    

