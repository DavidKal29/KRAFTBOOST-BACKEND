from django.urls import path
from .views import CreateOrderApiView, UserOrdersApiView, UserFullOrderApiView

urlpatterns = [
    path('createOrder/', view=CreateOrderApiView.as_view(), name='Create Order'),
    path('userOrders/', view=UserOrdersApiView.as_view(), name='User Orders'),
    path('userFullOrder/<str:number>', view=UserFullOrderApiView.as_view(), name='User Full Order'),
]