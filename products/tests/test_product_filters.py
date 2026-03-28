import pytest
from rest_framework.test import APIClient
from products.models import Brand,Category

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def setup(db):
    for i in range(8):
        Brand.objects.create(name='Brand {}'.format(i+1))
        Category.objects.create(name='Category {}'.format(i+1), image='')

    

def test_product_filters(client, setup):

    # Validar que se devuelven los filtros correctos
    response = client.get('/products/productFilters/')
    assert response.status_code == 200

    data = response.json()

    assert 'brands' in data
    assert 'categories' in data
    assert 'prices' in data
