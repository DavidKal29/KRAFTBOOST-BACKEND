import pytest
from rest_framework.test import APIClient
from accounts.models import User
from products.models import Category, Brand, Product
from orders.models import Order, OrderDetails

@pytest.fixture
def create_users(db):

    # Crear un producto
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
        stock=1000
    )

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
    

    #20 Usuarios al azar con 1 pedido cada uno
    for i in range(20):
        user = User.objects.create_user(
            id=i+2,
            first_name='Client',
            last_name='Client',
            username=f'client{i+1}',
            email=f'client{i+1}@gmail.com',
            password='123456789aA$',
            role='client',
            address='Calle Test 56',
            city='Ciudad Test',
            postal_code=11111,
            province='Provincia Test',
            door=12,
            phone=999999999
        )

        order = Order.objects.create(
            id=i+1,
            number=f'{i+1}',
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



def test_orders(admin_client, normal_client, create_users):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.get('/admin_system/orders/')
    assert response.status_code == 403

    # Un admin puede acceder y además ver con éxito que 
    # los 20 pedidos de los 20 usuarios
    response = admin_client.get('/admin_system/orders/')
    assert response.status_code == 200
    data = response.json()
    assert len(data['orders']) == 20


def test_change_order_status(admin_client, normal_client, create_users):

    correct_status = {'new_status':'confirmed'}
    incorrect_status = {'new_status':'incorrect status'}
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.post('/admin_system/changeStatusOrder/1',correct_status)
    assert response.status_code == 403

    # Un admin sí puede cambiar el estado de cualquier pedido
    response = admin_client.post('/admin_system/changeStatusOrder/1',correct_status)
    assert response.status_code == 200

    # Si el pedido ya tiene ese estado, no es posible cambiarlo
    response = admin_client.post('/admin_system/changeStatusOrder/1',correct_status)
    assert response.status_code == 400

    # Un admin no puede cambiar el estado de un pedido con un estado incorrecto
    response = admin_client.post('/admin_system/changeStatusOrder/1',incorrect_status)
    assert response.status_code == 400

    # No se puede cambiar el estado de un pedido incorrecto
    response = admin_client.post('/admin_system/changeStatusOrder/99999',correct_status)
    assert response.status_code == 404


def test_get_full_order(admin_client, normal_client, create_users):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.get('/admin_system/fullOrder/1')
    assert response.status_code == 403

    # Un admin puede acceder y ver tanto el pedido como sus detalles
    response = admin_client.get('/admin_system/fullOrder/1')
    assert response.status_code == 200
    
    data = response.json()
    assert 'order' in data
    assert 'orderDetails' in data

    # Un admin no puede ver un pedido que no existe
    response = admin_client.get('/admin_system/fullOrder/01293845R493')
    assert response.status_code == 404




def test_delete_order(admin_client, normal_client, create_users):
    
    # Un cliente normal no puede acceder aquí
    response = normal_client.delete('/admin_system/deleteOrder/1')
    assert response.status_code == 403

    # Un admin puede acceder y borrar un pedido
    response = admin_client.delete('/admin_system/deleteOrder/1')
    assert response.status_code == 200

    # Un admin no puede borrar un pedido ya borrado o inexistente
    response = admin_client.delete('/admin_system/deleteOrder/1')
    assert response.status_code == 404


