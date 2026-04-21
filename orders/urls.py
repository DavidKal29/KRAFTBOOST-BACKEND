from django.urls import path
from .views import CreateOrderApiView, UserOrdersApiView

urlpatterns = [
    path('createOrder/', view=CreateOrderApiView.as_view(), name='Create Order'),
    path('userOrders/', view=UserOrdersApiView.as_view(), name='User Orders'),
]