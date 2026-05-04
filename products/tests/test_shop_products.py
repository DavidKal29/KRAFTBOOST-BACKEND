import pytest
from rest_framework.test import APIClient
from products.models import Product, Category, Brand


@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def setup_products(db):
    cat1 = Category.objects.create(name='Cat1',image='')
    cat2 = Category.objects.create(name='Cat2',image='')

    brand1 = Brand.objects.create(name='Brand1')
    brand2 = Brand.objects.create(name='Brand2')

    for i in range(36):
        Product.objects.create(
            name='Product{}'.format(i+1),
            price=0.99 if i % 2 == 0 else 5.99,
            category=cat1 if i % 2 == 0 else cat2 ,
            brand=brand1 if i % 2 == 0 else brand2,
            description='',
            image='',
            stock=100
        )
    
    return {
        'categories':[cat1,cat2],
        'brands':[brand1,brand2]
    }

def test_shop_products_basic(client,setup_products):
    
    #Testeo básico de la ruta, que devuelve los 36 productos 
    # divididos en 3 páginas de 12 productos
    response = client.get('/products/shopProducts/')

    assert response.status_code == 200

    data = response.json()

    assert 'products' in data
    assert 'page' in data 
    assert 'totalPages' in data

    assert len(data['products']) == 12
    assert data['page'] == 1
    assert data['totalPages'] == 3

def test_shop_products_pagination(client,setup_products):
    
    # Validar que las páginas estas correctas
    response = client.get('/products/shopProducts/?page=1')
    assert response.status_code == 200
    data = response.json()
    assert data['page'] == 1

    response = client.get('/products/shopProducts/?page=3')
    assert response.status_code == 200
    data = response.json()
    assert data['page'] == 3

    
    #Validar que las respuestas incorrectas devuelvan 400
    response = client.get('/products/shopProducts/?page=10000000')
    assert response.status_code == 400
    
    response = client.get('/products/shopProducts/?page=')
    assert response.status_code == 400

    response = client.get('/products/shopProducts/?page=abcd')
    assert response.status_code == 400
    



def test_shop_products_filters(client,setup_products):
    
    # La mitad de los 36 productos pertenecen a la categoria 1 
    # asi que en total hay 18 productos repartidos en 2 páginas 
    # de 12 y 6 productos
    cat1_id = setup_products['categories'][0].id
    cat2_id = setup_products['categories'][1].id

    response = client.get('/products/shopProducts/?page=1&category_id={}'.format(cat1_id))
    assert response.status_code == 200
    data = response.json()
    
    assert data['totalPages'] == 2
    assert len(data['products']) == 12

    response = client.get('/products/shopProducts/?page=2&category_id={}'.format(cat2_id))
    data = response.json()
    
    assert data['totalPages'] == 2
    assert len(data['products']) == 6


    #Validar que se devuelva 400 cuando se busca una categoria inexistente
    response = client.get('/products/shopProducts/?category_id=10000000')
    assert response.status_code == 404

def test_shop_products_price(client,setup_products):
    
    # La mitad de los 36 productos valen 0.99 la otra 5.99, 
    # asi que de 0.99 a 5 €,hay 2 páginas, una de 12 y otra de 6 productos
    response = client.get('/products/shopProducts/?page=1&price=0.99-5')

    assert response.status_code == 200
    data = response.json()
    assert data['totalPages'] == 2
    assert len(data['products']) == 12

    response = client.get('/products/shopProducts/?page=2&price=4.99-10')

    assert response.status_code == 200
    data = response.json()
    assert data['totalPages'] == 2
    assert len(data['products']) == 6


    #Validar que al buscar un precio fuera de rango, este no exista
    response = client.get('/products/shopProducts/?price=0129384756')
    assert response.status_code == 400


    
def test_shop_products_search(client, setup_products):
    # Hay 11 productos que tienen en su nombre "Product1" 
    # (Product1 y Product del 10 al 19)
    
    response = client.get('/products/shopProducts/?search=Product1')

    assert response.status_code == 200

    data = response.json()
    assert len(data['products']) == 11
    for p in data['products']:
        assert 'Product1' in p['name']

    # Algo inexistente debe dar error 
    response = client.get('/products/shopProducts/?search=NombreInexistente')
    assert response.status_code == 404










