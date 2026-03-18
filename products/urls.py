from django.urls import path
from .views import HomeProductsApiView, ShopProductsApiView

urlpatterns = [
    path('homeProducts/', view=HomeProductsApiView.as_view(), name='HomeProducts'),
    path('shopProducts/', view=ShopProductsApiView.as_view(), name='ShopProducts')
]