from django.urls import path
from .views import HomeProductsApiView, ShopProductsApiView, ProductFiltersApiView, ProductInfoApiView

urlpatterns = [
    path('homeProducts/', view=HomeProductsApiView.as_view(), name='HomeProducts'),
    path('shopProducts/', view=ShopProductsApiView.as_view(), name='ShopProducts'),
    path('productFilters/', view=ProductFiltersApiView.as_view(), name='ProductFilters'),
    path('productInfo/<str:product_name>/', view=ProductInfoApiView.as_view(), name='ProductInfo')
]