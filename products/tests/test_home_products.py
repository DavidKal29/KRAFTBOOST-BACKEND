import pytest
from rest_framework.test import APIClient
from products.models import Product, Brand, Category

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def setup_products(db):
    category = Category.objects.create(name='Category Test',image='')
    brand = Brand.objects.create(name='Brand Test')

    for i in range(8):
        Product.objects.create(
            name='Product {}'.format(i+1),
            price=99.99,
            category=category,
            brand=brand,
            description='',
            image='',
            sales=i
        )
    

def test_home_products(client, setup_products):
    
    # Validar que se obtienen los productos mas nuevos, 
    # mas populares y las categorias
    response = client.get('/products/homeProducts/')

    assert response.status_code == 200

    data = response.json()  
    assert 'newProducts' in data
    assert 'popularProducts' in data
    assert 'categories' in data
    
    
