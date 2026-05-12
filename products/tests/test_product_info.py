import pytest
from rest_framework.test import APIClient
from products.models import Product,Category,Brand

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def setup_product(db):
    category = Category.objects.create(name='Category Test', image='')
    brand = Brand.objects.create(name='Brand Test')

    Product.objects.create(
        name='Product_Test',
        price=99.99,
        category=category,
        brand=brand,
        description='',
        image=''
    )


def test_product_info(client, setup_product):
    
    # Validar que se obtiene el producto usando su nombre
    response_correct = client.get('/products/productInfo/Product_Test/')
    assert response_correct.status_code == 200
    data = response_correct.json()
    assert 'product' in data

    # Validar que no se encuentra un producto cuando el nombre es incorrecto
    response_incorrect = client.get('/products/productInfo/Incorrect_Product_Name/')
    assert response_incorrect.status_code == 404

    
