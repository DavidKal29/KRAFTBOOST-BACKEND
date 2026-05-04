import pytest
from rest_framework.test import APIClient
from accounts.models import User
from products.models import Category, Brand, Product


@pytest.fixture
def setup(db):
    # Creación de varias categorías
    cat1 = Category.objects.create(name='Cat1',image='')
    cat2 = Category.objects.create(name='Cat2',image='')

    brand1 = Brand.objects.create(name='Brand1')
    brand2 = Brand.objects.create(name='Brand2')

    # Creación de productos
    for i in range(36):
        Product.objects.create(
            name='Product{}'.format(i+1),
            price=0.99 if i % 2 == 0 else 5.99,
            category=cat1 if i % 2 == 0 else cat2 ,
            brand=brand1 if i % 2 == 0 else brand2,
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
    
    return {
        'categories':[cat1,cat2],
        'brands':[brand1,brand2]
    }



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



def test_products_basic(admin_client,normal_client, setup):
    
    #Testeo básico de la ruta, que devuelve los 36 productos 
    # divididos en 3 páginas de 12 productos
    response = admin_client.get('/admin_system/products/')

    assert response.status_code == 200

    data = response.json()

    assert 'products' in data
    assert 'page' in data 
    assert 'totalPages' in data

    assert len(data['products']) == 12
    assert data['page'] == 1
    assert data['totalPages'] == 3

    # Un cliente normal no puede entrar
    response = normal_client.get('/admin_system/products/')
    assert response.status_code == 403

def test_products_pagination(admin_client,setup):
    
    # Validar que las páginas estas correctas
    response = admin_client.get('/admin_system/products/?page=1')
    assert response.status_code == 200
    data = response.json()
    assert data['page'] == 1

    response = admin_client.get('/admin_system/products/?page=3')
    assert response.status_code == 200
    data = response.json()
    assert data['page'] == 3

    
    #Validar que las respuestas incorrectas devuelvan 400
    response = admin_client.get('/admin_system/products/?page=10000000')
    assert response.status_code == 400
    
    response = admin_client.get('/admin_system/products/?page=')
    assert response.status_code == 400

    response = admin_client.get('/admin_system/products/?page=abcd')
    assert response.status_code == 400
    



def test_products_filters(admin_client,setup):
    
    # La mitad de los 36 productos pertenecen a la categoria 1 
    # asi que en total hay 18 productos repartidos en 2 páginas 
    # de 12 y 6 productos
    cat1_id = setup['categories'][0].id
    cat2_id = setup['categories'][1].id

    response = admin_client.get('/admin_system/products/?page=1&category_id={}'.format(cat1_id))
    assert response.status_code == 200
    data = response.json()
    
    assert data['totalPages'] == 2
    assert len(data['products']) == 12

    response = admin_client.get('/admin_system/products/?page=2&category_id={}'.format(cat2_id))
    data = response.json()
    
    assert data['totalPages'] == 2
    assert len(data['products']) == 6


    #Validar que se devuelva 400 cuando se busca una categoria inexistente
    response = admin_client.get('/admin_system/products/?category_id=10000000')
    assert response.status_code == 404


    
def test_products_search(admin_client, setup):
    # Hay 11 productos que tienen en su nombre "Product1" 
    # (Product1 y Product del 10 al 19)
    
    response = admin_client.get('/admin_system/products/?search=Product1')

    assert response.status_code == 200

    data = response.json()
    assert len(data['products']) == 11
    for p in data['products']:
        assert 'Product1' in p['name']

    # Algo inexistente debe dar error 
    response = admin_client.get('/admin_system/products/?search=NombreInexistente')
    assert response.status_code == 404










