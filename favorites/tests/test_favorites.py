import pytest
from rest_framework.test import APIClient
from accounts.models import User
from products.models import Category, Brand, Product

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def setup(db):

    User.objects.create_user(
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
        price=99.99,
        category=category,
        brand=brand,
        description='',
        image='',
        sales=0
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



def test_add_favorite(auth_client, setup):

    product = setup

    # Añadir producto a favoritos que existe (debería devolver 201 Created)
    response = auth_client.post('/favorites/addFavorite/',{'product_id':product.id})
    assert response.status_code == 201

    # Añadir producto a favoritos sin id (debería devolver 400 Bad Request)
    response = auth_client.post('/favorites/addFavorite/')
    assert response.status_code == 400

    # Añadir producto a favoritos que no existe (debería devolver 400 Bad Request)
    response = auth_client.post('/favorites/addFavorite/',{'product_id':10000000})
    assert response.status_code == 400

    # Intentar volver a añadir producto a favoritos (debería devolver 400 Bad Request)
    response = auth_client.post('/favorites/addFavorite/',{'product_id':product.id})
    assert response.status_code == 400

def test_delete_favorite(auth_client, setup):

    product = setup

    # Añadir producto a favoritos 
    response = auth_client.post('/favorites/addFavorite/',{'product_id':product.id})

    # Borrar producto de favoritos (debería devolver 200 OK)
    response = auth_client.delete(f'/favorites/deleteFavorite/{product.id}')
    assert response.status_code == 200

    # Volver a borrar producto de favoritos 
    # (no puede enocntrar eso en la lista de favoritos, debería devolver 404 Not Found)
    response = auth_client.delete(f'/favorites/deleteFavorite/{product.id}')
    assert response.status_code == 404

def test_check_favorite(auth_client, setup):

    product = setup

    # Chequear si el producto está en favoritos sin añadirlo (debería devolver false)
    response = auth_client.get(f'/favorites/checkFavorite/{product.id}')
    data = response.json()
    
    assert data['is_favorite'] == False

    # Añadir producto a favoritos 
    response = auth_client.post('/favorites/addFavorite/',{'product_id':product.id})

    # Chequear si el producto está en favoritos estando añadido (debería devolver true)
    response = auth_client.get(f'/favorites/checkFavorite/{product.id}')
    data = response.json()
    
    assert data['is_favorite'] == True

def test_favorite_products(auth_client, setup):

    product = setup

    # Obtener la lista de productos favoritos (debería estar vacía)
    response = auth_client.get('/favorites/favoriteProducts/')
    data = response.json()
    
    assert len(data['favorites']) == 0

    # Añadir producto a favoritos 
    response = auth_client.post('/favorites/addFavorite/',{'product_id':product.id})

    # Obtener la lista de productos favoritos después de añadir uno (no está vacía)
    response = auth_client.get('/favorites/favoriteProducts/')
    data = response.json()
    
    assert len(data['favorites']) != 0



    

    

    





